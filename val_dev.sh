#!/bin/bash
# Validation on dev68 (9 Oct): pre-fix4 baseline vs fix8, same raw generations, same scorer.
cd ~/Decompiler
B=/tmp/claude-1001/-home-btechproject-Decompiler/daf0876e-bd01-4e3d-b5c9-31e69fec9567/scratchpad/base_code; F=/tmp/claude-1001/-home-btechproject-Decompiler/daf0876e-bd01-4e3d-b5c9-31e69fec9567/scratchpad/fix8_code; PY=./.venv-gpu/bin/python
for r in v6 v8; do
  rm -rf outputs/val_dev_${r}_base outputs/val_dev_${r}_base_llm outputs/val_dev_${r}_fix8 outputs/val_dev_${r}_fix8_llm
  # baseline: old assembly (raw as generated) -> old rules -> single-window model repair
  cp -r outputs/dev_${r} outputs/val_dev_${r}_base; rm -f outputs/val_dev_${r}_base/*.json
  PYTHONPATH=$B:. $PY $B/repair.py outputs/val_dev_${r}_base > val_dev_${r}_base_rules.log 2>&1
  cp -r outputs/val_dev_${r}_base outputs/val_dev_${r}_base_llm
  PYTHONPATH=$B:. $PY $B/llm_repair.py outputs/val_dev_${r}_base_llm --backend local > val_dev_${r}_base_llm.log 2>&1
  # fix8: re-assemble -> fix8 rules -> single-window -> multi-location
  PYTHONPATH=$F:. $PY /tmp/claude-1001/-home-btechproject-Decompiler/daf0876e-bd01-4e3d-b5c9-31e69fec9567/scratchpad/reassemble.py outputs/dev_${r} outputs/val_dev_${r}_fix8 > /dev/null
  PYTHONPATH=$F:. $PY $F/repair.py outputs/val_dev_${r}_fix8 > val_dev_${r}_fix8_rules.log 2>&1
  cp -r outputs/val_dev_${r}_fix8 outputs/val_dev_${r}_fix8_llm
  PYTHONPATH=$F:. $PY $F/llm_repair.py outputs/val_dev_${r}_fix8_llm --backend local > val_dev_${r}_fix8_llm.log 2>&1
  PYTHONPATH=$F:. $PY $F/llm_repair.py outputs/val_dev_${r}_fix8_llm --backend local --skip-single > val_dev_${r}_fix8_multi.log 2>&1
done
echo DONE > val_dev.done
