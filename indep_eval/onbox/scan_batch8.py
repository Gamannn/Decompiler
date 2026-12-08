"""batch8 independence scan (30 Oct). Same method as scan_batch7.py.

Candidates: the 303 dirs of `batch8_contracts_300/` (source_index 1326+).
Reference = EVERY contract in giga700 + giga_batch6 + giga300 (1,975)
           + the 59 independent batch7 contracts (to catch cross-batch dups).

  python3 -I indep_eval/onbox/scan_batch8.py indep_eval/batch8/scan_results.json
"""
import json, re, hashlib, sys
from pathlib import Path

D = Path(__file__).resolve().parents[2]
OUT = Path(sys.argv[1])
CAND = D / 'batch8_contracts_300'

def toks(s):
    s = re.sub(r'//[^\n]*|/\*.*?\*/', '', s, flags=re.S)
    return re.findall(r'[A-Za-z_]\w*|\d+|\S', s)

def flatten(text):
    t = text.strip()
    if t.startswith('{{') and t.endswith('}}'): t = t[1:-1]
    if t.startswith('{'):
        try:
            j = json.loads(t); srcs = j.get('sources', j)
            return '\n\n'.join(v['content'] for v in srcs.values()
                               if isinstance(v, dict) and 'content' in v)
        except Exception: pass
    return text

def grams(t):
    return {hashlib.md5('\x00'.join(t[i:i+4]).encode()).digest()[:8] for i in range(len(t) - 3)}

def bc_norm(b):
    b = b.strip().lower().removeprefix('0x')
    if not re.fullmatch(r'[0-9a-f]*', b): return None
    if len(b) > 4:
        n = int(b[-4:], 16) * 2 + 4
        if 0 < n < len(b): b = b[:-n]
    return hashlib.md5(b.encode()).hexdigest() if b else None

def pragma(s):
    m = re.search(r'pragma\s+solidity\s*[\^>=<~\s]*(\d+\.\d+)', s)
    return m.group(1) if m else '?'

def meta(p):
    if not p.exists(): return {}
    blocks = re.split(r'\n(?=[A-Z][A-Za-z ]*:)', p.read_text(errors='ignore'))
    out = {}
    for b in blocks:
        if ':' not in b: continue
        k, _, v = b.partition(':')
        out[k.strip()] = v.strip()
    return out

PUB = re.compile(r'\bfunction\s+(\w+)\s*\(([^)]*)\)([^{;]*)')
def public_fns(s):
    n = 0
    for m in PUB.finditer(s):
        if not re.search(r'\b(internal|private)\b', m.group(3)): n += 1
    return n

# ---- reference corpus (1,975 + 59 batch7 independents) ----
ref = {}
for p in (D / 'giga700-dataset/dataset').iterdir(): ref[p.name] = p
for p in (D / 'giga_batch6_dataset/dataset').iterdir(): ref['b6:' + p.name.split('_')[1]] = p
for p in (D / 'giga300/dataset').iterdir(): ref[p.name] = p

b7_ids_path = D / 'indep_eval/batch7/ids_indep59.json'
if b7_ids_path.exists():
    b7_ids = json.load(open(b7_ids_path))
    b7_ds = D / 'indep_eval/batch7/dataset'
    if not b7_ds.exists():
        b7_ds = D / 'batch7_contracts_300'
    for cid in b7_ids:
        p = b7_ds / cid
        if p.exists(): ref['b7:' + cid] = p
    print(f'added {len(b7_ids)} batch7 independents to reference')

R = {}
for k, p in ref.items():
    s = (p / 'source.sol').read_text(errors='ignore') if (p / 'source.sol').exists() else ''
    b = (p / 'bytecode.txt').read_text(errors='ignore') if (p / 'bytecode.txt').exists() else ''
    t = toks(flatten(s))
    R[k] = dict(g=grams(t), h=hashlib.md5(' '.join(t).encode()).hexdigest(), bc=bc_norm(b))
print(f'reference: {len(R)} contracts', flush=True)

rows = {}
cands = sorted(d for d in CAND.iterdir() if d.is_dir() and d.name.startswith('contract_'))
for i, d in enumerate(cands, 1):
    m = meta(d / 'meta.txt')
    s = flatten((d / 'source.sol').read_text(errors='ignore'))
    t = toks(s); g = grams(t); h = hashlib.md5(' '.join(t).encode()).hexdigest()
    bc = bc_norm((d / 'bytecode.txt').read_text(errors='ignore'))
    best, bk, exact, bcdup = 0.0, None, False, False
    for k, r in R.items():
        if r['h'] == h and t: exact = True
        if bc and r['bc'] == bc: bcdup = True
        if g and r['g']:
            j = len(g & r['g']) / len(g | r['g'])
            if j > best: best, bk = j, k
    rows[d.name] = dict(
        addr=m.get('Contract Address', ''), name=m.get('Contract Name', ''),
        compiler=m.get('Compiler Version', ''), proxy=m.get('Proxy', ''),
        fmt=m.get('Source Format', ''), tokens=len(t), pragma=pragma(s),
        pub_fns=public_fns(s), maxJ=round(best, 3), nearest=bk,
        exact_src_dup=exact, bytecode_dup=bcdup, has_bc=bool(bc),
        src_hash=h, bc_hash=bc)
    rows[d.name]['_g'] = g
    if i % 50 == 0: print(f'  {i}/{len(cands)}', flush=True)

# ---- within-candidate dedup ----
ids = sorted(rows); rep = {}
for i, a in enumerate(ids):
    rep[a] = a
    for b in ids[:i]:
        if rep[b] != b: continue
        ra, rb = rows[a], rows[b]
        same = (ra['src_hash'] == rb['src_hash'] and ra['tokens']) or \
               (ra['bc_hash'] and ra['bc_hash'] == rb['bc_hash'])
        if not same and ra['_g'] and rb['_g']:
            same = len(ra['_g'] & rb['_g']) / len(ra['_g'] | rb['_g']) >= 0.8
        if same: rep[a] = b; break
for k in rows:
    rows[k]['dup_of_candidate'] = None if rep[k] == k else rep[k]
    rows[k].pop('_g')

# ---- extract usable IDs ----
usable = []
for k, r in sorted(rows.items()):
    if r['exact_src_dup'] or r['bytecode_dup'] or r['dup_of_candidate']: continue
    if r['maxJ'] >= 0.30 or r['pub_fns'] == 0 or r['tokens'] < 200 or not r['has_bc']: continue
    usable.append(k)

# ---- strata (for scoring overlap bins) ----
strata = {}
for k, r in rows.items():
    strata[k] = dict(maxJ=r['maxJ'], bin='<0.15' if r['maxJ'] < 0.15 else '0.15-0.30' if r['maxJ'] < 0.30 else '>=0.30',
                      independent=k in usable, compiler=r['compiler'], pub_fns=r['pub_fns'], tokens=r['tokens'])

json.dump(dict(rows=rows, n_ref=len(R)), open(OUT, 'w'), indent=0)
json.dump(usable, open(OUT.parent / 'ids_indep.json', 'w'))
json.dump(sorted(rows.keys()), open(OUT.parent / 'ids_all300.json', 'w'))
json.dump(strata, open(OUT.parent / 'strata.json', 'w'), indent=0)
print(f'\nusable (independent): {len(usable)}')
print(f'saved: {OUT}, ids_indep.json, ids_all300.json, strata.json')
