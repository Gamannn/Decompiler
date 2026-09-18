import json
cells=[]
def md(s): cells.append({"cell_type":"markdown","metadata":{},"source":s})
def code(s): cells.append({"cell_type":"code","metadata":{},"execution_count":None,"outputs":[],"source":s})
install=open('make_notebook.py').read().split('code("""')[1].split('""")')[0]
md("""# Giga700 decompiler · run the trained model on the held-out contracts

Loads the adapter saved by the training notebook, runs the decompile driver (skeleton call + one call per function)
on validation contracts, and writes `outputs/<run>/<contract>/source.sol` to Drive.

**Before running:** T4 runtime. `val_raw.zip` uploaded to `MyDrive/decompiler/`. The adapter must exist at
`MyDrive/decompiler/runs/<RUN_NAME>/adapter`.""")
code(install)
code("""#@title 2 · Settings
import os, sys, json, glob, shutil, time, zipfile, torch
RUN_NAME = "qwen-coder7b-r32-seq6k"
LIMIT    = 20          # contracts to decompile this session (≈4-5 min each on a T4). None = all 68.
from google.colab import drive; drive.mount("/content/drive")
BASE    = "/content/drive/MyDrive/decompiler"
ADAPTER = f"{BASE}/runs/{RUN_NAME}/adapter"
OUT     = f"{BASE}/outputs/{RUN_NAME}"
WORK    = "/content/work"; os.makedirs(WORK, exist_ok=True); os.makedirs(OUT, exist_ok=True)
zipfile.ZipFile(f"{BASE}/val_raw.zip").extractall(WORK)
sys.path.insert(0, WORK); os.chdir(WORK)
assert os.path.exists(ADAPTER), f"adapter not found at {ADAPTER}"
print("adapter:", os.listdir(ADAPTER)); print("outputs ->", OUT)""")
code("""#@title 3 · Load base model + adapter
from unsloth import FastLanguageModel
model, tokenizer = FastLanguageModel.from_pretrained(model_name = ADAPTER, max_seq_length = 6144, load_in_4bit = True)
FastLanguageModel.for_inference(model)
print(f"GPU memory: {torch.cuda.memory_allocated()/1e9:.2f} GB")""")
code("""#@title 4 · Decompile the held-out contracts (writes to Drive after every contract; safe to re-run, skips done ones)
import decompile as D
backend = D.UnslothBackend(model, tokenizer)
cids = json.load(open("data_fn/val_contracts.json"))
cids = cids[:LIMIT] if LIMIT else cids
for i, cid in enumerate(cids, 1):
    if os.path.exists(f"{OUT}/{cid}/source.sol"):
        print(f"[{i}/{len(cids)}] {cid} done earlier, skipping"); continue
    t0 = time.time(); print(f"[{i}/{len(cids)}] {cid}")
    d = f"giga700-dataset/dataset/{cid}"
    res = D.run_contract(cid, open(f"{d}/gigahorse.tac", errors="ignore").read(), open(f"{d}/bytecode.txt").read(),
                         backend, log = lambda s: None)
    os.makedirs(f"{OUT}/{cid}", exist_ok=True)
    open(f"{OUT}/{cid}/source.sol", "w").write(res["source"])
    json.dump({k: v for k, v in res.items() if k != "source"}, open(f"{OUT}/{cid}/result.json", "w"), indent=1)
    print(f"    {res['n_calls']} calls, {time.time()-t0:.0f} s")
print("finished ->", OUT)""")
code("""#@title 5 · Show one result next to its skeleton
cid = cids[0]
print(open(f"{OUT}/{cid}/source.sol").read()[:3000])""")
code("""#@title 6 · Zip the outputs for download to the Mac (Files panel → decompiler_outputs.zip)
shutil.make_archive("/content/decompiler_outputs", "zip", f"{BASE}/outputs")
print("zip at /content/decompiler_outputs.zip  (also in Drive at decompiler/outputs/)")""")
nb={"cells":cells,"metadata":{"accelerator":"GPU","colab":{"provenance":[],"gpuType":"T4"},"kernelspec":{"display_name":"Python 3","name":"python3"},"language_info":{"name":"python"}},"nbformat":4,"nbformat_minor":5}
json.dump(nb,open("infer_val.ipynb","w"),indent=1); print("wrote infer_val.ipynb")
