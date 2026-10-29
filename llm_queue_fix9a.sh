#!/bin/bash
# fix9a (EXP-19): model repair on the rule-stage files that fix9a changed and that still fail.
# Same chain as fix8: single-window (llm_repair.py) then multi-location (--skip-single). Code: indep_eval/code_fix9a.
cd ~/Decompiler
PY=./.venv-gpu/bin/python; C=indep_eval/code_fix9a
declare -A IDS=( [v6]="b04_contract_143 b05_contract_074 b05_contract_089 b05_contract_119 b05_contract_188"
                 [v8]="b05_contract_060 b05_contract_087 b05_contract_095 b05_contract_199" )
for r in v6 v8; do
  D=outputs/giga300_${r}_fix9a_sub; rm -rf $D; mkdir -p $D
  for c in ${IDS[$r]}; do cp -r outputs/giga300_${r}_fix9a/$c $D/; done
  PYTHONPATH=$C:. $PY $C/llm_repair.py $D --backend local > llm_${r}_fix9a_sub.log 2>&1
  PYTHONPATH=$C:. $PY $C/llm_repair.py $D --backend local --skip-single > llm_${r}_fix9a_multi.log 2>&1
done
echo DONE > llm_queue_fix9a.done
