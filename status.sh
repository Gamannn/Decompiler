#!/bin/bash
# Progress of the Kaggle jobs. Run:  ./status.sh
cd "$(dirname "$0")"
K=./.venv/bin/kaggle
ACTIVE=infer-qwen-coder7b-v4
echo "$(date '+%H:%M')  Kaggle jobs"
for k in $ACTIVE train-qwen-coder7b-v4 infer-qwen-coder7b-v3; do
  s=$($K kernels status manaswini125/$k 2>&1 | grep -o 'KernelWorkerStatus\.[A-Z_]*' | sed 's/KernelWorkerStatus.//')
  printf "  %-24s %s\n" "$k" "${s:-unreachable}"
done
echo
echo "Live log of the active job (click the Logs tab):"
echo "  https://www.kaggle.com/code/manaswini125/$ACTIVE"
