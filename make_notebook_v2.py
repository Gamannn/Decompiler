#!/usr/bin/env python3
"""Generates train_qwen_coder7b_v2.ipynb (Colab / Kaggle, free T4)."""
import json

cells = []
def md(s): cells.append({"cell_type": "markdown", "metadata": {}, "source": s})
def code(s): cells.append({"cell_type": "code", "metadata": {}, "execution_count": None, "outputs": [], "source": s})

md("""# Giga700 decompiler · phase 3 · fine-tune Qwen2.5-Coder-7B

Function-level SFT: Gigahorse TAC → Solidity. QLoRA on a free T4.

Why not Gemma 4: its E-models keep a 262k × per-layer embedding table unquantized, and a T4 has no bfloat16, so that table lands in 32-bit at 11 GB. Qwen2.5-Coder trains in float16 without that problem.

**Before running:** Runtime → Change runtime type → **T4 GPU**.
Upload `data_fn.zip` to Google Drive at `MyDrive/decompiler/data_fn.zip` (Colab) or add it as a Kaggle dataset.

Run cells top to bottom. Each numbered section prints something you can check.""")

code("""#@title 1 · Install (≈3 min). Verbatim from Unsloth's current notebooks (output kept quiet with -q).
import os, re
os.environ["CUDA_VISIBLE_DEVICES"] = "0"   # Kaggle offers two T4s; splitting the model across both is 3x slower than one
if "COLAB_" not in "".join(os.environ.keys()):
    !pip install -q unsloth
else:
    import torch; v = re.match(r'[\\d]{1,}\\.[\\d]{1,}', str(torch.__version__)).group(0)
    xformers = 'xformers==' + {'2.10':'0.0.34','2.9':'0.0.33.post1','2.8':'0.0.32.post2'}.get(v, "0.0.34")
    !pip install -q sentencepiece protobuf "datasets==4.3.0" "huggingface_hub>=0.34.0" hf_transfer
    !pip install -q --no-deps unsloth_zoo bitsandbytes accelerate {xformers} peft trl triton unsloth
    !pip install -q --no-deps --upgrade "torchao>=0.16.0"
!pip install -q --no-deps transformers==5.5.0 "tokenizers>=0.22.0,<=0.23.0"
!pip install -q "huggingface_hub>=1.5.0,<2.0"
!pip install -q --no-deps --upgrade timm
import torch; torch._dynamo.config.recompile_limit = 64""")

code("""#@title 2 · Settings. Everything you might tune is here.
import os, json, glob, shutil, time
IS_KAGGLE = os.path.exists("/kaggle/working")                       # check Kaggle first: its images also carry COLAB_ env vars
IS_COLAB  = (not IS_KAGGLE) and ("COLAB_" in "".join(os.environ.keys()))

MODEL_NAME   = "unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit"   # pre-quantized 4-bit, ~5.5 GB. Fallback if OOM: unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
MAX_SEQ      = 6144      # 86% of function pairs fit on a T4. 8192 fits 95% but needs a bigger GPU.
LORA_R       = 32
LORA_ALPHA   = 64
LR           = 1.5e-4
EPOCHS       = 1         # one epoch ≈ 450 steps. Run a 2nd epoch later by re-running with RESUME=True and EPOCHS=2.
MICRO_BATCH  = 1
GRAD_ACCUM   = 16        # effective batch 16
EVAL_EVERY   = 100       # evaluate on EVAL_N val samples every 100 steps (a full val pass costs 30 min on a T4)
SAVE_EVERY   = 50        # checkpoint interval
EVAL_N       = 100
RUN_NAME     = "qwen-coder7b-v2-r32-seq6k"
RESUME       = True      # continue from the last checkpoint in OUT_DIR if one exists

if IS_COLAB:
    from google.colab import drive; drive.mount("/content/drive")
    BASE = "/content/drive/MyDrive/decompiler"
    ZIP  = f"{BASE}/data_fn.zip"
elif IS_KAGGLE:
    BASE = "/kaggle/working/decompiler"
    ZIP  = None                                   # Kaggle unpacks the zip on upload: find the files directly
    hits = glob.glob("/kaggle/input/**/train.jsonl", recursive=True)
    assert hits, "train.jsonl not found under /kaggle/input: attach the dataset via Add Input"
    KAGGLE_DATA = os.path.dirname(hits[0])
else:
    BASE = os.path.abspath("decompiler"); ZIP = "data_fn.zip"
DATA_DIR = f"{BASE}/data_fn"
OUT_DIR  = f"{BASE}/runs/{RUN_NAME}"
os.makedirs(OUT_DIR, exist_ok=True)
if not os.path.exists(f"{DATA_DIR}/train.jsonl"):
    if ZIP: shutil.unpack_archive(ZIP, DATA_DIR)
    else:   shutil.copytree(KAGGLE_DATA, DATA_DIR, dirs_exist_ok=True)
print("data:", os.listdir(DATA_DIR)); print("checkpoints go to:", OUT_DIR)
print("GPU:", torch.cuda.get_device_name(0), f"{torch.cuda.get_device_properties(0).total_memory/1e9:.1f} GB")""")

code("""#@title 3 · Load the base model in 4-bit
from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = MODEL_NAME,
    dtype = None,
    max_seq_length = MAX_SEQ,
    load_in_4bit = True,
)
print(f"GPU memory after load: {torch.cuda.memory_allocated()/1e9:.2f} GB  (expect ~5.5 GB)")""")

code("""#@title 4 · Attach the LoRA adapter
model = FastLanguageModel.get_peft_model(
    model,
    r = LORA_R, lora_alpha = LORA_ALPHA, lora_dropout = 0,
    target_modules = ["q_proj", "k_proj", "v_proj", "o_proj", "gate_proj", "up_proj", "down_proj"],
    bias = "none",
    use_gradient_checkpointing = "unsloth",   # offloads activations; the reason long sequences fit on a T4
    random_state = 3407,
)
model.print_trainable_parameters()""")

code("""#@title 5 · Load our pairs and render them with the Qwen chat template
from datasets import load_dataset
from unsloth.chat_templates import get_chat_template
tokenizer = get_chat_template(tokenizer, chat_template = "qwen-2.5")

def to_conversation(rec):
    # Qwen has a real system turn, so the record's messages are used exactly as stored.
    convo = rec["prompt"] + rec["completion"]
    text = tokenizer.apply_chat_template(convo, tokenize = False, add_generation_prompt = False)
    return {"text": text, "kind": rec["kind"]}

raw = load_dataset("json", data_files = {"train": f"{DATA_DIR}/train.jsonl", "val": f"{DATA_DIR}/val.jsonl"})
ds  = raw.map(to_conversation, remove_columns = raw["train"].column_names, num_proc = 2)
def short_enough(ex):   # drop, never truncate: a clipped sample teaches the model to stop mid-function
    return len(tokenizer(ex["text"], add_special_tokens = False)["input_ids"]) <= MAX_SEQ - 8
before = {k: len(v) for k, v in ds.items()}
ds = ds.filter(short_enough, num_proc = 2)
print("kept after length filter:", {k: f"{len(v)}/{before[k]}" for k, v in ds.items()})
print("---- one rendered sample (tail) ----")
print(ds["train"][0]["text"][-700:])""")

code("""#@title 6 · Trainer
from trl import SFTTrainer, SFTConfig
from unsloth import is_bfloat16_supported
trainer = SFTTrainer(
    model = model,
    tokenizer = tokenizer,
    train_dataset = ds["train"],
    eval_dataset  = ds["val"].shuffle(seed = 0).select(range(min(EVAL_N, len(ds["val"])))),
    args = SFTConfig(
        output_dir = OUT_DIR,
        dataset_text_field = "text",
        max_length = MAX_SEQ,
        per_device_train_batch_size = MICRO_BATCH,
        per_device_eval_batch_size  = MICRO_BATCH,
        gradient_accumulation_steps = GRAD_ACCUM,
        num_train_epochs = EPOCHS,
        learning_rate = LR,
        lr_scheduler_type = "cosine",
        warmup_ratio = 0.03,
        weight_decay = 0.0,
        fp16 = not is_bfloat16_supported(),
        bf16 = is_bfloat16_supported(),
        logging_steps = 10,
        eval_strategy = "steps", eval_steps = EVAL_EVERY,
        save_strategy = "steps", save_steps = SAVE_EVERY, save_total_limit = 2,
        optim = "adamw_8bit",
        seed = 3407,
        report_to = "none",
        dataset_num_proc = 2,
    ),
)""")

code("""#@title 7 · Loss only on the Solidity, then PROVE it on one sample
from unsloth.chat_templates import train_on_responses_only
trainer = train_on_responses_only(
    trainer,
    instruction_part = "<|im_start|>user\\n",
    response_part    = "<|im_start|>assistant\\n",
)
batch  = trainer.train_dataset[0]
labels = [t for t in batch["labels"] if t != -100]
print("prompt tokens:", len(batch["input_ids"]) - len(labels), " | trained tokens:", len(labels))
print("---- what the model is graded on ----")
print(tokenizer.decode(labels)[:600])
assert len(labels) > 0 and "solidity" in tokenizer.decode(labels)[:40], "masking is wrong: the label span should start with the ```solidity block"
assert len(labels) < 0.6 * len(batch["input_ids"]), "masking is wrong: the whole prompt is being trained on\"""")

code("""#@title 8 · Train (resumes automatically if a checkpoint exists)
gpu = torch.cuda.get_device_properties(0)
print(f"before: {torch.cuda.max_memory_reserved()/1e9:.1f} GB reserved of {gpu.total_memory/1e9:.1f} GB")
ckpts = sorted(glob.glob(f"{OUT_DIR}/checkpoint-*"), key = lambda p: int(p.rsplit('-',1)[1]))
t0 = time.time()
stats = trainer.train(resume_from_checkpoint = ckpts[-1] if (RESUME and ckpts) else None)
print(f"done in {(time.time()-t0)/60:.0f} min; peak {torch.cuda.max_memory_reserved()/1e9:.1f} GB")
json.dump(trainer.state.log_history, open(f"{OUT_DIR}/log_history.json", "w"), indent = 1)""")

code("""#@title 9 · Save the adapter (small) to Drive / working dir
ADAPTER = f"{OUT_DIR}/adapter"
model.save_pretrained(ADAPTER); tokenizer.save_pretrained(ADAPTER)
print("adapter files:", os.listdir(ADAPTER))
# loss curve summary
hist = trainer.state.log_history
tr = [(h["step"], h["loss"]) for h in hist if "loss" in h]
ev = [(h["step"], h["eval_loss"]) for h in hist if "eval_loss" in h]
print("train loss first/last:", tr[0], tr[-1]); print("eval loss:", ev)""")

code("""#@title 10 · Smoke test: decompile one held-out function and compare with the truth
from unsloth import FastLanguageModel
FastLanguageModel.for_inference(model)
import random
val_raw = [json.loads(l) for l in open(f"{DATA_DIR}/val.jsonl")]
fn_recs = [r for r in val_raw if r["kind"] == "function"]
rec = random.Random(0).choice(fn_recs)
msgs = rec["prompt"]
inputs = tokenizer.apply_chat_template(msgs, add_generation_prompt = True, return_tensors = "pt", tokenize = True, return_dict = True).to("cuda")
out = model.generate(**inputs, max_new_tokens = 400, do_sample = False)
gen = tokenizer.decode(out[0][inputs["input_ids"].shape[1]:], skip_special_tokens = True)
print("=== ID:", rec["id"]); print("=== MODEL OUTPUT ==="); print(gen); print("=== GROUND TRUTH ==="); print(rec["completion"][0]["content"])""")

code("""#@title 11 · Optional: GGUF for running on the Mac (≈4.5 GB, set to True when you want it)
if False:
    model.save_pretrained_gguf(f"{BASE}/gguf/{RUN_NAME}", tokenizer, quantization_method = "q4_k_m")""")

nb = {"cells": cells, "metadata": {"accelerator": "GPU", "colab": {"provenance": [], "gpuType": "T4"},
      "kernelspec": {"display_name": "Python 3", "name": "python3"}, "language_info": {"name": "python"}},
      "nbformat": 4, "nbformat_minor": 5}
json.dump(nb, open("train_qwen_coder7b_v2.ipynb", "w"), indent=1)
print("wrote train_qwen_coder7b_v2.ipynb with", len(cells), "cells")
