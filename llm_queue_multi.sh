#!/bin/bash
# Multi-location model repair over every remaining failure of fix8 (rules + single-window repair on disk).
cd ~/Decompiler
for r in v6 v8; do
  ./.venv-gpu/bin/python llm_repair.py outputs/giga300_${r}_fix_rep8_llm --backend local --skip-single > llm_${r}_fix_rep8_multi.log 2>&1
done
echo QUEUE_DONE > llm_queue_multi.done
