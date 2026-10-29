import sys, json, re, os
sys.path.insert(0, '/home/btechproject/Decompiler'); import evaluate as E
S = sys.argv[1]
def tac(c):
    for p in [f'giga300/dataset/{c}/gigahorse.tac', f'giga700-dataset/dataset/{c}/gigahorse.tac', f'indep_eval/pilot/dataset/{c}/gigahorse.tac']:
        if os.path.exists(p): return open(p).read()
def score(f, c):
    s = open(f).read(); ok, abis, err = E.compile_src(s, E.pick_solc(s))
    nf = len(re.findall(r'\bfunction\s+\w+', s)); T = E.true_sigs(tac(c))
    allsig = set().union(*(E.abi_sigs(a) for a in abis.values())) if ok and abis else set()
    # declared-name coverage for failing files: true selector names that still have a function declaration
    named = {t for t in T if re.search(rf'\bfunction\s+{re.escape(t.split("(")[0])}\s*\(', s)}
    return dict(ok=ok and nf > 0, nf=nf, cov=round(len(allsig & T)/len(T), 3) if ok else None, named=f'{len(named)}/{len(T)}', err=err[err.find('Error'):][:70] if not ok else '')
rows = []
for x in sorted(os.listdir(f'{S}/t1')):
    if not os.path.isdir(f'{S}/t1/{x}'): continue
    J9 = json.load(open(f'{S}/t1/{x}/repair.json')); J8 = json.load(open(f'{S}/t1_fix8/{x}/repair.json'))
    for c in sorted(J9):
        a = score(f'{S}/t1_fix8/{x}/{c}/source.sol', c); b = score(f'{S}/t1/{x}/{c}/source.sol', c)
        same = open(f'{S}/t1_fix8/{x}/{c}/source.sol').read() == open(f'{S}/t1/{x}/{c}/source.sol').read()
        print(f'{x} {c}: fix8 ok={a["ok"]} cov={a["cov"]} named={a["named"]} saved={J8[c]["fixed"] or J8[c]["partial"]} | fix9a ok={b["ok"]} cov={b["cov"]} named={b["named"]} saved={J9[c]["fixed"] or J9[c]["partial"]} identical={same}')
        print('     fix9a edits:', [e for e in J9[c]['edits'] if 'rename variable' in e or 'drop dup' in e][:6])
        if not b['ok']: print('     fix9a first error:', b['err'])
        rows.append(dict(set=x, id=c, fix8=a, fix9a=b, edits9=J9[c]['edits'], edits8=J8[c]['edits'], identical=same))
json.dump(rows, open(f'{S}/t1_compare.json', 'w'), indent=1)
