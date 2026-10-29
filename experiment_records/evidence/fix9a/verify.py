# Independent verification scorer (written fresh; does not reuse final_cmp.py). Read-only.
import sys, os, re, json
sys.path.insert(0, '/home/btechproject/Decompiler'); import evaluate as E
from multiprocessing import Pool
clean = set(json.load(open('giga300/uncontaminated.json')))
dev = {c: j for c, j, *_ in json.load(open('experiment_records/evidence/dev_overlap.json'))}
SETS = {'285': ('giga300/dataset', sorted(c for c in os.listdir('outputs/giga300_v6_fix9a_llm') if c.startswith('b0')),
                {'rules': ('giga300_{r}_fix_rep8', 'giga300_{r}_fix9a'), 'chain': ('giga300_{r}_fix_rep8_llm', 'giga300_{r}_fix9a_llm')}),
        'dev68': ('giga700-dataset/dataset', sorted(dev), {'rules': ('val_dev_{r}_fix8', 'val_dev_{r}_fix9a'), 'chain': ('val_dev_{r}_fix8_llm', 'val_dev_{r}_fix9a_llm')}),
        'pilot10': ('indep_eval/pilot/dataset', json.load(open('indep_eval/pilot/ids_primary.json')), {'rules': ('indep_pilot_{r}_fix8', 'indep_pilot_{r}_fix9a'), 'chain': ('indep_pilot_{r}_fix8_llm', 'indep_pilot_{r}_fix9a_llm')})}
def one(a):
    d, c, root = a
    s = open(f'outputs/{d}/{c}/source.sol').read()
    ok, abis, _ = E.compile_src(s, E.pick_solc(s)); nf = len(re.findall(r'\bfunction\s+\w+', s))
    T = E.true_sigs(open(f'{root}/{c}/gigahorse.tac').read())
    sig = set().union(*(E.abi_sigs(x) for x in abis.values())) if ok and abis else set()
    return a, dict(good=bool(ok and nf > 0), cov=len(sig & T) / len(T) if ok and T else None, nf=nf, sig=sorted(sig))
jobs = [(cfg[k][i].format(r=r), c, root) for n, (root, ids, cfg) in SETS.items() for k in cfg for i in (0, 1) for r in ('v6', 'v8') for c in ids]
with Pool(16) as p: res = dict(p.map(one, jobs, chunksize=4))
out = {}
for n, (root, ids, cfg) in SETS.items():
    for k in cfg:
        g = lambda i, r, c: res[(cfg[k][i].format(r=r), c, root)]
        row = {}
        for i, tag in ((0, 'fix8'), (1, 'fix9a')):
            u = [c for c in ids if g(i, 'v6', c)['good'] or g(i, 'v8', c)['good']]
            row[tag] = dict(v6=sum(g(i, 'v6', c)['good'] for c in ids), v8=sum(g(i, 'v8', c)['good'] for c in ids), union=len(u),
                            clean=len(set(u) & clean) if n == '285' else None, indep=len([c for c in u if dev.get(c, 1) < .30]) if n == 'dev68' else None)
        loss = [(r, c) for r in ('v6', 'v8') for c in ids if g(0, r, c)['good'] and not g(1, r, c)['good']]
        uloss = [c for c in ids if (g(0, 'v6', c)['good'] or g(0, 'v8', c)['good']) and not (g(1, 'v6', c)['good'] or g(1, 'v8', c)['good'])]
        covd = [(r, c, g(0, r, c)['cov'], g(1, r, c)['cov']) for r in ('v6', 'v8') for c in ids if g(0, r, c)['cov'] is not None and (g(1, r, c)['cov'] is None or g(1, r, c)['cov'] < g(0, r, c)['cov'] - 1e-9)]
        sigl = [(r, c, sorted(set(g(0, r, c)['sig']) - set(g(1, r, c)['sig']))) for r in ('v6', 'v8') for c in ids if g(0, r, c)['good'] and g(1, r, c)['good'] and set(g(0, r, c)['sig']) - set(g(1, r, c)['sig'])]
        nfd = [(r, c) for r in ('v6', 'v8') for c in ids if g(1, r, c)['nf'] < g(0, r, c)['nf']]
        out[f'{n}/{k}'] = dict(counts=row, per_round_losses=loss, union_losses=uloss, coverage_drops=covd, selectors_removed=sigl, function_count_drops=nfd)
        print(f'{n:8} {k:5} fix8 {row["fix8"]}  fix9a {row["fix9a"]}')
        print(f'{"":14} losses {loss} union_losses {uloss} coverage_drops {covd} selectors_removed {sigl} fn_count_drops {nfd}')
json.dump(out, open(sys.argv[1], 'w'), indent=1, default=str)
