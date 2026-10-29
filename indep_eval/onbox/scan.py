"""Independent-pool scan (14 Oct). Reference = EVERY contract in giga700, giga_batch6, giga300 (trained or
not). Candidates: A batch6_700 1001-1025; B giga300 dirs outside the 285; C corpus contracts in no training
set, not dev68, not the 285; D CCIP + Wormhole sources. Read-only on all inputs."""
import json, re, hashlib, glob, os, sys
from pathlib import Path
from collections import defaultdict
D = Path('/home/btechproject/Decompiler'); WS = Path('/home/btechproject/thikm_workspace')
OUT = Path(sys.argv[1])
def toks(s):
    s = re.sub(r'//[^\n]*|/\*.*?\*/', '', s, flags=re.S)
    return re.findall(r'[A-Za-z_]\w*|\d+|\S', s)
def flatten(text):
    """Etherscan standard-JSON sources ({{"language":..,"sources":{..}}}) -> concatenated Solidity. Without
    this the 14 Oct scan tokenized escaped JSON (`\\npragma`), which lowered every similarity and hid that
    the CCIP contracts are near-copies of each other (found 14 Oct while building the pilot)."""
    t = text.strip()
    if t.startswith('{{') and t.endswith('}}'): t = t[1:-1]
    if t.startswith('{'):
        try:
            j = json.loads(t); srcs = j.get('sources', j)
            return '\n\n'.join(v['content'] for v in srcs.values() if isinstance(v, dict) and 'content' in v)
        except Exception: pass
    return text
def grams(t): return {hash(tuple(t[i:i + 4])) for i in range(len(t) - 3)}
def bc_norm(b):
    b = b.strip().lower().removeprefix('0x')
    if not re.fullmatch(r'[0-9a-f]*', b): return None   # an error text saved in place of bytecode
    if len(b) > 4:                                   # strip CBOR metadata: last 2 bytes = its length
        n = int(b[-4:], 16) * 2 + 4
        if 0 < n < len(b): b = b[:-n]
    return hashlib.md5(b.encode()).hexdigest() if b else None
def pragma(s):
    m = re.search(r'pragma\s+solidity\s*[\^>=<~\s]*(\d+\.\d+)', s); return m.group(1) if m else '?'
# ---- training / dev / test membership (ids as written in every data_* split) ----
train_ids, val_ids = set(), set()
for f in glob.glob(str(D / 'data_*/train.jsonl')):
    for l in open(f): train_ids.add(json.loads(l)['id'].split('::')[0])
for f in glob.glob(str(D / 'data_*/val_contracts.json')): val_ids |= set(json.load(open(f)))
test = set(json.load(open(D / 'giga300/test_285.json')))
def canon(i):                                         # b6_contract_0011 / contract_0011 -> b6:0011
    m = re.fullmatch(r'(?:b6_)?contract_(\d{4})', i); return f'b6:{m.group(1)}' if m else i
train_c = {canon(i) for i in train_ids}; val_c = {canon(i) for i in val_ids}
# ---- reference corpus ----
ref = {}
for p in (D / 'giga700-dataset/dataset').iterdir(): ref[p.name] = p
for p in (D / 'giga_batch6_dataset/dataset').iterdir(): ref['b6:' + p.name.split('_')[1]] = p
for p in (D / 'giga300/dataset').iterdir(): ref[p.name] = p
R = {}
for k, p in ref.items():
    s = (p / 'source.sol').read_text(errors='ignore') if (p / 'source.sol').exists() else ''
    b = (p / 'bytecode.txt').read_text(errors='ignore') if (p / 'bytecode.txt').exists() else ''
    t = toks(s); R[k] = dict(g=grams(t), h=hashlib.md5(' '.join(t).encode()).hexdigest(), bc=bc_norm(b))
# ---- candidates ----
C = {}
for i in range(1001, 1026):
    p = WS / f'batch6_700/contract_{i:04d}'
    if p.exists(): C[f'A:b6x_{i:04d}'] = dict(src=p / 'source.sol', bc=p / 'bytecode.txt', tac=None, pool='A batch6 1001-1025')
for p in (D / 'giga300/dataset').iterdir():
    if p.name not in test: C['B:' + p.name] = dict(src=p / 'source.sol', bc=p / 'bytecode.txt', tac=p / 'gigahorse.tac', pool='B giga300 outside 285', ref=p.name)
for k, p in ref.items():
    if k in test or k.startswith(('b04_contract_1', 'b05')) and (D / 'giga300/dataset' / k).exists(): continue
    if k not in train_c and k not in val_c:
        C['C:' + k] = dict(src=p / 'source.sol', bc=p / 'bytecode.txt', tac=p / 'gigahorse.tac', pool='C corpus, never trained', ref=k)
for s in glob.glob(f'{sys.argv[2]}/**/*.sol', recursive=True):
    p = Path(s); addr = next((x for x in p.parts if x.startswith('0x')), p.stem)
    bcf = p.parent / 'runtime_bytecode.txt'
    C[f'D:{p.parts[-4] if len(p.parts) > 3 else ""}/{p.parts[-3]}/{addr}'] = dict(src=p, bc=bcf if bcf.exists() else None, tac=None, pool='D bridge (CCIP/Wormhole)')
rows = {}
for cid, c in C.items():
    s = flatten(c['src'].read_text(errors='ignore')) if c['src'] and c['src'].exists() else ''
    t = toks(s); g = grams(t); h = hashlib.md5(' '.join(t).encode()).hexdigest()
    bc = bc_norm(c['bc'].read_text(errors='ignore')) if c.get('bc') and c['bc'].exists() else None
    best, bk, exact, bcdup = 0.0, None, False, False
    for k, r in R.items():
        if k == c.get('ref'): continue
        if r['h'] == h and t: exact = True
        if bc and r['bc'] == bc: bcdup = True
        if g and r['g']:
            j = len(g & r['g']) / len(g | r['g'])
            if j > best: best, bk = j, k
    rows[cid] = dict(pool=c['pool'], tokens=len(t), pragma=pragma(s), maxJ=round(best, 3), nearest=bk,
                     exact_src_dup=exact, bytecode_dup=bcdup, has_tac=bool(c.get('tac') and c['tac'].exists()),
                     has_bc=bool(bc), src_hash=h, bc_hash=bc, grams=None)
    rows[cid]['_g'] = g
# ---- within-candidate dedup: cluster exact src / bytecode / J>=0.8, keep the first ----
ids = sorted(rows); rep = {}
for i, a in enumerate(ids):
    rep[a] = a
    for b in ids[:i]:
        if rep[b] != b: continue
        ra, rb = rows[a], rows[b]
        same = (ra['src_hash'] == rb['src_hash'] and ra['tokens']) or (ra['bc_hash'] and ra['bc_hash'] == rb['bc_hash'])
        if not same and ra['_g'] and rb['_g']:
            same = len(ra['_g'] & rb['_g']) / len(ra['_g'] | rb['_g']) >= 0.8
        if same: rep[a] = b; break
for k in rows: rows[k]['dup_of_candidate'] = None if rep[k] == k else rep[k]; rows[k].pop('_g')
json.dump(dict(rows=rows, n_train_ids=len(train_c), n_val=len(val_c), n_ref=len(R)), open(OUT, 'w'), indent=0)
print('done', len(rows))
