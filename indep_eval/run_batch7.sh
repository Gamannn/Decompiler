#!/bin/bash
# EXP-21 - batch7 independent evaluation. Runs ON THE SERVER (docker for Gigahorse, GPU for inference
# and model repair). Usage:
#
#   indep_eval/run_batch7.sh <ids.json> <tag> [stage...]
#     stages: giga infer base fix9a score     (default: all, in order)
#
# Every stage resumes: it skips contracts/outputs already complete, because the VPN drops constantly
# and a stage will be interrupted. Always launch under nohup:
#   nohup indep_eval/run_batch7.sh indep_eval/batch7/ids_all300.json b7all > ~/b7.log 2>&1 &
#
# Arms: base = pre-fix4 frozen code (indep_eval/code_base), fix9a = the current best
# (indep_eval/code_fix9a, 188/285 in-split). BOTH arms consume the SAME raw generations, so the
# comparison isolates the assembler + repair chain. Nothing here writes to an existing output dir.
set -e
cd ~/Decompiler
IDS=$1; TAG=$2; shift 2; STAGES=${*:-giga infer base fix9a score}
DS=indep_eval/batch7
PY=./.venv-gpu/bin/python
B=indep_eval/code_base
F=indep_eval/code_fix9a
O=outputs/indep_${TAG}
L=indep_eval/logs_${TAG}
mkdir -p "$L"

# Freeze check: code_base/code_fix8 + both adapters must be byte-identical to the 14 Oct freeze.
# code_fix9a is not in the manifest (it is the change under test); its hash is recorded separately.
sha256sum -c indep_eval/code_manifest.sha256 --quiet --strict > "$L/manifest_check.log" 2>&1 \
  || { echo "FROZEN CODE OR ADAPTERS CHANGED - refusing to run"; cat "$L/manifest_check.log"; exit 1; }
sha256sum $F/*.py > "$L/code_fix9a.sha256"

for s in $STAGES; do
echo "=== $(date -Is) stage $s ==="
case $s in

giga)   # Gigahorse: CPU, docker. ~4 s/contract on batch6, so well under an hour for 300.
  # Runner and merge are the batch6 ones with paths moved (indep_eval/batch7/run_gigahorse.sh, and
  # indep_eval/pilot/merge_pilot.py which imports the ORIGINAL batch6 merge.py read-only), so the TAC
  # format is byte-identical to the corpus the model was trained on.
  IDLIST=$($PY -c "import json; print(' '.join(json.load(open('$IDS'))))")
  bash $DS/run_gigahorse.sh $IDLIST 2>&1 | tee -a "$L/giga.log" | tail -3
  $PY indep_eval/pilot/merge_pilot.py $DS/gigahorse_raw $DS/dataset $IDLIST > "$L/giga_merge.log" 2>&1
  echo "merged OK: $(grep -c ' OK ' "$L/giga_merge.log")"
  grep ' FAILED' "$L/giga_merge.log" | head -20
  # Later stages must only see contracts that actually have TAC.
  $PY - "$IDS" "$DS" <<'PYEOF2'
import json, sys
from pathlib import Path
ids, ds = json.load(open(sys.argv[1])), Path(sys.argv[2])
f = lambda i: ds / 'dataset' / i / 'gigahorse.tac'
have = [i for i in ids if f(i).exists() and f(i).stat().st_size]
out = Path(sys.argv[1]).with_suffix('.withtac.json')
json.dump(sorted(have), open(out, 'w'), indent=0)
print(f'{len(have)}/{len(ids)} have TAC -> {out}')
missing = [i for i in ids if i not in set(have)]
if missing: print('NO TAC (dropped from every later stage):', ' '.join(missing))
PYEOF2
  ;;

infer)  # GPU, greedy (do_sample=False). ~5.4 h (v6) + ~4.4 h (v8) per 300 on the shared card.
  I=${IDS%.json}.withtac.json; [ -f "$I" ] || I=$IDS
  $PY server/infer.py --adapter adapters/v6     --dataset $DS --contracts "$I" \
     --out ${O}_v6_raw                        > "$L/infer_v6.log" 2>&1
  $PY server/infer.py --adapter runs/v8/adapter --dataset $DS --contracts "$I" \
     --out ${O}_v8_raw --chunk-budget 7600    > "$L/infer_v8.log" 2>&1
  ;;

base)   # pre-fix4 assembler + rules + single-window model repair
  for r in v6 v8; do
    rm -rf ${O}_${r}_base ${O}_${r}_base_llm
    cp -r ${O}_${r}_raw ${O}_${r}_base; rm -f ${O}_${r}_base/*.json
    PYTHONPATH=$B:. $PY $B/repair.py ${O}_${r}_base          > "$L/${r}_base_rules.log" 2>&1
    cp -r ${O}_${r}_base ${O}_${r}_base_llm
    PYTHONPATH=$B:. $PY $B/llm_repair.py ${O}_${r}_base_llm --backend local \
                                                             > "$L/${r}_base_llm.log" 2>&1
  done ;;

fix9a)  # current best: fix9a assembler + rules + single-window AND multi-location model repair
  for r in v6 v8; do
    rm -rf ${O}_${r}_fix9a ${O}_${r}_fix9a_llm
    PYTHONPATH=$F:. $PY indep_eval/reassemble.py ${O}_${r}_raw ${O}_${r}_fix9a \
                                                             > "$L/${r}_fix9a_reassemble.log" 2>&1
    PYTHONPATH=$F:. $PY $F/repair.py ${O}_${r}_fix9a          > "$L/${r}_fix9a_rules.log" 2>&1
    cp -r ${O}_${r}_fix9a ${O}_${r}_fix9a_llm
    PYTHONPATH=$F:. $PY $F/llm_repair.py ${O}_${r}_fix9a_llm --backend local \
                                                             > "$L/${r}_fix9a_llm.log" 2>&1
    PYTHONPATH=$F:. $PY $F/llm_repair.py ${O}_${r}_fix9a_llm --backend local --skip-single \
                                                             > "$L/${r}_fix9a_multi.log" 2>&1
  done ;;

score)
  I=${IDS%.json}.withtac.json; [ -f "$I" ] || I=$IDS
  $PY indep_eval/score_b7.py --dataset $DS --ids "$I" --prefix $O --arms base,fix9a \
      --overlap $DS/strata.json --out indep_eval/results_${TAG} > "$L/score.log" 2>&1
  tail -40 "$L/score.log" ;;
esac
done
echo "$(date -Is) done: $STAGES" >> "$L/stages.log"
