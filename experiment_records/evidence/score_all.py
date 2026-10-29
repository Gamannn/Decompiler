# read-only: score every outputs/* dir -> all_scores.json {dir: {cid: [ok, good]}}
import sys, json, re
sys.path.insert(0, '/home/btechproject/Decompiler')
from pathlib import Path
from multiprocessing import Pool
import evaluate as E
P = Path('/home/btechproject/Decompiler/outputs')
def one(a):
    d, c = a
    f = P/d/c/'source.sol'
    if not f.exists(): return d, c, None
    s = f.read_text()
    try: ok, _, _ = E.compile_src(s, E.pick_solc(s))
    except Exception: ok = False
    nf = len(re.findall(r'\bfunction\s+\w+', s))
    return d, c, [bool(ok), bool(ok and nf > 0)]
if __name__ == '__main__':
    prev = {}
    out_f = Path(sys.argv[1])
    dirs = [d.name for d in P.iterdir() if d.is_dir() and not d.name.startswith(('oracle', 'indep_pilot'))]
    jobs = [(d, c.name) for d in dirs for c in (P/d).iterdir() if c.is_dir()]
    out = {d: {} for d in dirs}
    with Pool(16) as pool:
        for d, c, r in pool.imap_unordered(one, jobs, chunksize=8):
            if r is not None: out[d][c] = r
    json.dump(out, open(out_f, 'w'))
    for d in sorted(dirs): print(f'{d:32} n={len(out[d]):3} ok={sum(v[0] for v in out[d].values()):3} good={sum(v[1] for v in out[d].values()):3}')
