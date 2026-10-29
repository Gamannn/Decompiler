"""Build the pilot dataset root (17 verified-usable on-box contracts) and RE-VERIFY overlap on flattened
sources: bridge sources are Etherscan standard-JSON, which the 14 Oct scan tokenized as escaped text."""
import json, re, shutil, sys, hashlib
from pathlib import Path
sys.path.insert(0, '/home/btechproject/Decompiler/indep_eval/onbox')
D = Path('/home/btechproject/Decompiler'); WS = Path('/home/btechproject/thikm_workspace')
BR = Path(sys.argv[1]); P = D / 'indep_eval/pilot'
cands = json.load(open(D / 'indep_eval/onbox/pilot_candidates.json'))['usable']
def flatten(text):
    t = text.strip()
    if t.startswith('{{') and t.endswith('}}'): t = t[1:-1]
    if t.startswith('{'):
        try:
            j = json.loads(t); srcs = j.get('sources', j)
            return '\n\n'.join(v['content'] for v in srcs.values() if isinstance(v, dict) and 'content' in v)
        except Exception: pass
    return text
rows, mapping = {}, {}
for k in cands:
    if k.startswith('A:'):
        n = k.split('_')[1]; sid = f'pa_b6x_{n}'; src = WS / f'batch6_700/contract_{n}'
        files = dict(source=src / 'source.sol', bytecode=src / 'bytecode.txt', tac=None)
    elif k.startswith('C:'):
        n = k.split(':')[-1]; sid = f'pc_b6_{n}'; src = D / f'giga_batch6_dataset/dataset/contract_{n}'
        files = dict(source=src / 'source.sol', bytecode=src / 'bytecode.txt', tac=src / 'gigahorse.tac')
    else:
        _, path = k.split(':', 1); fam, chain, addr = path.split('/'); sid = f'pd_{fam}_{chain}_{addr[:10]}'.replace('-', '_')
        src = BR / fam / chain / addr
        files = dict(source=src / 'source.sol', bytecode=src / 'runtime_bytecode.txt', tac=None)
    out = P / 'dataset' / sid; out.mkdir(parents=True, exist_ok=True)
    (out / 'source.sol').write_text(flatten(files['source'].read_text(errors='ignore')))
    shutil.copy(files['bytecode'], out / 'bytecode.txt')
    if files['tac']: shutil.copy(files['tac'], out / 'gigahorse.tac')
    mapping[sid] = dict(scan_id=k, origin=str(files['source'].parent), needs_gigahorse=files['tac'] is None)
json.dump(mapping, open(P / 'membership.json', 'w'), indent=1)
# ---- re-verify overlap with the SAME tokenizer as the scan, on flattened sources ----
import importlib.util
spec = importlib.util.spec_from_file_location('scan', D / 'indep_eval/onbox/scan.py')
toks = lambda s: re.findall(r'[A-Za-z_]\w*|\d+|\S', re.sub(r'//[^\n]*|/\*.*?\*/', '', s, flags=re.S))
grams = lambda t: {hash(tuple(t[i:i + 4])) for i in range(len(t) - 3)}
ref = {}
for root, pre in ((D / 'giga700-dataset/dataset', ''), (D / 'giga_batch6_dataset/dataset', 'b6:'), (D / 'giga300/dataset', '')):
    for p in root.iterdir():
        f = p / 'source.sol'
        if f.exists():
            t = toks(f.read_text(errors='ignore')); ref[pre + p.name] = (grams(t), hashlib.md5(' '.join(t).encode()).hexdigest())
ov = {}
for sid, m in mapping.items():
    t = toks((P / 'dataset' / sid / 'source.sol').read_text(errors='ignore')); g = grams(t); h = hashlib.md5(' '.join(t).encode()).hexdigest()
    self_key = 'b6:contract_' + sid.split('_')[-1] if sid.startswith('pc_') else None
    best = max(((len(g & rg) / len(g | rg) if g | rg else 0), k, rh == h) for k, (rg, rh) in ref.items() if k != self_key)
    ov[sid] = round(best[0], 3); m.update(maxJ_flat=best[0], nearest=best[1], exact=best[2], tokens=len(t))
    print(f'{sid:42} tokens={len(t):<6} maxJ={best[0]:.3f} nearest={best[1]} exact={best[2]}')
# within-pilot similarity
ids = list(mapping)
for i, a in enumerate(ids):
    ga = grams(toks((P / 'dataset' / a / 'source.sol').read_text(errors='ignore')))
    for b in ids[:i]:
        gb = grams(toks((P / 'dataset' / b / 'source.sol').read_text(errors='ignore')))
        j = len(ga & gb) / len(ga | gb) if ga | gb else 0
        if j >= 0.5: print(f'   within-pilot J={j:.2f}: {a} ~ {b}')
json.dump(mapping, open(P / 'membership.json', 'w'), indent=1)
json.dump(ov, open(P / 'overlap.json', 'w'))
