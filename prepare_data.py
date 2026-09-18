#!/usr/bin/env python3
"""
Step 1 of the pipeline: turn giga700-dataset into SFT-ready JSONL.

For every contract:
  input  = gigahorse.tac  (compressed to save tokens, header kept verbatim)
  output = source.sol     (optionally with comments stripped)

Filters applied (see README in the dataset):
  - status != OK, proxies, empty sources, near-empty TAC
  - exact-duplicate sources (keeps first occurrence)

Writes:
  data/train.jsonl, data/val.jsonl   (TRL "prompt/completion" conversational format)
  data/stats.json                    (token-length statistics, needs --tokenizer)

Usage:
  python prepare_data.py --dataset giga700-dataset --out data --val-frac 0.1 \
      --tokenizer google/gemma-4-12B-it --max-tokens 16384
"""
import argparse, csv, hashlib, json, random, re, statistics
from pathlib import Path

SYSTEM_PROMPT = (
    "You are an EVM decompiler. You are given Gigahorse output for a deployed contract: "
    "a header of recovered facts (public function signatures, storage layout, access guards) "
    "followed by three-address-code IR for each function. Reconstruct the original Solidity "
    "source code. Output only Solidity."
)

# ---------- TAC compression ----------
_PC = re.compile(r'^0x[0-9a-f]+:\s*')
_CONST_DEF = re.compile(r'(v[0-9a-f]+)\((0x[0-9a-f]+)\)\s*=\s*CONST\s*$')
_CONST_USE = re.compile(r'v[0-9a-f]+\((0x[0-9a-f]+)\)')

def compress_tac(text: str) -> str:
    """Drop redundant formatting from Gigahorse TAC. Keeps the facts header verbatim.
    Removes: program-counter prefixes, prev/succ lines, ==== separators, and the
    'vNAME(0xCONST)' double notation (constants are inlined at use sites)."""
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith('=====') or s.startswith('prev=['):
            continue
        if s.startswith('// [TRUNCATED'):
            out.append('// [TRUNCATED]')
            continue
        if s.startswith('Begin block'):
            out.append('block ' + s.split()[-1])
            continue
        if s.startswith('//') or s.startswith('function ') or s == '}':
            out.append(s)
            continue
        s = _PC.sub('', s)
        s = _CONST_DEF.sub(r'\1 = \2', s)
        s = _CONST_USE.sub(r'\1', s)
        out.append('  ' + s)
    return '\n'.join(out)

# ---------- Solidity cleanup ----------
def strip_solidity_comments(src: str) -> str:
    src = re.sub(r'/\*.*?\*/', '', src, flags=re.S)
    src = re.sub(r'//[^\n]*', '', src)
    src = re.sub(r'[ \t]+\n', '\n', src)
    src = re.sub(r'\n\s*\n+', '\n\n', src)
    return src.strip() + '\n'

def make_record(cid: str, tac: str, sol: str) -> dict:
    return {
        "id": cid,
        "prompt": [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": tac},
        ],
        "completion": [
            {"role": "assistant", "content": "```solidity\n" + sol + "```\n"},
        ],
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dataset', default='giga700-dataset')
    ap.add_argument('--out', default='data')
    ap.add_argument('--val-frac', type=float, default=0.1)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--keep-comments', action='store_true')
    ap.add_argument('--no-compress', action='store_true')
    ap.add_argument('--tokenizer', default=None, help='HF id; enables token stats + --max-tokens filter')
    ap.add_argument('--max-tokens', type=int, default=None, help='drop samples longer than this (prompt+completion)')
    a = ap.parse_args()

    ds = Path(a.dataset); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(ds / '_index.csv')))
    seen = set(); records = []; dropped = {}
    def drop(reason): dropped[reason] = dropped.get(reason, 0) + 1

    for r in rows:
        cid = r['global_id']; d = ds / 'dataset' / cid
        if r['status'] != 'OK': drop('status_not_ok'); continue
        if r['proxy'] == 'Y': drop('proxy'); continue
        tac = (d / 'gigahorse.tac').read_text(errors='ignore')
        sol = (d / 'source.sol').read_text(errors='ignore')
        if len(sol.strip()) < 50: drop('empty_source'); continue
        if len(tac) < 2000: drop('tiny_tac'); continue
        h = hashlib.sha256(sol.encode()).hexdigest()
        if h in seen: drop('duplicate_source'); continue
        seen.add(h)
        if not a.keep_comments: sol = strip_solidity_comments(sol)
        if not a.no_compress: tac = compress_tac(tac)
        records.append(make_record(cid, tac, sol))

    tok = None
    if a.tokenizer:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(a.tokenizer)
        lens = []
        kept = []
        for rec in records:
            n = len(tok.apply_chat_template(rec['prompt'] + rec['completion'], tokenize=True))
            rec['_ntok'] = n
            if a.max_tokens and n > a.max_tokens: drop(f'over_{a.max_tokens}_tokens'); continue
            kept.append(rec); lens.append(n)
        records = kept
        xs = sorted(lens)
        pct = lambda p: xs[int(p * (len(xs) - 1))]
        stats = {"n": len(xs), "min": xs[0], "p25": pct(.25), "median": pct(.5),
                 "p75": pct(.75), "p90": pct(.9), "max": xs[-1], "mean": int(statistics.mean(xs)),
                 "total_tokens": sum(xs)}
        json.dump(stats, open(out / 'stats.json', 'w'), indent=2)
        print("token stats (prompt+completion):", stats)

    random.Random(a.seed).shuffle(records)
    n_val = max(1, int(len(records) * a.val_frac))
    val, train = records[:n_val], records[n_val:]
    for name, recs in (('train', train), ('val', val)):
        with open(out / f'{name}.jsonl', 'w') as f:
            for rec in recs:
                rec.pop('_ntok', None)
                f.write(json.dumps(rec) + '\n')
    print(f"kept {len(records)}  train={len(train)}  val={len(val)}")
    print("dropped:", dropped)

if __name__ == '__main__':
    main()
