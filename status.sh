#!/bin/bash
# Progress of the run on the university GPU server.
#   ./status.sh        one look
#   ./status.sh -f     follow the live log until you press ctrl-C
#   RUN=v6 ./status.sh other run than the default
set -uo pipefail
HOST=${HOST:-btechproject@10.216.10.9}
RUN=${RUN:-v5}
SSH="ssh -o BatchMode=yes -o ConnectTimeout=8 $HOST"

if [ "${1:-}" = "-f" ]; then
  exec $SSH "tail -f ~/Decompiler/runs/$RUN.log"
fi

echo "$(date '+%H:%M')  $HOST  run $RUN"

$SSH "
  echo '-- gpu --'
  nvidia-smi --query-gpu=name,memory.used,memory.total,utilization.gpu --format=csv,noheader
  echo '-- disk --'
  df -h / | tail -1 | awk '{print \$4\" free of \"\$2\" (\"\$5\" used)\"}'
  echo '-- training process --'
  pgrep -af 'serv[e]r/train' || echo 'not running'   # bracket keeps pgrep off its own wrapper
  echo '-- last log lines --'
  tail -n 6 ~/Decompiler/runs/$RUN.log 2>/dev/null || echo 'no log at runs/$RUN.log yet'
  echo '-- eval losses so far --'
  grep -oE \"'eval_loss': [0-9.]+\" ~/Decompiler/runs/$RUN.log 2>/dev/null | tail -5 || true
  echo '-- checkpoints --'
  ls -d ~/Decompiler/runs/$RUN/checkpoint-* 2>/dev/null | tail -3 || echo none
" 2>&1

echo
echo "follow it live:  ./status.sh -f"
