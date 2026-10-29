#!/bin/bash
# Baseline 1: heimdall-rs, the raw decompiler, over the SAME 285 contracts we test on.
#
# Run it BOTH ways. --skip-resolving is the premise SmartHalo works from -- decompiler output
# whose names carry no information -- and it is what our own pipeline faces, since we never
# query a signature database. But heimdall CAN look selectors up in an online registry, and
# leaving that off would flatter us on every name-dependent metric. So the resolved run is the
# honest baseline for naming, and the skipped run is the honest baseline for what a decompiler
# recovers from bytecode alone.
#   ./run_heimdall.sh                       -> baselines/heimdall          (offline)
#   ./run_heimdall.sh ids.txt resolved      -> baselines/heimdall_resolved (registry lookup)
IDS=${1:-/tmp/ids285.txt}
MODE=${2:-skip}
DS=giga300/dataset
OUT=baselines/heimdall
RESOLVE=--skip-resolving
if [ "$MODE" = resolved ]; then OUT=baselines/heimdall_resolved; RESOLVE=; fi
HD=~/.bifrost/bin/heimdall
LOG=$OUT/_log.csv
mkdir -p "$OUT"
echo "id,status,seconds,sol_bytes,n_functions" > "$LOG"

run_one() {
  name="$1"; ds="$2"; out="$3"; hd="$4"; res="$5"
  tmp=$(mktemp -d); s=$(date +%s)
  if timeout 300 "$hd" decompile "$ds/$name/bytecode.txt" --include-sol -d $res \
       -o "$tmp/o" >/dev/null 2>&1 && [ -f "$tmp/o/decompiled.sol" ]; then
    mkdir -p "$out/$name"
    cp "$tmp/o/decompiled.sol" "$out/$name/source.sol"
    [ -f "$tmp/o/abi.json" ] && cp "$tmp/o/abi.json" "$out/$name/abi.json"
    nf=$(grep -c "^[[:space:]]*function " "$out/$name/source.sol" 2>/dev/null || true)
    echo "$name,ok,$(( $(date +%s) - s )),$(wc -c < "$out/$name/source.sol" | tr -d ' '),$nf"
  else
    echo "$name,FAILED,$(( $(date +%s) - s )),0,0"
  fi
  rm -rf "$tmp"
}
export -f run_one
xargs -P 6 -I{} bash -c 'run_one "$@"' _ {} "$DS" "$OUT" "$HD" "$RESOLVE" < "$IDS" >> "$LOG"
echo "decompiled: $(grep -c ',ok,' "$LOG") / $(wc -l < "$IDS")"
