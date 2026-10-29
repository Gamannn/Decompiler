import sys, json, re, os
sys.path.insert(0, '/home/btechproject/Decompiler'); sys.path.insert(0, '/home/btechproject/Decompiler/indep_eval/code_fix9a')
import evaluate as E, repair as R9
from collections import Counter
clean = set(json.load(open('giga300/uncontaminated.json')))
dev = {c: j for c, j, _, _ in json.load(open('experiment_records/evidence/dev_overlap.json'))}
prim = [l.split(',')[0] for l in open('indep_eval/results_pilot_primary/per_contract.csv').read().splitlines()[1:]]
def tac(c):
    for p in [f'giga300/dataset/{c}/gigahorse.tac', f'giga700-dataset/dataset/{c}/gigahorse.tac', f'indep_eval/pilot/dataset/{c}/gigahorse.tac']:
        if os.path.exists(p): return open(p).read()
def fn(s): return Counter(re.findall(r'\bfunction\s+([A-Za-z_$][\w$]*)\s*\(', R9._mask(s)))
def sc(d, c):
    f = f'outputs/{d}/{c}/source.sol'
    if not os.path.exists(f): return None
    s = open(f).read(); ok, abis, err = E.compile_src(s, E.pick_solc(s)); nf = len(re.findall(r'\bfunction\s+\w+', s))
    T = E.true_sigs(tac(c)); allsig = set().union(*(E.abi_sigs(a) for a in abis.values())) if ok and abis else set()
    return dict(good=bool(ok and nf > 0), ok=ok, nf=nf, cov=(round(len(allsig & T) / len(T), 3) if ok and T else None), fns=fn(s), err=err[err.find('Error'):][:80] if not ok else '')
sets = {
 '285': dict(ids=sorted(os.listdir('outputs/giga300_v6_fix9a_llm')), raw='giga300_{r}', a='giga300_{r}_fix_rep8_llm', b='giga300_{r}_fix9a_llm', ar='giga300_{r}_fix_rep8', br='giga300_{r}_fix9a'),
 'dev68': dict(ids=sorted(dev), raw='dev_{r}', a='val_dev_{r}_fix8_llm', b='val_dev_{r}_fix9a_llm', ar='val_dev_{r}_fix8', br='val_dev_{r}_fix9a'),
 'pilot10': dict(ids=prim, raw='indep_pilot_{r}_raw', a='indep_pilot_{r}_fix8_llm', b='indep_pilot_{r}_fix9a_llm', ar='indep_pilot_{r}_fix8', br='indep_pilot_{r}_fix9a'),
}
out = {}
for name, cfg in sets.items():
    ids = [c for c in cfg['ids'] if os.path.isdir(f"outputs/{cfg['a'].format(r='v6')}/{c}")]
    res = {}
    for r in ['v6', 'v8']:
        for k in ['a', 'b', 'ar', 'br']:
            res[(r, k)] = {c: sc(cfg[k].format(r=r), c) for c in ids}
    g = lambda r, k, c: bool(res[(r, k)][c] and res[(r, k)][c]['good'])
    summ = {}
    for k in ['ar', 'br', 'a', 'b']:
        u = [c for c in ids if g('v6', k, c) or g('v8', k, c)]
        summ[k] = dict(v6=sum(g('v6', k, c) for c in ids), v8=sum(g('v8', k, c) for c in ids), union=len(u),
                       clean=len(set(u) & clean) if name == '285' else None,
                       indep22=len([c for c in u if dev.get(c, 1) < 0.30]) if name == 'dev68' else None)
    changed = []
    for r in ['v6', 'v8']:
        for c in ids:
            A, B = res[(r, 'a')][c], res[(r, 'b')][c]
            if open(f"outputs/{cfg['a'].format(r=r)}/{c}/source.sol").read() == open(f"outputs/{cfg['b'].format(r=r)}/{c}/source.sol").read(): continue
            rawf = f"outputs/{cfg['raw'].format(r=r)}/{c}/source.sol"
            rawfn = fn(open(rawf).read()) if os.path.exists(rawf) else Counter()
            changed.append(dict(set=name, round=r, id=c, fix8_ok=A['good'], fix9a_ok=B['good'], fix8_cov=A['cov'], fix9a_cov=B['cov'],
                                fix8_nf=A['nf'], fix9a_nf=B['nf'], fix8_fn_lost_vs_raw=sorted((rawfn - A['fns']).elements()),
                                fix9a_fn_lost_vs_raw=sorted((rawfn - B['fns']).elements()), fix9a_err=B['err']))
    losses = [(r, c) for r in ['v6', 'v8'] for c in ids if g(r, 'a', c) and not g(r, 'b', c)]
    gains = [(r, c) for r in ['v6', 'v8'] for c in ids if g(r, 'b', c) and not g(r, 'a', c)]
    covdrop = [(r, c) for r in ['v6', 'v8'] for c in ids if g(r, 'a', c) and g(r, 'b', c) and (res[(r, 'b')][c]['cov'] or 0) < (res[(r, 'a')][c]['cov'] or 0)]
    out[name] = dict(summary=summ, changed=changed, losses=losses, gains=gains, cov_drops=covdrop)
    print(f'== {name}: rules fix8 {summ["ar"]} -> fix9a {summ["br"]}')
    print(f'   full chain fix8 {summ["a"]} -> fix9a {summ["b"]}')
    print('   per-round LOSSES', losses, '| gains', gains, '| coverage drops', covdrop)
    for ch in changed: print('   ', ch)
json.dump(out, open(f'{sys.argv[1]}/fix9a_results.json', 'w'), indent=1, default=str)
