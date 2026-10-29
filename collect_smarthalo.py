#!/usr/bin/env python3
"""Assemble SmartHalo's per-function replies into whole contracts so it can be scored like ours.

SmartHalo optimizes ONE FUNCTION PER CALL and writes each reply to its own file. It never emits a
contract, and each reply RENAMES things -- that is the point of the tool. So the replies cannot be
dropped back into the decompiler's file by name: the names no longer match.

What this does instead is the reconciliation the SmartHalo artifact does not ship. For each
contract it takes the UNION of everything its replies declared -- every state variable, event,
struct, modifier and function -- deduplicated by name, and wraps it in one contract. That is the
most favourable assembly available to the tool, and it is deliberately generous: a later reply's
declaration wins over an earlier one, so nothing is dropped for disagreeing.

Where the result still fails, the failure IS the finding. The audit of the 75-contract run counted
1,157 distinct names across 332 functions -- about 3.5 per function -- so two replies routinely
rename the same storage slot differently, and no union can make both right.

  python collect_smarthalo.py --results baselines/smarthalo_raw --out baselines/smarthalo
"""
import argparse, json, re
from pathlib import Path

import prepare_functions as P

FENCE = re.compile(r'```(?:solidity|sol)?\s*\n(.*?)```', re.S)
DECL = re.compile(r'\b(function|constructor|modifier|event|struct|enum|contract|library|interface)\b')
FNKINDS = ('function', 'fallback', 'receive')
# A pragma or import is a FILE-level statement. The model repeats one in every reply, and letting
# it through as a contract member put `pragma solidity ...;` inside the contract body -- which is
# what "Function, variable, struct or modifier declaration expected" was, on 46 of 80 contracts.
# That was this script's bug, not SmartHalo's output.
_FILE_LEVEL = re.compile(r'^\s*(pragma|import|//|/\*)')


def code_blocks(text: str) -> str:
    """The model wraps its answer in prose. Keep the fenced code; fall back to the raw reply."""
    blocks = FENCE.findall(text)
    if blocks:
        return '\n'.join(blocks)
    return text if DECL.search(text) else ''


def members_of(src: str):
    """Every top-level member the snippet declares, whether or not it wrapped them in a contract."""
    units = P.split_units(src)
    bodies = [u['body'] for u in units]
    rest = src
    for u in units:
        rest = rest.replace(u['text'], '\n')       # what was left outside any contract
    for body in bodies + [rest]:
        for m in P.split_members(body):
            if m['name']:
                yield m


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--results', required=True, help="SmartHalo's result/ directory")
    ap.add_argument('--out', default='baselines/smarthalo')
    a = ap.parse_args()
    res, out = Path(a.results), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    stats = {'contracts': 0, 'functions': 0, 'replies': 0, 'empty_replies': 0}
    for cdir in sorted(res.iterdir()):
        tbn = cdir / 'TypeBorderName'
        if not tbn.is_dir():
            continue
        decls, fns = {}, {}
        for f in sorted(tbn.glob('*.txt')):
            stats['replies'] += 1
            code = code_blocks(f.read_text(errors='ignore'))
            if not code:
                stats['empty_replies'] += 1
                continue
            got = False
            for m in members_of(P.strip_comments(code)):
                if m['kind'] in FNKINDS:
                    fns[m['name']] = m['text']
                    got = True
                elif m['kind'] != 'constructor' and not _FILE_LEVEL.match(m['text']):
                    decls[m['name']] = m['text']   # later reply wins; nothing dropped for conflict
            if not got:
                stats['empty_replies'] += 1
        if not fns:
            continue
        pragma = re.search(r'pragma solidity[^;]*;', ''.join(
            f.read_text(errors='ignore') for f in tbn.glob('*.txt')))
        body = '\n\n'.join(list(decls.values()) + list(fns.values()))
        d = out / cdir.name
        d.mkdir(exist_ok=True)
        (d / 'source.sol').write_text(
            (pragma.group(0) if pragma else 'pragma solidity >=0.8.0;') +
            f'\n\ncontract OptimizedContract {{\n{body}\n}}\n')
        stats['contracts'] += 1
        stats['functions'] += len(fns)

    json.dump(stats, open(out / 'collect_stats.json', 'w'), indent=1)
    print(f"wrote {stats['contracts']} contracts to {out}: {stats['functions']} functions "
          f"from {stats['replies']} replies ({stats['empty_replies']} replies yielded no code)")


if __name__ == '__main__':
    main()
