#!/bin/bash
# fix9a (EXP-19): dev68 v6 b01_contract_198, the only changed dev/pilot file still failing at the rule stage.
cd ~/Decompiler
while [ ! -f llm_queue_fix9a.done ]; do sleep 30; done
PY=./.venv-gpu/bin/python; C=indep_eval/code_fix9a; D=outputs/val_dev_v6_fix9a_sub
rm -rf $D; mkdir -p $D; cp -r outputs/val_dev_v6_fix9a/b01_contract_198 $D/
PYTHONPATH=$C:. $PY $C/llm_repair.py $D --backend local > indep_eval/logs_fix9a/dev_v6_llm.log 2>&1
PYTHONPATH=$C:. $PY $C/llm_repair.py $D --backend local --skip-single > indep_eval/logs_fix9a/dev_v6_multi.log 2>&1
echo DONE > llm_queue_fix9a_dev.done
