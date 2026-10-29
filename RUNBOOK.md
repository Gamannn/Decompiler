# Runbook · fine-tuning on the university GPU server

Training moved off Kaggle in September 2026. The Kaggle notebooks (`train_qwen_coder7b*.ipynb`,
`infer_kaggle_*.ipynb`, `make_notebook*.py`) are kept only as the record of rounds 1-4; nothing
in the current workflow uses them. Everything now runs from `server/`.

## The machine

    host        btechproject@10.216.10.9   (hostname: subhra)
    GPU         1x NVIDIA RTX A5000, 24 GB, sm_86 -> bf16 supported
    python      3.10.12, no SLURM, internet reachable
    disk        one 938 GB volume, shared with other students, usually near full

Two facts about the A5000 shape every decision below:

- **24 GB means 4-bit.** `train.py` picks that automatically, and the base model is
  `unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit` — the repo `adapters/v3` was actually
  trained against, and a 5.5 GB download rather than 15.2 GB.
- **Rank stays at 32.** Raising it means folding v3 into the base weights first
  (`--merge-init`), which needs full-precision weights in about 40 GB. Not on this card.

## Before every run: check the disk

The volume is shared and has hit 0 bytes free before. That kills a run with no useful error.

    ssh btechproject@10.216.10.9 'df -h / | tail -1'

Want 20 GB or more free. To reclaim, in order of safety:

    rm -rf ~/.cache/pip        # pure download cache, always safe, was 16 GB
    rm -rf ~/.cache/torch      # also a cache, 3.6 GB
    rm -f  ~/miniconda.sh      # a leftover installer

Do not delete other people's folders under `/home/btechproject` — the account is shared.

## 1. Sync the project up

The project already lives at `~/Decompiler` on the server. To push local changes:

    rsync -av --progress \
      --exclude '.venv*' --exclude 'outputs' --exclude '.git' --exclude '__pycache__' \
      ~/Desktop/Decompiler/ btechproject@10.216.10.9:~/Decompiler/

`giga700-dataset/`, `data_fn_v2/` and `adapters/v3/` are all already there.

## 2. Set up once

    ssh btechproject@10.216.10.9
    cd ~/Decompiler && bash server/setup.sh

That builds `.venv-gpu` and prints the card it found. (An old `.venv` copied from the Mac may
be sitting there; it is a macOS virtualenv and does not run on Linux. Delete it.)

## 3. Train

Runs in the background, survives logout, resumes from its own checkpoints if killed.

    cd ~/Decompiler
    PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True \
    nohup ./.venv-gpu/bin/python server/train.py \
        --data data_fn_v3 --init-adapter adapters/v3 \
        --max-seq 8192 --epochs 2 \
        --out runs/v5 > runs/v5.log 2>&1 < /dev/null &

    tail -f runs/v5.log

`data_fn_v3`, not v2: **v2 was built with `--max-tokens 6144`**, so its longest record is 6,142
tokens and raising the training sequence length to 8192 would gain exactly 2 records. The long
functions were dropped when the dataset was BUILT for Kaggle, not at training time. v3 is the
same corpus rebuilt at 8192 (`prepare_functions.py --out data_fn_v3 --max-tokens 8192
--tokenizer-json adapters/v3/tokenizer.json`): 7,178 train records instead of 6,543, and the
val split is provably the same 68 contracts because the shuffle is seeded and runs before
token filtering.

`PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` is not optional here. At seq 8192 the run
sits within about 0.6 GB of the card's limit, and without it a couple of GB is stranded in
fragmented reserved blocks.

What to read in the first two minutes of the log, before walking away:

- the GPU line, confirming 24 GB and `bf16=True`
- `4bit=True (prequantized)  batch=1x16  seq=8192  r=32/a=64`
- `NOTE: continuing an existing adapter keeps its rank 32` — expected, not a problem
- `kept after length filter` — should be 7178/7178 on v3, since the data was already built
  to this cap. If you see a number well below 7178, you pointed it at the wrong dataset.
- `masking check: prompt N tokens, trained M tokens` — loss is on the Solidity only

If it OOMs, work down this ladder rather than jumping to the bottom:

1. `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` (above) — reclaims fragmented reserved memory
2. `pip install liger-kernel` then add `--liger`. Qwen's vocab is 152k, so the
   `[seq x 152k]` logits tensor dominates memory at 8192; Liger's fused linear+cross-entropy
   never materialises it. This is the real fix, not a workaround.
3. `--max-seq 7168` — still keeps most of what v3 recovered
4. `--max-seq 6144` — last resort, and it throws away the entire point of round 5

Note `--batch 1 --grad-accum 32` does NOT help: batch is already 1, and grad-accum changes
the optimizer step, not peak activation memory.

Re-running the exact same command after a crash picks up the last checkpoint.

## 4. Decompile the held-out contracts

    nohup python server/infer.py --adapter runs/v5/adapter \
        --out outputs/model_v5 > outputs/model_v5.log 2>&1 &

It skips contracts already written, so it is safe to re-run after an interruption.
Add `--chunk-budget 6000` only for a model trained on `data_chunk`.

## 5. Score it back on the Mac

solc lives in the Mac venv, so scoring happens locally.

    rsync -av btechproject@10.216.10.9:~/Decompiler/outputs/model_v5/ ~/Desktop/Decompiler/outputs/model_v5/
    cd ~/Desktop/Decompiler
    cp -r outputs/model_v5 outputs/model_v5_repaired
    ./.venv/bin/python repair.py   outputs/model_v5_repaired
    ./.venv/bin/python evaluate.py --run outputs/model_v5_repaired --novelty data_fn_v2/novelty.json

**The number to beat is 36.8%** — round 3 plus repair. Compile rate is the stopping signal,
not validation loss: two rounds now have moved loss and compile rate in opposite directions.

## 5b. The repair pipeline

`repair.py` is rule-based and needs no GPU. Its actions, each accepted only if recompiling does
not get worse: rename to a close declared name, synthesize a missing declaration, drop a
duplicate, merge split contract fragments, plus mechanical syntax fixes for invalid Solidity the
model emits in recognisable ways (`function emit event X(...)`, `indexed` on a function
parameter, C-style `(void)x;`, `calldata`/`address payable` under a 0.4 pragma, `Gwei`).

**A parse error hides every error after it.** solc stops dead, so a contract reporting "1 error"
may reveal 88 once that error is fixed. Never read a raw error count as "distance from
compiling" without first checking whether any error is a parse error. Syntax fixes are therefore
accepted on being applied rather than on reducing the error count, which would be backwards.

`llm_repair.py` handles what rules cannot: type errors, wrong argument counts, invalid
conversions. It sends a +/-30 line window around the first error plus the solc messages to a code
model and keeps the reply only if the error count strictly falls.

    # on the GPU box (needs py-solc-x installed in .venv-gpu)
    python llm_repair.py outputs/model_v5_repaired --backend local
    python llm_repair.py outputs/model_v5_repaired --backend local --adapter adapters/v5
    # or any OpenAI-compatible endpoint
    python llm_repair.py outputs/model_v5_repaired --backend openai --url http://host:8000/v1

**Report its results as a separate row.** "Fine-tuned 7B" and "fine-tuned 7B + a code model
fixing its errors" are different systems and must not be merged into one number.

## 6. Monitor from the Mac

    ./status.sh            # one look
    ./status.sh -f         # follow the live log

## If something goes wrong

- **Run dies instantly, no traceback.** Check `df -h /` first; a full disk looks like this.
- **CUDA out of memory.** `--max-seq 6144`, then `--batch 1 --grad-accum 32`.
- **`--load-4bit no` refused.** Correct: the default base ships quantized. A full-precision
  run needs `--model Qwen/Qwen2.5-Coder-7B-Instruct`, which this card cannot train anyway.
- **Masking assertion fails.** Send the printed line; the chat template changed.
- **Someone else is on the GPU.** `nvidia-smi --query-compute-apps=pid,used_memory --format=csv`
