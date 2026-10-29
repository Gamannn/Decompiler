import sys,re,json
sys.path.insert(0,'/home/btechproject/Decompiler')
import evaluate as E
from pathlib import Path
ids=[l.split(',')[0] for l in open('indep_eval/results_pilot_primary/per_contract.csv').read().splitlines()[1:]]
def fixed_pick(s):
    m=re.search(r'pragma solidity\s*([^;]+);',s); spec=m.group(1).strip() if m else ''
    mm=re.search(r'(\d+)\.(\d+)(?:\.(\d+))?',spec)
    return E.pick_solc(s) if not mm or mm.group(3) else E.ERA_LATEST.get(f'{mm.group(1)}.{mm.group(2)}', '0.4.26')
for c in ids:
  for r in ['v6','v8']:
    for st in ['raw','base','base_llm','fix8','fix8_llm']:
      f=Path(f'outputs/indep_pilot_{r}_{st}/{c}/source.sol')
      if not f.exists(): print(c,r,st,'MISSING'); continue
      s=f.read_text(); prag=(re.search(r'pragma solidity\s*([^;]+);',s) or [None,'-'])[1]
      v=E.pick_solc(s); ok,a,e=E.compile_src(s,v)
      v2=fixed_pick(s); ok2,_,e2=(ok,a,e) if v2==v else E.compile_src(s,v2)
      nf=len(re.findall(r'\bfunction\s+\w+',s))
      print(f'{c[:28]:28} {r} {st:9} prag={prag:10} solc={v:7} ok={int(ok)} nf={nf:2} | {e[:110]}' + (f'\n{"":45}WITH {v2}: ok={int(ok2)} | {e2[:110]}' if v2!=v else ''))
