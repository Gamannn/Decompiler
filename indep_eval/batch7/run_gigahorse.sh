#!/bin/bash
# Gigahorse for batch7. The SAME docker invocation as thikm_workspace/giga_batch6/_scripts/run_one.sh and
# indep_eval/pilot/run_gigahorse.sh: same image, same --user / -e HOME, same 15m timeout, same
# analyze_hex.sh. Deliberately unchanged -- a different invocation would change the TAC the model reads
# and silently break comparability with the 285 and with the pilot.
#
#   indep_eval/batch7/run_gigahorse.sh <id>...     # ids are dir names under indep_eval/batch7/dataset/
#
# Resumes: an id whose gigahorse.tac already exists and is non-empty is skipped, so an interrupted run
# (the VPN drops constantly) can just be relaunched with the same arguments.
P=/home/btechproject/Decompiler/indep_eval/batch7
n=0; ran=0; skip=0
for gid in "$@"; do
  n=$((n+1))
  if [ -s "$P/dataset/$gid/gigahorse.tac" ]; then skip=$((skip+1)); continue; fi
  raw=$P/gigahorse_raw/$gid; rm -rf "$raw"; mkdir -p "$raw"; t0=$(date +%s)
  timeout -k 30s 15m docker run --rm --user 1001:1001 -e HOME=/tmp -v $P:/work -w /work/gigahorse_raw/$gid \
    dockerofsyang/skanf:latest \
    bash -c "git config --global --add safe.directory '*'; cp /work/dataset/$gid/bytecode.txt ./contract.hex; analyze_hex.sh --file contract.hex" \
    > "$raw/_docker_stdout.log" 2>&1
  rc=$?; ran=$((ran+1))
  echo "$(date -Is) $gid rc=$rc secs=$(( $(date +%s)-t0 )) tac_bytes=$(stat -c %s "$raw/contract.tac" 2>/dev/null || echo 0)" >> "$P/gigahorse_run.log"
  if [ $((ran % 25)) -eq 0 ]; then echo "  gigahorse: $ran run, $skip skipped, $n seen"; fi
done
echo "gigahorse stage 1: $ran run, $skip already done, $n total"
