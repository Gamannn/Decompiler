#!/bin/bash
# Wait for the in-flight model-repair run, then repeat it from the partial-write baseline.
# Two runs over the same contracts differing only in their starting point, so the value of
# keeping partial rule-repair progress is measured rather than assumed.
cd ~/Decompiler
while pgrep -u "$USER" -f "[l]lm_repair.py outputs/giga300_v6_rep4" >/dev/null; do sleep 120; done
echo "### $(date +%H:%M) rep4 run finished; starting rep5 (partial writes kept)"
./.venv-gpu/bin/python llm_repair.py outputs/giga300_v6_rep5 --backend local
