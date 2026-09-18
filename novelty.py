#!/usr/bin/env python3
"""
How novel is each held-out contract?

Etherscan is full of near-duplicate contracts (every ERC-20 differs only in name and supply),
so a validation contract that closely resembles a training contract inflates every metric.
This scores each validation contract against the whole training split and writes
data_fn*/novelty.json so evaluate.py can report results split by novelty.

Two similarity measures, both on the ORIGINAL source (not model output):
  jaccard   : 8-gram shingles of the comment-stripped, whitespace-normalised source
  sig_overlap: fraction of this contract's public function signatures that some single
               training contract also has

Usage:  python novelty.py --data data_fn_v2 --dataset giga700-dataset
"""
import argparse, csv, json, re
from pathlib import Path
import prepare_functions as P

K = 8

def shingles(text: str) -> set:
    t = re.sub(r'\s+', ' ', P.strip_comments(text)).strip()
    return {hash(t[i:i + K]) for i in range(0, max(1, len(t) - K), 2)}

def jaccard(a: set, b: set) -> float:
    if not a or not b: return 0.0
    inter = len(a & b)
    return inter / (len(a) + len(b) - inter)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default='data_fn_v2')
    ap.add_argument('--dataset', default='giga700-dataset')
    a = ap.parse_args()
    ds, data = Path(a.dataset), Path(a.data)

    val_ids = set(json.load(open(data / 'val_contracts.json')))
    all_ids = [r['global_id'] for r in csv.DictReader(open(ds / '_index.csv'))
               if r['status'] == 'OK' and r['proxy'] == 'N']
    def load(cid):
        d = ds / 'dataset' / cid
        src = (d / 'source.sol').read_text(errors='ignore')
        _, public, _ = P.parse_tac((d / 'gigahorse.tac').read_text(errors='ignore'))
        return shingles(src), set(public)
    print('hashing...')
    feats = {cid: load(cid) for cid in all_ids}
    train_ids = [c for c in all_ids if c not in val_ids]

    out = {}
    for cid in sorted(val_ids):
        if cid not in feats: continue
        sh, sigs = feats[cid]
        best_j, best_j_id, best_s, best_s_id = 0.0, None, 0.0, None
        for t in train_ids:
            tsh, tsigs = feats[t]
            j = jaccard(sh, tsh)
            if j > best_j: best_j, best_j_id = j, t
            if sigs:
                s = len(sigs & tsigs) / len(sigs)
                if s > best_s: best_s, best_s_id = s, t
        out[cid] = {'jaccard': round(best_j, 3), 'nearest': best_j_id,
                    'sig_overlap': round(best_s, 3), 'sig_nearest': best_s_id,
                    'bucket': 'near-duplicate' if best_j >= 0.8 else 'similar' if best_j >= 0.4 else 'novel'}
        print(f"{cid}  jaccard={best_j:.2f} ({best_j_id})  sigs={best_s:.2f}  -> {out[cid]['bucket']}")
    json.dump(out, open(data / 'novelty.json', 'w'), indent=1)
    from collections import Counter
    print('\nbuckets:', Counter(v['bucket'] for v in out.values()))
    print('wrote', data / 'novelty.json')

if __name__ == '__main__':
    main()
