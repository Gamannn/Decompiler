#!/bin/bash
# Model repair on the fix5 rule-repair outputs, after llm_queue_fix.sh (same model, same code).
cd ~/Decompiler
while [ ! -f llm_queue_fix.done ]; do sleep 60; done
for x in v6_fix_rep5 v8_fix_rep5; do
  ./.venv-gpu/bin/python llm_repair.py outputs/giga300_${x}_llm --backend local > llm_${x}.log 2>&1
done
echo QUEUE_DONE > llm_queue_fix5.done
