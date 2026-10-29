#!/bin/bash
# Runs after the queued model-repair jobs. Tests the ONE remaining lever that targets the actual
# bottleneck: 69% of surviving failures are functions referencing a name no other call declared,
# and the oracle says 33 points of headroom sit above us. Packing several functions into ONE
# generation means they cannot contradict each other about names. No retraining needed.
# Caveat: adapters/v6 was trained on single-function prompts, so this is somewhat
# off-distribution and may degrade. That is what the run is for.
cd ~/Decompiler
while pgrep -u "$USER" -f "[l]lm_repair.py|[q]7.sh" >/dev/null; do sleep 120; done
echo "### $(date +%H:%M) repair queue drained; starting chunked inference"
PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True \
./.venv-gpu/bin/python server/infer.py --adapter adapters/v6 \
  --dataset giga300 --contracts giga300/test_285.json \
  --chunk-budget 6000 --out outputs/giga300_v6_chunked
echo "### $(date +%H:%M) chunked inference done"
