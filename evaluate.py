#!/usr/bin/env python3
"""
Phase 6: score decompiler outputs against the held-out contracts.

For every outputs/<run>/<cid>/source.sol:
  compiles            whole file compiles with the solc version its own pragma asks for
  fn_compile_rate     each generated function compiles when placed alone inside the skeleton
  sig_coverage        public function signatures in the compiled ABI vs. the ones the bytecode really has
  era_match           predicted pragma major.minor == the original source's
  similarity          token-level similarity of each function to the original (0..1, proxy for CodeBLEU)

Usage:
  python evaluate.py --run outputs/oracle            # ceiling of the plumbing
  python evaluate.py --run outputs/qwen-run1         # the model
"""
import argparse, difflib, json, re, sys
from collections import Counter
from pathlib import Path
import solcx
import prepare_functions as P
import decompile as D

ERA_LATEST = {'0.4': '0.4.26', '0.5': '0.5.17', '0.6': '0.6.12', '0.7': '0.7.6', '0.8': '0.8.26'}
_installed = set(str(v) for v in solcx.get_installed_solc_versions())

def pick_solc(source: str) -> str:
    m = re.search(r'pragma solidity\s*([^;]+);', source)
    spec = m.group(1).strip() if m else '^0.4.24'
    exact = re.fullmatch(r'=?\s*(\d+\.\d+\.\d+)', spec)
    if exact:
        v = exact.group(1)
    else:
        mm = re.search(r'(\d+\.\d+)\.(\d+)', spec)
        era = mm.group(1) if mm else '0.4'
        v = ERA_LATEST.get(era, '0.4.26')
        if mm and (spec.startswith('=') or (spec.startswith('0') and '^' not in spec and '>' not in spec)):
            v = mm.group(0)
    if v not in _installed:
        try:
            solcx.install_solc(v, show_progress=False); _installed.add(v)
        except Exception:
            v = ERA_LATEST.get(v[:3], '0.4.26')
            if v not in _installed:
                solcx.install_solc(v, show_progress=False); _installed.add(v)
    return v

def compile_src(source: str, version: str):
    """-> (ok, abi_or_None, first_error_line)"""
    try:
        out = solcx.compile_source(source, solc_version=version, output_values=['abi'], allow_empty=True)
        abis = {}
        for k, v in out.items():
            abis[k.split(':')[-1]] = v['abi']
        return True, abis, ''
    except Exception as e:
        msg = str(e)
        err = next((l for l in msg.splitlines() if 'Error' in l), msg.splitlines()[0] if msg else 'unknown')
        return False, None, err[:300]

def abi_sigs(abi) -> set:
    def canon(t):
        return t.replace('tuple', '') if not t.startswith('tuple') else 'tuple'
    return {f"{f['name']}({','.join(canon(i['type']) for i in f['inputs'])})"
            for f in abi if f.get('type') == 'function'}

def true_sigs(tac: str) -> set:
    _, public, _ = P.parse_tac(tac)
    return {sig for sig, p in public.items() if p['name'] != 'fallback'}

_TOK = re.compile(r'[A-Za-z_]\w*|\d+|\S')
def similarity(a: str, b: str) -> float:
    ta, tb = _TOK.findall(a), _TOK.findall(b)
    return difflib.SequenceMatcher(None, ta, tb, autojunk=False).ratio() if ta and tb else 0.0

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--dataset', default='giga700-dataset')
    ap.add_argument('--no-fn-compile', action='store_true', help='skip the per-function compile (faster)')
    ap.add_argument('--novelty', default=None, help='novelty.json from novelty.py: also report metrics per bucket')
    a = ap.parse_args()
    run, ds = Path(a.run), Path(a.dataset)
    novelty = json.load(open(a.novelty)) if a.novelty else {}

    rows, errors = [], Counter()
    for d in sorted(run.iterdir()):
        if not (d / 'source.sol').exists(): continue
        cid = d.name
        src = (d / 'source.sol').read_text()
        res = json.load(open(d / 'result.json'))
        tac = (ds / 'dataset' / cid / 'gigahorse.tac').read_text(errors='ignore')
        truth_src = (ds / 'dataset' / cid / 'source.sol').read_text(errors='ignore')
        truth = P.build_contract(cid, tac, truth_src, (ds / 'dataset' / cid / 'bytecode.txt').read_text(), Counter())

        ver = pick_solc(src)
        ok, abis, err = compile_src(src, ver)
        if not ok: errors[re.sub(r'\d+', 'N', err)[:80]] += 1

        # signature coverage from the ABI of the main contract (the one with most functions)
        cov = extra = None
        if ok and abis:
            best = max(abis.values(), key=lambda ab: len(abi_sigs(ab)))
            pred, tru = abi_sigs(best), true_sigs(tac)
            cov = len(pred & tru) / len(tru) if tru else 1.0
            extra = len(pred - tru)

        # pragma era
        pm = re.search(r'pragma solidity\s*[^\d]*(\d+\.\d+)', src)
        tm = re.search(r'pragma solidity\s*[^\d]*(\d+\.\d+)', truth['pragma'] if truth else '')
        era = (pm.group(1) == tm.group(1)) if (pm and tm) else None

        # per-function: compile alone in the skeleton, and similarity to truth
        truth_fns = {r['id'].split('::', 1)[1]: P.unfence(r['completion'][0]['content']) for r in truth['functions']} if truth else {}
        fn_ok, fn_tot, sims = 0, 0, []
        for f in res['functions']:
            fn_tot += 1
            if not a.no_fn_compile:
                one = D.assemble(res['skeleton'], [f['solidity']])
                fn_ok += compile_src(one, ver)[0]
            sigs = f.get('sigs', [f['sig']])                 # a chunk answers several signatures at once
            want = '\n'.join(truth_fns[s] for s in sigs if s in truth_fns)
            if want:
                sims.append(similarity(f['solidity'], want))

        rows.append({'id': cid, 'bucket': novelty.get(cid, {}).get('bucket'),
                     'nearest_jaccard': novelty.get(cid, {}).get('jaccard'), 'solc': ver, 'compiles': ok, 'error': err, 'sig_coverage': cov, 'extra_sigs': extra,
                     'era_match': era, 'fn_total': fn_tot, 'fn_compile': (fn_ok / fn_tot) if (fn_tot and not a.no_fn_compile) else None,
                     'similarity': (sum(sims) / len(sims)) if sims else None, 'n_calls': res.get('n_calls')})
        print(f"{cid}  solc {ver:7s}  {'COMPILES' if ok else 'fails   '}  cov={cov if cov is None else round(cov,2)}  "
              f"fn_ok={rows[-1]['fn_compile'] if rows[-1]['fn_compile'] is None else round(rows[-1]['fn_compile'],2)}  "
              f"sim={None if rows[-1]['similarity'] is None else round(rows[-1]['similarity'],2)}  {err[:70]}")

    n = len(rows)
    def mean(key):
        xs = [r[key] for r in rows if r[key] is not None]
        return round(sum(xs) / len(xs), 3) if xs else None
    by_bucket = {}
    if novelty:
        for b in ('novel', 'similar', 'near-duplicate'):
            sub = [r for r in rows if r['bucket'] == b]
            if sub:
                sims = [r['similarity'] for r in sub if r['similarity'] is not None]
                by_bucket[b] = {'n': len(sub),
                                'compile_rate': round(sum(r['compiles'] for r in sub) / len(sub), 3),
                                'mean_similarity': round(sum(sims) / len(sims), 3) if sims else None}
    summary = {'contracts': n, 'by_novelty': by_bucket,
               'compile_rate': round(sum(r['compiles'] for r in rows) / n, 3),
               'fn_compile_rate': mean('fn_compile'),
               'sig_coverage_when_compiles': mean('sig_coverage'),
               'era_match_rate': mean('era_match'),
               'mean_similarity': mean('similarity'),
               'top_errors': errors.most_common(8)}
    json.dump({'summary': summary, 'rows': rows}, open(run / 'eval.json', 'w'), indent=1)
    print('\n==== SUMMARY', run, '====')
    for k, v in summary.items():
        if k not in ('top_errors', 'by_novelty'): print(f'{k:28s} {v}')
    for b, v in by_bucket.items():
        print(f"  {b:16s} n={v['n']:3d}  compile={v['compile_rate']}  sim={v['mean_similarity']}")
    print('top errors:')
    for e, c in summary['top_errors']: print(f'  {c:3d}  {e}')

if __name__ == '__main__':
    main()
