#!/usr/bin/env python3
"""
Does the reconstructed contract actually MEAN the same thing?

`evaluate.py` answers "does it compile" and "does it look like the original". Neither shows
whether the output would behave like the contract it was decompiled from. This adds the
semantic checks, all of them against the deployed bytecode rather than against the source,
so they cannot be satisfied by copying the original's text.

  selector_recall     of the function selectors the ORIGINAL bytecode dispatches on, how many
                      does our contract expose? A missing selector is a function that callers
                      can no longer reach -- the most direct measure of lost behaviour.
  selector_precision  of the selectors WE expose, how many are really in the bytecode?
                      Low precision means invented public API.
  selector_f1         the two combined.
  bytecode_similarity our recompiled runtime bytecode vs the original: Jaccard over 4-grams of
                      the opcode SEQUENCE, metadata stripped and PUSH payloads dropped.
                      An opcode HISTOGRAM was tried first and discarded: unrelated contracts
                      score 0.93 on it, so it could not tell two programs apart. 4-grams put
                      unrelated pairs at ~0.16 and matched pairs at ~0.66. The script measures
                      that null itself and prints it beside the result.
  state_var_match     how many storage-slot-bearing state variables we declare, against the
                      original source. Storage layout drives everything on chain.

Usage:
  python equivalence.py --run outputs/giga300_final --dataset giga300
  python equivalence.py --run outputs/giga300_final --dataset giga300 --novelty giga300/novelty.json
"""
import argparse, json, re, statistics
from collections import Counter
from pathlib import Path

import solcx
import evaluate as E
import prepare_functions as P

# ---------------------------------------------------------------- selectors

def selectors_from_tac(tac: str) -> set:
    """The selectors the ORIGINAL bytecode actually dispatches on, as Gigahorse recovered them."""
    out = set()
    for m in re.finditer(r'^//\s+(\w+\([^)]*\))\s+\[(0x[0-9a-fA-F]+)\]', tac, re.M):
        sig = m.group(1)
        if not sig.startswith('fallback'):
            out.add(sig)
    return out


def selectors_from_abi(abis: dict) -> set:
    best = set()
    for ab in (abis or {}).values():
        s = E.abi_sigs(ab)
        if len(s) > len(best):
            best = s
    return best


# ---------------------------------------------------------------- bytecode

_METADATA = re.compile(r'a165627a7a72305820[0-9a-f]{64}0029$|a2646970667358[0-9a-f]*0033$')


def strip_metadata(hexstr: str) -> str:
    h = hexstr.lower().lstrip('0x')
    return _METADATA.sub('', h)


def opcode_seq(hexstr: str) -> list:
    """The opcode sequence, PUSH payloads dropped so constants do not drive the comparison."""
    h = strip_metadata(hexstr)
    b = bytes.fromhex(h[:len(h) // 2 * 2]) if h else b''
    out, i = [], 0
    while i < len(b):
        op = b[i]
        out.append(op)
        if 0x60 <= op <= 0x7f:          # PUSH1..PUSH32 carry inline data
            i += op - 0x5f
        i += 1
    return out


def opcode_ngrams(hexstr: str, k: int = 4) -> set:
    seq = opcode_seq(hexstr)
    return {tuple(seq[i:i + k]) for i in range(len(seq) - k + 1)}


def jaccard(a: set, b: set) -> float:
    if not a or not b:
        return 0.0
    return len(a & b) / len(a | b)


def compile_runtime(source: str, version: str) -> str:
    """Recompile our output and return the runtime bytecode of its largest contract."""
    try:
        out = solcx.compile_source(source, solc_version=version,
                                   output_values=['bin-runtime'], allow_empty=True)
    except Exception:
        return ''
    best = ''
    for v in out.values():
        b = v.get('bin-runtime') or ''
        if len(b) > len(best):
            best = b
    return best


# ---------------------------------------------------------------- state vars

_STATE = re.compile(
    r'^\s*(?:mapping\s*\([^;]*?\)|uint\d*|int\d*|address|bool|string|bytes\d*|\w+)\s+'
    r'(?:public\s+|private\s+|internal\s+|constant\s+)*([A-Za-z_$][\w$]*)\s*(?:=|;)', re.M)


def state_vars(source: str) -> set:
    """Declared state variables, excluding anything inside a function body."""
    src = P.strip_comments(source)
    names = set()
    for u in P.split_units(src):
        for m in P.split_members(u['body']):
            if m['kind'] == 'var' and m['name'] and 'constant' not in m['text']:
                names.add(m['name'])
    return names


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--dataset', default='giga300')
    ap.add_argument('--novelty', default=None)
    a = ap.parse_args()
    run, ds = Path(a.run), Path(a.dataset)
    novelty = json.load(open(a.novelty)) if a.novelty else {}

    rows = []
    for d in sorted(run.iterdir()):
        f = d / 'source.sol'
        if not f.exists():
            continue
        cid = d.name
        src = f.read_text()
        ver = E.pick_solc(src)
        ok, abis, _ = E.compile_src(src, ver)

        cdir = ds / 'dataset' / cid
        tac = (cdir / 'gigahorse.tac').read_text(errors='ignore')
        truth_bc = (cdir / 'bytecode.txt').read_text(errors='ignore').strip()
        truth_src = (cdir / 'source.sol').read_text(errors='ignore')

        want = selectors_from_tac(tac)
        got = selectors_from_abi(abis) if ok else set()
        recall = len(got & want) / len(want) if want else None
        prec = len(got & want) / len(got) if got else (None if not want else 0.0)
        f1 = (2 * recall * prec / (recall + prec)) if (recall and prec) else (0.0 if ok else None)

        bsim = None
        if ok:
            mine = compile_runtime(src, ver)
            if mine and truth_bc:
                bsim = jaccard(opcode_ngrams(mine), opcode_ngrams(truth_bc))

        tv, ov = state_vars(truth_src), state_vars(src)
        svm = len(ov & tv) / len(tv) if tv else None

        rows.append({'id': cid, 'bucket': novelty.get(cid, {}).get('bucket'), 'compiles': ok,
                     'selector_recall': recall, 'selector_precision': prec, 'selector_f1': f1,
                     'bytecode_similarity': bsim, 'state_var_match': svm,
                     'n_selectors_expected': len(want)})
        if ok:
            print(f"{cid}  recall={recall if recall is None else round(recall,2)}  "
                  f"prec={prec if prec is None else round(prec,2)}  "
                  f"bytecode={bsim if bsim is None else round(bsim,3)}  "
                  f"vars={svm if svm is None else round(svm,2)}")

    def mean(key, subset=None):
        xs = [r[key] for r in (subset or rows) if r[key] is not None]
        return round(statistics.mean(xs), 3) if xs else None

    comp = [r for r in rows if r['compiles']]
    summary = {
        'contracts': len(rows),
        'compiling': len(comp),
        'among_compiling': {
            'selector_recall': mean('selector_recall', comp),
            'selector_precision': mean('selector_precision', comp),
            'selector_f1': mean('selector_f1', comp),
            'bytecode_similarity': mean('bytecode_similarity', comp),
            'state_var_match': mean('state_var_match', comp),
            'perfect_selector_recall': sum(1 for r in comp if r['selector_recall'] == 1.0),
        },
        'all_contracts_state_var_match': mean('state_var_match'),
    }
    if novelty:
        summary['by_novelty'] = {}
        for b in ('novel', 'similar', 'near-duplicate'):
            sub = [r for r in comp if r['bucket'] == b]
            if sub:
                summary['by_novelty'][b] = {
                    'n_compiling': len(sub),
                    'selector_recall': mean('selector_recall', sub),
                    'bytecode_similarity': mean('bytecode_similarity', sub),
                    'state_var_match': mean('state_var_match', sub),
                }

    # What would this similarity score for UNRELATED contracts? Without that, the number
    # cannot be read. Sample mismatched pairs from the same corpus.
    import random
    pool = [c for c in (ds / 'dataset').iterdir() if (c / 'bytecode.txt').exists()]
    grams = {}
    for c in pool[:150]:
        g = opcode_ngrams((c / 'bytecode.txt').read_text(errors='ignore').strip())
        if len(g) > 50:
            grams[c.name] = g
    names = list(grams)
    if len(names) > 5:
        random.seed(0)
        null = [jaccard(grams[x], grams[y])
                for x, y in ((random.choice(names), random.choice(names)) for _ in range(400))
                if x != y]
        summary['bytecode_similarity_null'] = round(statistics.mean(null), 3)
        summary['bytecode_similarity_separation'] = (
            round(summary['among_compiling']['bytecode_similarity'] - summary['bytecode_similarity_null'], 3)
            if summary['among_compiling']['bytecode_similarity'] is not None else None)

    json.dump({'summary': summary, 'rows': rows}, open(run / 'equivalence.json', 'w'), indent=1)
    print('\n==== SEMANTIC EQUIVALENCE', run, '====')
    print(f"contracts {summary['contracts']}  compiling {summary['compiling']}")
    for k, v in summary['among_compiling'].items():
        print(f'  {k:26s} {v}')
    if 'bytecode_similarity_null' in summary:
        print(f"  {'(null: unrelated pairs)':26s} {summary['bytecode_similarity_null']}"
              f"   separation {summary['bytecode_similarity_separation']:+}")
    for b, v in summary.get('by_novelty', {}).items():
        print(f"  {b:16s} n={v['n_compiling']:3d}  recall={v['selector_recall']}  "
              f"bytecode={v['bytecode_similarity']}  vars={v['state_var_match']}")


if __name__ == '__main__':
    main()
