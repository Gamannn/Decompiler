"""Rebuild <out>/<id>/source.sol from <in>/<id>/result.json with the current decompile.assemble."""
import sys, json, shutil
sys.path.append('/home/btechproject/Decompiler')   # the frozen code tree on PYTHONPATH must win
from pathlib import Path
import decompile as D
src, out = Path(sys.argv[1]), Path(sys.argv[2])
same = diff = 0
for d in sorted(src.iterdir()):
    f = d / 'result.json'
    if not f.exists(): continue
    r = json.load(open(f))
    s = D.assemble(r['skeleton'], [x['solidity'] for x in r['functions']], r.get('support'))
    (out / d.name).mkdir(parents=True, exist_ok=True)
    shutil.copy(f, out / d.name / 'result.json')
    (out / d.name / 'source.sol').write_text(s)
    if len(sys.argv) > 3:
        ref = Path(sys.argv[3]) / d.name / 'source.sol'
        if ref.exists():
            same += ref.read_text() == s; diff += ref.read_text() != s
print('written', len(list(out.iterdir())), 'match ref', same, 'differ', diff)
