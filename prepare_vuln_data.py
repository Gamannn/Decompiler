#!/usr/bin/env python3
"""
Convert solVulPair JSONL into the prompt/completion format expected by server/train.py.

Input:  solVulPair/solidity_vuln_pairs_minimal.jsonl  (727 records)
Output: data_vuln/train.jsonl, data_vuln/val.jsonl

Each record becomes a chat-format training example:
  system: vulnerability detection & repair instructions
  user:   the vulnerable Solidity function + pragma
  assistant: JSON with vuln_type, fixed code, explanation
"""
import json, os, random

random.seed(42)

SYS_VULN = (
    "You are a Solidity security auditor. You receive a Solidity function that may contain "
    "a vulnerability. Identify the vulnerability type (one of: reentrancy, integer_overflow, "
    "access_control, front_running, denial_of_service, delegatecall, unchecked_call, "
    "timestamp_dependence, frozen_ether) and produce a minimally-fixed version of the function. "
    "Output valid JSON with three keys: \"vuln_type\" (the category), \"fixed\" (the corrected "
    "Solidity code), and \"explanation\" (one sentence describing the fix). Output only the JSON."
)

def make_record(rec, idx):
    user_content = f"pragma solidity {rec['pragma']};\n\n{rec['vulnerable']}"

    assistant_content = json.dumps({
        "vuln_type": rec["vuln_type"],
        "fixed": rec["fixed"],
        "explanation": rec["explanation"]
    }, ensure_ascii=False)

    return {
        "id": f"vuln_{rec['vuln_type']}_{idx:04d}",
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
    src = "solVulPair/solidity_vuln_pairs_minimal.jsonl"
    records = []
    with open(src) as f:
        for line in f:
            records.append(json.loads(line))

    print(f"Loaded {len(records)} records from {src}")

    # Shuffle and split: 90% train, 10% val
    random.shuffle(records)
    val_size = max(1, len(records) // 10)
    val_records = records[:val_size]
    train_records = records[val_size:]

    os.makedirs("data_vuln", exist_ok=True)

    for split, recs in [("train", train_records), ("val", val_records)]:
        path = f"data_vuln/{split}.jsonl"
        with open(path, "w") as f:
            for i, rec in enumerate(recs):
                f.write(json.dumps(make_record(rec, i), ensure_ascii=False) + "\n")
        print(f"  {split}: {len(recs)} records -> {path}")

    # Token length estimate (rough: 4 chars per token)
    lengths = []
    for rec in records:
        formatted = make_record(rec, 0)
        total_chars = sum(len(m["content"]) for m in formatted["prompt"] + formatted["completion"])
        lengths.append(total_chars // 4)
    lengths.sort()
    print(f"\nEstimated token lengths: median {lengths[len(lengths)//2]}, "
          f"p95 {lengths[int(len(lengths)*0.95)]}, max {lengths[-1]}")

if __name__ == "__main__":
    main()
