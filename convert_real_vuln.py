#!/usr/bin/env python3
"""
Convert real_vuln_dataset.jsonl into the prompt/completion format for server/train.py,
then merge with the existing synthetic data for a combined vuln_v2 training set.

Real data is READ-ONLY: nothing in real_vuln_dataset/ is modified.

What goes into training:
  1. Safe records (605) → vuln_type "none", fixed = same code, explanation = "No vulnerability detected."
     This teaches the model WHEN NOT TO FLAG — the #1 problem with vuln_v1.
  2. Synthetic pairs (727) → vuln_type X, vulnerable → fixed (unchanged from vuln_v1).
     This teaches HOW TO FIX.

What is excluded from training:
  - Vulnerable records without a paired fix (219). Including them would teach the model
    to output the vulnerable code as "fixed". They are written to data_vuln_v2/eval_only.jsonl
    for future evaluation use.

Type mapping:
  - "bad_randomness" (16 records) → mapped to "other" for vulnerable, stays "none" for safe
  - "other" (48 records) → kept as "other"; added to the VULN_TYPES set in vuln_detect.py
  - "none" (safe) → new type, signals "no vulnerability"

Usage:
    python3 convert_real_vuln.py [--dry-run]

Outputs:
    data_vuln_v2/train.jsonl    — combined training set (synthetic + real safe)
    data_vuln_v2/val.jsonl      — combined validation set
    data_vuln_v2/eval_only.jsonl — real vulnerable records without fixes (not for training)
    data_vuln_v2/stats.json     — dataset statistics
"""
import json, os, random, sys
from collections import Counter
from pathlib import Path

random.seed(42)

DRY_RUN = "--dry-run" in sys.argv

HERE = Path(__file__).resolve().parent
REAL_PATH = HERE / "real_vuln_dataset" / "real_vuln_dataset.jsonl"
SYNTH_PATH = HERE / "solVulPair" / "solidity_vuln_pairs_minimal.jsonl"
OUT = HERE / "data_vuln_v2"

SYS_VULN = (
    "You are a Solidity security auditor. You receive a Solidity function that may contain "
    "a vulnerability. Identify the vulnerability type (one of: reentrancy, integer_overflow, "
    "access_control, front_running, denial_of_service, delegatecall, unchecked_call, "
    "timestamp_dependence, frozen_ether, bad_randomness, other, none) and produce a minimally-fixed "
    "version of the function. If the function has no vulnerability, set vuln_type to \"none\" and "
    "return the function unchanged. "
    "Output valid JSON with three keys: \"vuln_type\" (the category or \"none\"), \"fixed\" (the corrected "
    "Solidity code, or the original if safe), and \"explanation\" (one sentence describing the fix, "
    "or \"No vulnerability detected.\" if safe). Output only the JSON."
)

# Map real dataset types to our training types
TYPE_MAP = {
    "reentrancy": "reentrancy",
    "integer_overflow": "integer_overflow",
    "access_control": "access_control",
    "front_running": "front_running",
    "denial_of_service": "denial_of_service",
    "delegatecall": "delegatecall",
    "unchecked_call": "unchecked_call",
    "timestamp_dependence": "timestamp_dependence",
    "frozen_ether": "frozen_ether",
    "bad_randomness": "bad_randomness",
    "other": "other",
    "none": "none",
}


def make_record_safe(rec, idx):
    """Convert a safe real record into training format."""
    pragma = rec["meta"].get("pragma", "^0.8.0") or "^0.8.0"
    user_content = f"pragma solidity {pragma};\n\n{rec['code']}"

    assistant_content = json.dumps({
        "vuln_type": "none",
        "fixed": rec["code"],
        "explanation": "No vulnerability detected."
    }, ensure_ascii=False)

    return {
        "id": f"real_safe_{idx:04d}",
        "kind": "vuln_repair",
        "prompt": [
            {"role": "system", "content": SYS_VULN},
            {"role": "user", "content": user_content}
        ],
        "completion": [
            {"role": "assistant", "content": assistant_content}
        ]
    }


def make_record_synth(rec, idx):
    """Convert a synthetic vulnerable/fixed pair into training format (same as prepare_vuln_data.py)."""
    user_content = f"pragma solidity {rec['pragma']};\n\n{rec['vulnerable']}"

    vuln_type = TYPE_MAP.get(rec["vuln_type"], rec["vuln_type"])
    assistant_content = json.dumps({
        "vuln_type": vuln_type,
        "fixed": rec["fixed"],
        "explanation": rec["explanation"]
    }, ensure_ascii=False)

    return {
        "id": f"synth_{vuln_type}_{idx:04d}",
        "kind": "vuln_repair",
        "prompt": [
            {"role": "system", "content": SYS_VULN},
            {"role": "user", "content": user_content}
        ],
        "completion": [
            {"role": "assistant", "content": assistant_content}
        ]
    }


def main():
    # --- Load real dataset (read-only) ---
    real_records = []
    with open(REAL_PATH) as f:
        for line in f:
            real_records.append(json.loads(line))
    print(f"Loaded {len(real_records)} real records from {REAL_PATH}")

    safe_records = [r for r in real_records if r["label"] == "safe"]
    vuln_records = [r for r in real_records if r["label"] == "vulnerable"]
    print(f"  Safe: {len(safe_records)}, Vulnerable (no fix, eval-only): {len(vuln_records)}")

    # --- Load synthetic dataset (read-only) ---
    synth_records = []
    with open(SYNTH_PATH) as f:
        for line in f:
            synth_records.append(json.loads(line))
    print(f"Loaded {len(synth_records)} synthetic records from {SYNTH_PATH}")

    # --- Convert safe records ---
    converted_safe = []
    for i, rec in enumerate(safe_records):
        converted_safe.append(make_record_safe(rec, i))

    # --- Convert synthetic records ---
    converted_synth = []
    for i, rec in enumerate(synth_records):
        converted_synth.append(make_record_synth(rec, i))

    # --- Combine and shuffle ---
    all_train = converted_safe + converted_synth
    random.shuffle(all_train)

    # Split: 90% train, 10% val
    val_size = max(1, len(all_train) // 10)
    val_set = all_train[:val_size]
    train_set = all_train[val_size:]

    # --- Stats ---
    train_labels = Counter()
    for r in train_set:
        resp = json.loads(r["completion"][0]["content"])
        train_labels[resp["vuln_type"]] += 1
    val_labels = Counter()
    for r in val_set:
        resp = json.loads(r["completion"][0]["content"])
        val_labels[resp["vuln_type"]] += 1

    total_safe_train = train_labels.get("none", 0)
    total_vuln_train = sum(v for k, v in train_labels.items() if k != "none")

    # Token length estimates
    lengths = []
    for r in all_train:
        total_chars = sum(len(m["content"]) for m in r["prompt"] + r["completion"])
        lengths.append(total_chars // 4)
    lengths.sort()

    stats = {
        "total_records": len(all_train),
        "train": len(train_set),
        "val": len(val_set),
        "eval_only_vulnerable": len(vuln_records),
        "sources": {
            "synthetic_pairs": len(converted_synth),
            "real_safe": len(converted_safe),
        },
        "train_safe": total_safe_train,
        "train_vulnerable": total_vuln_train,
        "safe_pct_train": round(100 * total_safe_train / len(train_set), 1),
        "train_by_type": dict(sorted(train_labels.items(), key=lambda x: -x[1])),
        "val_by_type": dict(sorted(val_labels.items(), key=lambda x: -x[1])),
        "token_lengths": {
            "median": lengths[len(lengths) // 2],
            "p95": lengths[int(len(lengths) * 0.95)],
            "max": lengths[-1],
        },
        "system_prompt": "updated: includes 'none' type and bad_randomness/other",
    }

    print(f"\n===== COMBINED DATASET (vuln_v2) =====")
    print(f"Train: {len(train_set)}  Val: {len(val_set)}  Eval-only: {len(vuln_records)}")
    print(f"Train safe: {total_safe_train} ({stats['safe_pct_train']}%)  "
          f"Train vulnerable: {total_vuln_train} ({100 - stats['safe_pct_train']}%)")
    print(f"Token lengths: median {stats['token_lengths']['median']}, "
          f"p95 {stats['token_lengths']['p95']}, max {stats['token_lengths']['max']}")
    print(f"\nTrain by type:")
    for k, v in sorted(train_labels.items(), key=lambda x: -x[1]):
        print(f"  {k:24s} {v:4d}")

    if DRY_RUN:
        print("\n[dry-run] Would write to", OUT)
        return

    # --- Write ---
    OUT.mkdir(parents=True, exist_ok=True)

    with open(OUT / "train.jsonl", "w") as f:
        for r in train_set:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"\nWrote {len(train_set)} train records → {OUT / 'train.jsonl'}")

    with open(OUT / "val.jsonl", "w") as f:
        for r in val_set:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Wrote {len(val_set)} val records → {OUT / 'val.jsonl'}")

    # Eval-only: vulnerable records without fixes, in original format (untouched)
    with open(OUT / "eval_only.jsonl", "w") as f:
        for r in vuln_records:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"Wrote {len(vuln_records)} eval-only records → {OUT / 'eval_only.jsonl'}")

    with open(OUT / "stats.json", "w") as f:
        json.dump(stats, f, indent=2)
    print(f"Wrote stats → {OUT / 'stats.json'}")


if __name__ == "__main__":
    main()
