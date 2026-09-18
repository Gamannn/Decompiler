import json, sys
RUN = sys.argv[1] if len(sys.argv) > 1 else "qwen-coder7b-r32-seq6k"
SRC_KERNEL = sys.argv[2] if len(sys.argv) > 2 else "train-qwen-coder7b"
CHUNK = int(sys.argv[3]) if len(sys.argv) > 3 else 0
cells=[]
def md(s): cells.append({"cell_type":"markdown","metadata":{},"source":s})
def code(s): cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":s})
install=json.load(open('train_qwen_coder7b.ipynb'))['cells'][1]['source']   # the rendered cell, escapes already resolved
md(f"""# Giga700 decompiler · held-out inference (Kaggle) · run `{RUN}`
Loads the newest checkpoint/adapter from the training notebook's output, runs the decompile driver on all
validation contracts, writes `outputs/{RUN}/<contract>/source.sol` + `result.json`.""")
code(install)
code(f"""#@title 2 · Locate adapter, data and driver
import os, sys, glob, json, time, shutil, torch
RUN = "{RUN}"
# any directory under /kaggle/input holding an adapter_config.json is a candidate; prefer this run, newest checkpoint
cands = [os.path.dirname(p) for p in glob.glob("/kaggle/input/**/adapter_config.json", recursive=True)]
assert cands, "no adapter found: attach the adapter dataset via Add Input"
mine = [c for c in cands if RUN in c] or cands
def rank(p):
    tail = os.path.basename(p)
    return int(tail.rsplit("-", 1)[1]) if tail.startswith("checkpoint-") else 10**9   # a saved 'adapter' beats checkpoints
ADAPTER = sorted(mine, key=rank)[-1]
DRV = os.path.dirname(glob.glob("/kaggle/input/**/decompile.py", recursive=True)[0])
OUT = f"/kaggle/working/outputs/{{RUN}}"; os.makedirs(OUT, exist_ok=True)
sys.path.insert(0, DRV); os.chdir(DRV)
print("candidates:", cands); print("adapter:", ADAPTER); print("driver dir:", DRV)
print("GPU:", torch.cuda.get_device_name(0))""")

code("""#@title 3 · Load base + adapter
from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(model_name = ADAPTER, max_seq_length = 6144, load_in_4bit = True)
FastLanguageModel.for_inference(model)
print(f"GPU memory: {torch.cuda.memory_allocated()/1e9:.2f} GB")""")
code("""#@title 4 · Decompile every held-out contract
CHUNK_BUDGET = __CHUNK__     # 0 = one function per call; >0 packs functions into one call
import decompile as D
backend = D.UnslothBackend(model, tokenizer)
cids = json.load(open("data_fn/val_contracts.json"))
t_all = time.time()
for i, cid in enumerate(cids, 1):
    if os.path.exists(f"{OUT}/{cid}/source.sol"): continue
    t0 = time.time()
    d = f"giga700-dataset/dataset/{cid}"
    res = D.run_contract(cid, open(f"{d}/gigahorse.tac", errors="ignore").read(), open(f"{d}/bytecode.txt").read(),
                         backend, log = lambda s: None, chunk_budget = CHUNK_BUDGET)
    os.makedirs(f"{OUT}/{cid}", exist_ok=True)
    open(f"{OUT}/{cid}/source.sol", "w").write(res["source"])
    json.dump({k: v for k, v in res.items() if k != "source"}, open(f"{OUT}/{cid}/result.json", "w"), indent=1)
    print(f"[{i}/{len(cids)}] {cid}: {res['n_calls']} calls, {time.time()-t0:.0f} s  (elapsed {(time.time()-t_all)/60:.0f} min)", flush=True)
print("finished ->", OUT)""")
code("""#@title 5 · Peek at one result
print(open(f"{OUT}/{cids[0]}/source.sol").read()[:2500])""")
for c in cells:
    c["source"] = c["source"].replace("__CHUNK__", str(CHUNK))
nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
out=f"infer_kaggle_{RUN}.ipynb"; json.dump(nb,open(out,"w"),indent=1); print("wrote", out)
