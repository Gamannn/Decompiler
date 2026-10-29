# read-only: score every stage dir on the 285 -> stages.json
import sys, json, re
sys.path.insert(0, '/home/btechproject/Decompiler')
from pathlib import Path
from multiprocessing import Pool
import evaluate as E
P = Path('/home/btechproject/Decompiler')
W = Path(__file__).parent
IDS = sorted(json.load(open(P/'giga300/ids.json'))) if (P/'giga300/ids.json').exists() else None
DIRS = []
for r in ['v6', 'v8']:
    DIRS += [f'giga300_{r}_asmfix', f'giga300_{r}_base_rep', f'giga300_{r}_base_rep_llm']
    for n in range(4, 9):
        DIRS += [f'giga300_{r}_fix_rep{n}', f'giga300_{r}_fix_rep{n}_llm']
def tac(c):
    for base in ['giga300/dataset', 'giga300']:
        f = P/base/c/'gigahorse.tac'
        if f.exists(): return f.read_text()
    return None
def one(args):
    d, c = args
    f = P/'outputs'/d/c/'source.sol'
    if not f.exists(): return d, c, None
    s = f.read_text()
    ok, abis, err = E.compile_src(s, E.pick_solc(s))
    nf = len(re.findall(r'\bfunction\s+\w+', s))
    cov = None; sigs = []
    if ok and abis:
        best = max(abis.values(), key=lambda ab: len(E.abi_sigs(ab)))
        sigs = sorted(E.abi_sigs(best))
        t = tac(c)
        if t:
            tru = E.true_sigs(t); cov = len(set(sigs) & tru) / len(tru) if tru else 1.0
    m = re.findall(r'Error: (.*)', err or '')
    return d, c, dict(good=bool(ok and nf > 0), ok=bool(ok), nf=nf, cov=cov, nerr=len(m), err=(m[0][:160] if m else ''))
if __name__ == '__main__':
    ids = sorted({p.name for p in (P/'outputs/giga300_v6_fix_rep8_llm').iterdir() if p.is_dir()})
    jobs = [(d, c) for d in DIRS for c in ids]
    out = {d: {} for d in DIRS}
    with Pool(12) as pool:
        for d, c, r in pool.imap_unordered(one, jobs, chunksize=8):
            out[d][c] = r
    json.dump(out, open(W/'stages.json', 'w'))
    for d in DIRS: print(d, sum(1 for r in out[d].values() if r and r['good']), '/', len(out[d]))
