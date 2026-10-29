#!/usr/bin/env python3
"""Score an independent evaluation. score.py with the two arms made a runtime choice (--arms)
and the server paths made portable, so it also runs on the Mac; everything else is score.py verbatim.
Written 28 Oct for EXP-21 (batch7). The frozen score.py is left untouched.

Two arms (control first) x two rounds (v6, v8), all from the SAME raw generations.
Directories: <prefix>_<round>_{raw, <arm>, <arm>_llm}. For batch7: --arms base,fix9a.

Honesty rules built in (see CLAUDE.md, 14 Oct plan):
  * success = compile_src ok AND at least one function (empty shells are not successes)
  * an error instance is RESOLVED only if the contract ends up compiling AND the offending identifier is
    still in the source; "removed" (deleted to compile) and "masked" (no longer reported while the file
    still fails -- solc stops early, so unverifiable) are reported separately, never as fixed
  * a selector that is right in the raw generation (matches the bytecode) and missing after repair is
    flagged UNACCEPTABLE automatically; manual semantic labels go in review_template.csv
"""
import argparse, csv, json, math, random, re, sys
from collections import Counter
from pathlib import Path

_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(_ROOT / 'indep_eval/code_fix8'))   # token_at/_errors_of/declared_names: taken from
sys.path.append(str(_ROOT))                               # code_fix8 deliberately, so a fix9a-arm score is
                                                          # measured by exactly the helpers the 285 fix9a
                                                          # numbers were measured by (fix9a changes other
                                                          # parts of repair.py, not these three)
import evaluate as E
import repair as R

ROUNDS = ('v6', 'v8')
ARMS = ('base', 'fix8')   # replaced by --arms; ARMS[0] is the control


def err_class(msg):
    if 'Undeclared identifier' in msg or 'not found or not unique' in msg: return 'undeclared'
    if msg.startswith('Member "') or 'Member "' in msg: return 'member'
    if 'Wrong argument count' in msg or 'Different number of arguments' in msg: return 'arity'
    if 'already declared' in msg: return 'redeclared'
    if re.search(r'convertible|conversion|Invalid type|not compatible|Return argument type', msg): return 'type'
    if re.search(r'Expected|ParserError|Unexpected|Invalid token', msg): return 'parse'
    return 'other'


def nfun(src): return len(re.findall(r'\bfunction\s+\w+', src))


def analyse(src):
    """(success, compiles, abi_sigs_main, abi_sigs_all, error instances [(class, token, msg)])"""
    ver = E.pick_solc(src)
    ok, abis, _ = E.compile_src(src, ver)
    main = all_ = set()
    if ok and abis:
        main = E.abi_sigs(max(abis.values(), key=lambda ab: len(E.abi_sigs(ab))))
        all_ = set().union(*(E.abi_sigs(ab) for ab in abis.values()))
    inst = []
    if not ok:
        _, errs = R._errors_of(src, ver)
        lines = src.splitlines()
        for l, c, t in errs:
            inst.append((err_class(t), R.token_at(lines, l, c)[0], t))
    return ok and nfun(src) > 0, ok, main, all_, inst


def events(src):
    s = re.sub(r'//[^\n]*|/\*.*?\*/', '', src, flags=re.S)
    return {(m.group(1), len([p for p in m.group(2).split(',') if p.strip()]))
            for m in re.finditer(r'\bevent\s+(\w+)\s*\(([^)]*)\)', s)}


def wilson(k, n, z=1.96):
    if n == 0: return (None, None)
    p = k / n; d = 1 + z * z / n; c = p + z * z / (2 * n); h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (round((c - h) / d, 4), round((c + h) / d, 4))


def mcnemar_exact(b, c):
    """two-sided exact binomial p on discordant pairs b (control-only) vs c (treatment-only)."""
    n = b + c
    if n == 0: return 1.0
    k = min(b, c)
    p = sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n
    return min(1.0, 2 * p)


def boot_diff(a, b, iters=10000, seed=0):
    rnd = random.Random(seed); n = len(a)
    ds = sorted(sum(b[i] - a[i] for i in (rnd.randrange(n) for _ in range(n))) / n for _ in range(iters))
    return (round(ds[int(0.025 * iters)], 4), round(ds[int(0.975 * iters)], 4))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dataset', required=True)
    ap.add_argument('--ids', required=True)
    ap.add_argument('--prefix', required=True)
    ap.add_argument('--out', required=True)
    ap.add_argument('--overlap', default=None, help='json {id: maxJ} for similarity-bin subsets')
    ap.add_argument('--arms', default='base,fix8',
                    help='two arm names, control first; they are the output-dir suffixes '
                         '(<prefix>_<round>_<arm> and _<arm>_llm) and the aggregate keys')
    a = ap.parse_args()
    global ARMS
    ARMS = tuple(x.strip() for x in a.arms.split(','))
    if len(ARMS) != 2: sys.exit('--arms needs exactly two names, control first')
    A1, A2 = ARMS
    ids = json.load(open(a.ids)); out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    ds = Path(a.dataset) / 'dataset'
    overlap = json.load(open(a.overlap)) if a.overlap else {}
    d = lambda r, st: Path(f'{a.prefix}_{r}_{st}')

    per, inst_rows = [], []
    for cid in ids:
        tac = (ds / cid / 'gigahorse.tac').read_text(errors='ignore')
        truth_src = (ds / cid / 'source.sol').read_text(errors='ignore') if (ds / cid / 'source.sol').exists() else ''
        true_sigs = E.true_sigs(tac)
        raw = {}
        for r in ROUNDS:
            f = d(r, 'raw') / cid / 'source.sol'
            raw[r] = f.read_text() if f.exists() else ''
        raw_an = {r: analyse(raw[r]) for r in ROUNDS}
        keys = {r: {(c, t) for c, t, _ in raw_an[r][4] if t} for r in ROUNDS}
        common = keys['v6'] & keys['v8']
        row = dict(id=cid, maxJ=overlap.get(cid), n_true_sigs=len(true_sigs))
        for r in ROUNDS:
            row[f'{r}_raw_ok'] = raw_an[r][0]
            declared = R.declared_names(raw[r]) if raw[r] else set()
            for arm in ARMS:
                for st, tag in ((arm, 'rules'), (f'{arm}_llm', 'full')):
                    f = d(r, st) / cid / 'source.sol'
                    src = f.read_text() if f.exists() else ''
                    good, ok, main_s, all_s, fin = analyse(src)
                    row[f'{r}_{arm}_{tag}_ok'] = good
                    if tag != 'full': continue
                    row[f'{r}_{arm}_nfun'] = nfun(src)
                    row[f'{r}_{arm}_cov_main'] = round(len(main_s & true_sigs) / len(true_sigs), 3) if good and true_sigs else None
                    row[f'{r}_{arm}_cov_any'] = round(len(all_s & true_sigs) / len(true_sigs), 3) if good and true_sigs else None
                    raw_right = {s for s in true_sigs if re.search(rf'\bfunction\s+{re.escape(s.split("(")[0])}\s*\(', raw[r])}
                    broke = sorted(raw_right - all_s) if good else []
                    row[f'{r}_{arm}_selectors_broken'] = ';'.join(broke)
                    row[f'{r}_{arm}_fn_drop'] = max(0, nfun(raw[r]) - nfun(src))
                    if truth_src and good:
                        te, fe = events(truth_src), events(src)
                        row[f'{r}_{arm}_event_recall'] = round(len(te & fe) / len(te), 3) if te else None
                    row[f'{r}_{arm}_unacceptable'] = bool(broke) or (ok and nfun(src) == 0)
                    fin_keys = {(c, t) for c, t, _ in fin}; fin_toks = {t for _, t, _ in fin}
                    for c, t, msg in raw_an[r][4]:
                        if not t: continue
                        present = re.search(rf'(?<![\w$]){re.escape(t)}(?![\w$])', src) is not None
                        if good: status = 'resolved' if present else 'removed'
                        elif (c, t) in fin_keys: status = 'still'
                        elif t in fin_toks: status = 'changed'
                        else: status = 'masked'
                        inst_rows.append(dict(id=cid, round=r, arm=arm, cls=c, token=t,
                                              sibling_scope=(c == 'undeclared' and t in declared),
                                              common=(c, t) in common, status=status, msg=msg[:120]))
        for arm in ARMS:
            row[f'union_{arm}_ok'] = row[f'v6_{arm}_full_ok'] or row[f'v8_{arm}_full_ok']
        per.append(row)

    # ---------------- aggregates ----------------
    n = len(per); agg = {'n': n, 'definition': 'success = compiles and has >= 1 function'}
    for scope in ('v6', 'v8', 'union'):
        key = lambda arm: f'{scope}_{arm}_full_ok' if scope != 'union' else f'union_{arm}_ok'
        b = [int(p[key(A1)]) for p in per]
        f = [int(p[key(A2)]) for p in per]
        bo = sum(1 for x, y in zip(b, f) if x and not y); fo = sum(1 for x, y in zip(b, f) if y and not x)
        agg[scope] = {A1: sum(b), A2: sum(f), f'{A1}_ci': wilson(sum(b), n), f'{A2}_ci': wilson(sum(f), n),
                      f'{A1}_only_REGRESSIONS': bo, f'{A2}_only': fo,
                      'mcnemar_p': round(mcnemar_exact(bo, fo), 4), 'diff_ci_boot': boot_diff(b, f)}
    for r in ROUNDS:
        for arm in ARMS:
            agg[f'{r}_{arm}_rules'] = sum(p[f'{r}_{arm}_rules_ok'] for p in per)
            agg[f'{r}_{arm}_unacceptable'] = sum(p[f'{r}_{arm}_unacceptable'] for p in per)
            agg[f'{r}_{arm}_selector_breaks'] = sum(bool(p[f'{r}_{arm}_selectors_broken']) for p in per)
        agg[f'{r}_raw'] = sum(p[f'{r}_raw_ok'] for p in per)
    for sel, name in ((lambda x: x['common'], 'common'), (lambda x: x['sibling_scope'], 'sibling_scope'),
                      (lambda x: True, 'all_instances')):
        for arm in ARMS:
            xs = [x for x in inst_rows if x['arm'] == arm and sel(x)]
            cnt = Counter(x['status'] for x in xs)
            agg[f'{name}_{arm}'] = dict(n=len(xs), **cnt, resolution_rate=round(cnt['resolved'] / len(xs), 4) if xs else None)
        # CONTRACT level is the headline: a few contracts carry dozens of instances each, so instance rates
        # are dominated by them (dev68 smoke test: sibling instances 4.9% -> 45.9% while compiles barely moved)
        for arm in ARMS:
            grp = {}
            for x in inst_rows:
                if x['arm'] == arm and sel(x): grp.setdefault((x['id'], x['round']), []).append(x['status'])
            ok_c = sum(all(s == 'resolved' for s in v) for v in grp.values())
            agg[f'{name}_{arm}_contracts'] = dict(n=len(grp), all_resolved=ok_c, rate=round(ok_c / len(grp), 4) if grp else None,
                                                  ci=wilson(ok_c, len(grp)))
    for arm in ARMS:   # target (sibling/common) gone from the error list while the contract still fails
        agg[f'target_gone_still_failing_{arm}'] = len({(x['id'], x['round']) for x in inst_rows
                                                       if x['arm'] == arm and (x['sibling_scope'] or x['common'])
                                                       and x['status'] in ('masked', 'changed')})
    if overlap:
        for lo, hi in ((0, 0.15), (0.15, 0.30), (0.30, 1.01)):
            sub = [p for p in per if p['maxJ'] is not None and lo <= p['maxJ'] < hi]
            agg[f'union_maxJ_{lo}-{hi}'] = {'n': len(sub),
                A1: sum(p[f'union_{A1}_ok'] for p in sub), A2: sum(p[f'union_{A2}_ok'] for p in sub),
                f'{A2}_ci': wilson(sum(p[f'union_{A2}_ok'] for p in sub), len(sub))}

    with open(out / 'per_contract.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=sorted({k for p in per for k in p}, key=lambda k: (k != 'id', k))); w.writeheader(); w.writerows(per)
    with open(out / 'instances.csv', 'w', newline='') as fh:
        w = csv.DictWriter(fh, fieldnames=list(inst_rows[0]) if inst_rows else ['id']); w.writeheader(); w.writerows(inst_rows)
    with open(out / 'review_template.csv', 'w', newline='') as fh:   # every contract whose outcome differs by arm
        w = csv.writer(fh); w.writerow(['id', 'round', f'{A1}_ok', f'{A2}_ok', 'label(faithful|drift|unacceptable)', 'notes'])
        for p in per:
            for r in ROUNDS:
                if p[f'{r}_{A1}_full_ok'] != p[f'{r}_{A2}_full_ok']:
                    w.writerow([p['id'], r, p[f'{r}_{A1}_full_ok'], p[f'{r}_{A2}_full_ok'], '', ''])
    json.dump(agg, open(out / 'aggregate.json', 'w'), indent=1)
    print(json.dumps({k: agg[k] for k in ('n', 'v6', 'v8', 'union')}, indent=1))


if __name__ == '__main__':
    main()
