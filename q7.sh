#!/bin/bash
cd ~/Decompiler
while pgrep -u "$USER" -f "[l]lm_repair.py outputs/giga300_v6_rep6" >/dev/null; do sleep 60; done
./.venv-gpu/bin/python llm_repair.py outputs/giga300_v6_rep7 --backend local
