#!/usr/bin/env bash
# One-time setup on the GPU server. Run from the project directory.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "== GPU =="
nvidia-smi --query-gpu=index,name,memory.total,compute_cap --format=csv || { echo "no nvidia-smi: is this a GPU box?"; exit 1; }

PY=${PY:-python3}
$PY -m venv .venv-gpu
. .venv-gpu/bin/activate
pip install -q --upgrade pip wheel

# torch first, so the rest resolve against it
pip install -q torch --index-url https://download.pytorch.org/whl/cu124
# Pinned to the majors rounds 1-4 were trained with. transformers 5.x changes
# apply_chat_template to return a BatchEncoding, which silently breaks length filtering.
pip install -q "transformers>=4.57,<5" "trl>=0.21,<1" "peft>=0.17,<1" "datasets>=3.0" \
               "accelerate>=1.0" "bitsandbytes>=0.45" sentencepiece protobuf

python - <<'PY'
import torch
p = torch.cuda.get_device_properties(0)
print(f"torch {torch.__version__} | {p.name} | {p.total_memory/1e9:.0f} GB | sm_{p.major}{p.minor} | bf16={torch.cuda.is_bf16_supported()}")
PY
echo
echo "setup done. activate with:  . .venv-gpu/bin/activate"
