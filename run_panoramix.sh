#!/bin/bash
# Baseline 3: Panoramix (Palkeoramix), the decompiler behind Etherscan's "Decompile Bytecode".
#
# Its output is NOT Solidity -- it is a Python-shaped pseudocode (`def transfer(address to):`),
# so a compile rate of zero is expected and is itself the point: the most widely deployed EVM
# decompiler does not even attempt source a compiler would accept. It DOES recover real function
# names from a signature registry, so the naming metrics are measured, not assumed.
IDS=${1:-/tmp/ids285.txt}
DS=giga300/dataset
OUT=baselines/panoramix
PAN=./.venv/bin/panoramix
LOG=$OUT/_log.csv
mkdir -p "$OUT"
echo "id,status,seconds,bytes,n_functions" > "$LOG"

run_one() {
  name="$1"; ds="$2"; out="$3"; pan="$4"
  s=$(date +%s); mkdir -p "$out/$name"
  # Panoramix colours its output for a terminal; strip the escapes before anything parses it.
  if timeout 300 "$pan" - < "$ds/$name/bytecode.txt" 2>/dev/null \
       | sed $'s/\033\\[[0-9;]*m//g' > "$out/$name/source.sol" \
     && [ -s "$out/$name/source.sol" ]; then
    nf=$(grep -c "^def " "$out/$name/source.sol" || true)
    echo "$name,ok,$(( $(date +%s) - s )),$(wc -c < "$out/$name/source.sol" | tr -d ' '),$nf"
  else
    echo "$name,FAILED,$(( $(date +%s) - s )),0,0"
  fi
}
export -f run_one
xargs -P 5 -I{} bash -c 'run_one "$@"' _ {} "$DS" "$OUT" "$PAN" < "$IDS" >> "$LOG"
echo "decompiled: $(grep -c ',ok,' "$LOG") / $(grep -c . "$IDS")"
