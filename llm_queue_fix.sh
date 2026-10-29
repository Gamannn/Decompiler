#!/bin/bash
# Model repair over baseline and fixed rule-repair outputs: same code, same model, run in sequence.
cd ~/Decompiler
for x in v6_fix_rep4 v6_base_rep v8_fix_rep4 v8_base_rep; do
  ./.venv-gpu/bin/python llm_repair.py outputs/giga300_${x}_llm --backend local > llm_${x}.log 2>&1
done
echo QUEUE_DONE > llm_queue_fix.done
