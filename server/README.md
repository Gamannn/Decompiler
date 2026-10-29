# server/ — training and inference on a real GPU

These three scripts replace the Kaggle notebooks. No cells, no 12-hour session limit, resumable,
and they run under `nohup` so a dropped SSH connection does not kill the job.

`../RUNBOOK.md` has the end-to-end sequence. This file is the reference for the scripts themselves.

## The machine these were tuned for

    host      btechproject@10.216.10.9   (hostname: subhra)
    GPU       1x NVIDIA RTX A5000, 24 GB, sm_86, bf16 supported
    python    3.10.12
    SLURM     none — run python directly, there is no queue
    disk      one shared 938 GB volume, chronically near full

Verify any of that yourself:

    nvidia-smi --query-gpu=name,memory.total,compute_cap --format=csv
    nvidia-smi --query-compute-apps=pid,used_memory --format=csv    # anyone else on the card?
    df -h /

## setup.sh

One-time. Builds `.venv-gpu` next to the project, installs torch for CUDA 12.4 first so
everything else resolves against it, then prints the card it found.

    cd ~/Decompiler && bash server/setup.sh

An old `.venv` rsynced up from the Mac will not run here — it is a macOS virtualenv.
`.venv-gpu` is the Linux one; keep them separate.

## train.py

    python server/train.py --data data_fn_v2 --init-adapter adapters/v3 \
        --max-seq 8192 --epochs 2 --out runs/v5

Defaults adapt to the card: bf16 where supported, 4-bit under 40 GB, batch size from free VRAM.
On the A5000 that resolves to 4-bit, batch 1 with grad-accum 16.

**The base model is pre-quantized.** The default `--model` is
`unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit`, which is both the repo `adapters/v3` was trained
against and a 5.5 GB download instead of 15.2 GB. The script detects that the checkpoint carries
its own quantization config and does not build a second one. `--load-4bit no` is refused against
such a base; a full-precision run needs `--model Qwen/Qwen2.5-Coder-7B-Instruct`.

**Rank is fixed once an adapter exists.** `--init-adapter` keeps that adapter's rank (32 for v3)
and ignores `--lora-r`; the script says so on startup. The only way to change rank while keeping
what v3 learned is `--merge-init`, which folds the adapter into the base weights and starts a
fresh LoRA on top — that needs full-precision weights in roughly 40 GB of VRAM, so not on a
24 GB card. The script exits with that explanation rather than OOMing an hour in.

Useful flags: `--lr`, `--epochs`, `--batch`, `--grad-accum`, `--eval-n`, `--save-every`,
`--no-resume`. Re-running the same `--out` after a crash resumes from the last checkpoint.

Three lines worth reading before you walk away:

- `4bit=True (prequantized)  batch=1x16  seq=8192  r=32/a=64`
- `kept after length filter` — samples are dropped, never truncated, because a clipped target
  teaches the model to stop early. At 8192 fewer are dropped than the 6144 Kaggle forced.
- `masking check: prompt N tokens, trained M tokens` — asserts loss is on the Solidity only

## infer.py

    python server/infer.py --adapter runs/v5/adapter --out outputs/model_v5

Greedy, so runs are reproducible. Writes `outputs/<run>/<contract>/{source.sol,result.json}`
and skips contracts already done, so an interrupted run resumes by re-running it.
`--base` must match the base the adapter was trained on; the default already does.
`--chunk-budget 6000` only for a model trained on `data_chunk`.

Scoring does not happen here — solc lives in the Mac venv. See step 5 of the runbook.

## Adapters

`adapters/v3` is the best model so far: rank 32, alpha 64, 36.8% compile rate after repair.
`v1`, `v2` and `v4` were archived on Kaggle as separate datasets when that was the training
platform; only v3 was carried over, since it is the one worth continuing from.
