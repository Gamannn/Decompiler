# Replay fix8 repair.main on a COPY of a run dir, logging every drop-duplicate edit.
import sys, json, re, builtins
sys.path.insert(0, '/home/btechproject/Decompiler/indep_eval/code_fix8'); sys.path.insert(1, '/home/btechproject/Decompiler')
import repair as R
events, pending = [], []
_orig = R.drop_declaration
def traced(source, line):
    L = source.splitlines()
    txt = L[line-1].strip() if line <= len(L) else ''
    m = re.search(r'\b(?:function|event|modifier|struct|contract)\s+(\w+)|(\w+)\s*(?:=|;)', txt)
    name = (m.group(1) or m.group(2)) if m else None
    others = [l.strip()[:90] for k, l in enumerate(L, 1) if k != line and name and re.search(rf'\b(function|event|modifier|struct)\s+{name}\b|\b{name}\s*(=|;)', l)][:3]
    pending.append(dict(line=line, dropped=txt[:110], name=name, others=others))
    return _orig(source, line)
R.drop_declaration = traced
def p(*a, **k):
    s = ' '.join(map(str, a)); m = re.match(r'(\S+): (REPAIRED|still fails)', s)
    if m:
        for e in pending: e['id'] = m.group(1); e['final'] = m.group(2)
        events.extend(pending); pending.clear()
    builtins.print(*a, **k)
R.print = p
sys.argv = ['repair.py', sys.argv[1]]; out = sys.argv[1]
R.main()
json.dump(events, open(out.rstrip('/') + '_drops.json', 'w'), indent=1)
