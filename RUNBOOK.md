# Runbook · phase 3 fine-tuning on a free GPU

## Files
- `data_fn.zip`               training/validation pairs (6 MB)
- `train_qwen_coder7b.ipynb`  the training notebook (works on Kaggle and Colab)
- `infer_val.ipynb` + `val_raw.zip`   run the trained model on held-out contracts (Colab)

## Kaggle (recommended: 30 GPU h/week, runs in the background)
One-time: kaggle.com → account settings → verify phone number (required for GPU + internet).

1. kaggle.com → Datasets → New Dataset → upload `data_fn.zip` → title "giga700-data-fn" → Create.
2. Code → New Notebook → File → Import Notebook → `train_qwen_coder7b.ipynb`.
3. Right panel → Input → Add Input → your dataset "giga700-data-fn".
4. Right panel → Session options: Accelerator = GPU T4 x2, Internet = ON, Persistence = Files only.
5. Top right → Save Version → "Save & Run All (Commit)" → Save. Close the tab if you like.
6. Progress: the notebook's page → "Logs" tab shows every printed line, including the loss rows.
   Expect ~5 hours. Kaggle kills sessions after 12 hours, so one epoch fits comfortably.
7. When finished, the "Output" tab holds `decompiler/runs/qwen-coder7b-r32-seq6k/adapter/` and
   `log_history.json`. Download the adapter folder (a few hundred MB).

Interactive Kaggle sessions also work (Run All in the editor) but die if the browser disconnects,
same as Colab. Use Save & Run All for the real run.

## Google Colab (fallback: ~1.5 h of free GPU per day, resumes from Drive checkpoints)
1. Upload `data_fn.zip` to Drive folder `decompiler`.
2. Upload the notebook, Runtime → T4 GPU, Run all, approve the Drive mount.
3. Checkpoints land in `decompiler/runs/<RUN_NAME>/checkpoint-N` every 50 steps.
   When the daily limit hits, come back the next day and Run all: cell 8 resumes from the last checkpoint.

## If something goes wrong
- Out of memory in cell 8: MODEL_NAME = "unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit" in cell 2, or MAX_SEQ = 4096.
- Cell 7 assertion fails: send the printed output; the chat-template markers changed.
- Install errors in cell 1: restart the session and run cell 1 again once.

## What to send back after the run
- `log_history.json` (or the loss lines from the Logs tab) and the printed output of cell 10.
