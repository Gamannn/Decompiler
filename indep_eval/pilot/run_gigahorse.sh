#!/bin/bash
# Same docker invocation as thikm_workspace/giga_batch6/_scripts/run_one.sh, paths moved to the pilot dir.
P=/home/btechproject/Decompiler/indep_eval/pilot
for gid in "$@"; do
  raw=$P/gigahorse_raw/$gid; rm -rf $raw; mkdir -p $raw; t0=$(date +%s)
  timeout -k 30s 15m docker run --rm --user 1001:1001 -e HOME=/tmp -v $P:/work -w /work/gigahorse_raw/$gid \
    dockerofsyang/skanf:latest \
    bash -c "git config --global --add safe.directory '*'; cp /work/dataset/$gid/bytecode.txt ./contract.hex; analyze_hex.sh --file contract.hex" \
    > $raw/_docker_stdout.log 2>&1
  rc=$?; echo "$(date -Is) $gid rc=$rc secs=$(( $(date +%s)-t0 )) tac_bytes=$(stat -c %s $raw/contract.tac 2>/dev/null || echo 0)" >> $P/gigahorse_run.log
done
