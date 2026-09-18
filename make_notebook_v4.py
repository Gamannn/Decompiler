import json
cells=[]
def md(s): cells.append({"cell_type":"markdown","metadata":{},"source":s})
def code(s): cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":s})
install=json.load(open('train_qwen_coder7b_v2.ipynb'))['cells'][1]['source']
md("""# Giga700 decompiler · round four · chunked data, continue round three

Loads the round-three LoRA adapter and keeps training it on the CHUNKED data, where each example
contains several related functions so the model writes them consistently in one generation.""")
code(install)
code("""#@title 2 · Settings
import os, json, glob, shutil, time, torch
MAX_SEQ     = 6144
LR          = 6e-5      # continuing again, a notch below round three
EPOCHS      = 1         # a further ~400 steps on top of round two's 300
MICRO_BATCH = 1
GRAD_ACCUM  = 16
EVAL_EVERY  = 100
SAVE_EVERY  = 50
EVAL_N      = 100
RUN_NAME    = "qwen-coder7b-v4-chunk-r32-seq6k"
BASE = "/kaggle/working/decompiler"
hits = glob.glob("/kaggle/input/**/train.jsonl", recursive=True)
assert hits, "attach the giga700-data-fn-v2 dataset"
DATA_DIR = os.path.dirname(hits[0])
cands = [os.path.dirname(p) for p in glob.glob("/kaggle/input/**/adapter_config.json", recursive=True)]
assert cands, "attach the giga700-adapter-v2 dataset"
ADAPTER_IN = sorted(cands)[-1]
OUT_DIR = f"{BASE}/runs/{RUN_NAME}"; os.makedirs(OUT_DIR, exist_ok=True)
RESUME = bool(glob.glob(f"{OUT_DIR}/checkpoint-*"))
print("data:", DATA_DIR); print("starting adapter:", ADAPTER_IN); print("out:", OUT_DIR)
print("GPU:", torch.cuda.get_device_name(0))""")
code("""#@title 3 · Load base + the round-two adapter, keep it trainable
from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(
    model_name = ADAPTER_IN, max_seq_length = MAX_SEQ, load_in_4bit = True)
FastLanguageModel.for_training(model)
n_train = sum(p.numel() for p in model.parameters() if p.requires_grad)
print(f"trainable params: {n_train:,}")
assert n_train > 1_000_000, "adapter loaded frozen; nothing would train"
print(f"GPU memory: {torch.cuda.memory_allocated()/1e9:.2f} GB")""")
code("""#@title 4 · Data (same v2 pairs, same length filter)
from datasets import load_dataset
from unsloth.chat_templates import get_chat_template
tokenizer = get_chat_template(tokenizer, chat_template = "qwen-2.5")
def to_conversation(rec):
    text = tokenizer.apply_chat_template(rec["prompt"] + rec["completion"], tokenize = False, add_generation_prompt = False)
    return {"text": text, "kind": rec["kind"]}
raw = load_dataset("json", data_files = {"train": f"{DATA_DIR}/train.jsonl", "val": f"{DATA_DIR}/val.jsonl"})
ds  = raw.map(to_conversation, remove_columns = raw["train"].column_names, num_proc = 2)
def short_enough(ex):
    return len(tokenizer(ex["text"], add_special_tokens = False)["input_ids"]) <= MAX_SEQ - 8
before = {k: len(v) for k, v in ds.items()}
ds = ds.filter(short_enough, num_proc = 2)
print("kept:", {k: f"{len(v)}/{before[k]}" for k, v in ds.items()})""")
code("""#@title 5 · Trainer
from trl import SFTTrainer, SFTConfig
from unsloth import is_bfloat16_supported
trainer = SFTTrainer(
    model = model, tokenizer = tokenizer,
    train_dataset = ds["train"],
    eval_dataset  = ds["val"].shuffle(seed = 0).select(range(min(EVAL_N, len(ds["val"])))),
    args = SFTConfig(
        output_dir = OUT_DIR, dataset_text_field = "text", max_length = MAX_SEQ,
        per_device_train_batch_size = MICRO_BATCH, per_device_eval_batch_size = MICRO_BATCH,
        gradient_accumulation_steps = GRAD_ACCUM, num_train_epochs = EPOCHS,
        learning_rate = LR, lr_scheduler_type = "cosine", warmup_ratio = 0.0,
        fp16 = not is_bfloat16_supported(), bf16 = is_bfloat16_supported(),
        logging_steps = 10,
        eval_strategy = "steps", eval_steps = EVAL_EVERY,
        save_strategy = "steps", save_steps = SAVE_EVERY, save_total_limit = 2,
        optim = "adamw_8bit", seed = 3407, report_to = "none", dataset_num_proc = 2,
    ),
)
from unsloth.chat_templates import train_on_responses_only
trainer = train_on_responses_only(trainer,
    instruction_part = "<|im_start|>user\\n", response_part = "<|im_start|>assistant\\n")
b = trainer.train_dataset[0]; lab = [t for t in b["labels"] if t != -100]
print("prompt tokens:", len(b["input_ids"]) - len(lab), "| trained tokens:", len(lab))
assert lab and len(lab) < 0.6 * len(b["input_ids"]), "response masking is wrong\"""")
code("""#@title 6 · Train
ck = sorted(glob.glob(f"{OUT_DIR}/checkpoint-*"), key = lambda p: int(p.rsplit('-',1)[1]))
t0 = time.time()
trainer.train(resume_from_checkpoint = ck[-1] if ck else None)
print(f"{(time.time()-t0)/60:.0f} min; peak {torch.cuda.max_memory_reserved()/1e9:.1f} GB")
json.dump(trainer.state.log_history, open(f"{OUT_DIR}/log_history.json", "w"), indent=1)""")
code("""#@title 7 · Save the adapter
A = f"{OUT_DIR}/adapter"; model.save_pretrained(A); tokenizer.save_pretrained(A)
hist = trainer.state.log_history
print("eval losses:", [(h["step"], round(h["eval_loss"], 4)) for h in hist if "eval_loss" in h])
print("saved ->", A, os.listdir(A))""")
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
json.dump(nb,open("train_qwen_coder7b_v4.ipynb","w"),indent=1); print("wrote train_qwen_coder7b_v4.ipynb")
