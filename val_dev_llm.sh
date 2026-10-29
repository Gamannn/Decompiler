#!/bin/bash
cd ~/Decompiler
B=/tmp/claude-1001/-home-btechproject-Decompiler/daf0876e-bd01-4e3d-b5c9-31e69fec9567/scratchpad/base_code; F=/tmp/claude-1001/-home-btechproject-Decompiler/daf0876e-bd01-4e3d-b5c9-31e69fec9567/scratchpad/fix8_code; PY=./.venv-gpu/bin/python
for r in v6 v8; do
  PYTHONPATH=$B:. $PY $B/llm_repair.py outputs/val_dev_${r}_base_llm --backend local > val_dev_${r}_base_llm.log 2>&1
  PYTHONPATH=$F:. $PY $F/llm_repair.py outputs/val_dev_${r}_fix8_llm --backend local > val_dev_${r}_fix8_llm.log 2>&1
  PYTHONPATH=$F:. $PY $F/llm_repair.py outputs/val_dev_${r}_fix8_llm --backend local --skip-single > val_dev_${r}_fix8_multi.log 2>&1
done
echo DONE > val_dev_llm.done
