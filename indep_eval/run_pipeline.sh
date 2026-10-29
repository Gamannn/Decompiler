#!/bin/bash
# Independent evaluation pipeline (PENDING APPROVAL — written 14 Oct, not yet run).
# Usage: indep_eval/run_pipeline.sh <dataset_root> <ids.json> <tag> [stage...]
#   dataset_root/dataset/<id>/{bytecode.txt,gigahorse.tac}   (source.sol only for scoring, never read by inference)
#   stages: infer base fix8 score   (default: all, in order; every stage resumes/skips completed work)
# Both arms use the SAME raw generations (same adapters, greedy decoding), so the comparison isolates
# the assembler + repair chain: baseline = pre-fix4 code, fix8 = code as of 9 Oct (hashes in code_manifest.sha256).
set -e
cd ~/Decompiler
DS=$1; IDS=$2; TAG=$3; shift 3; STAGES=${*:-infer base fix8 score}
PY=./.venv-gpu/bin/python; B=indep_eval/code_base; F=indep_eval/code_fix8; O=outputs/indep_${TAG}; L=indep_eval/logs_${TAG}
mkdir -p $L; sha256sum -c indep_eval/code_manifest.sha256 --quiet --strict > $L/manifest_check.log 2>&1 || { echo "code changed since freeze"; exit 1; }
for s in $STAGES; do case $s in
infer)   # GPU: ~5.4 h (v6) + ~4.4 h (v8) per 300 contracts on the shared card
  $PY server/infer.py --adapter adapters/v6     --dataset $DS --contracts $IDS --out ${O}_v6_raw > $L/infer_v6.log 2>&1
  $PY server/infer.py --adapter runs/v8/adapter --dataset $DS --contracts $IDS --out ${O}_v8_raw --chunk-budget 7600 > $L/infer_v8.log 2>&1 ;;
base)
  for r in v6 v8; do
    rm -rf ${O}_${r}_base ${O}_${r}_base_llm; cp -r ${O}_${r}_raw ${O}_${r}_base; rm -f ${O}_${r}_base/*.json
    PYTHONPATH=$B:. $PY $B/repair.py ${O}_${r}_base > $L/${r}_base_rules.log 2>&1
    cp -r ${O}_${r}_base ${O}_${r}_base_llm
    PYTHONPATH=$B:. $PY $B/llm_repair.py ${O}_${r}_base_llm --backend local > $L/${r}_base_llm.log 2>&1
  done ;;
fix8)
  for r in v6 v8; do
    rm -rf ${O}_${r}_fix8 ${O}_${r}_fix8_llm
    PYTHONPATH=$F:. $PY indep_eval/reassemble.py ${O}_${r}_raw ${O}_${r}_fix8 > $L/${r}_fix8_reassemble.log 2>&1
    PYTHONPATH=$F:. $PY $F/repair.py ${O}_${r}_fix8 > $L/${r}_fix8_rules.log 2>&1
    cp -r ${O}_${r}_fix8 ${O}_${r}_fix8_llm
    PYTHONPATH=$F:. $PY $F/llm_repair.py ${O}_${r}_fix8_llm --backend local > $L/${r}_fix8_llm.log 2>&1
    PYTHONPATH=$F:. $PY $F/llm_repair.py ${O}_${r}_fix8_llm --backend local --skip-single > $L/${r}_fix8_multi.log 2>&1
  done ;;
score)
  $PY indep_eval/score.py --dataset $DS --ids $IDS --prefix $O --out indep_eval/results_${TAG} > $L/score.log 2>&1 ;;
esac; done
echo "$(date -Is) done: $STAGES" >> $L/stages.log
