#!/usr/bin/env python3
"""
Phase 2: build function-level SFT pairs from giga700-dataset.

Per contract we emit
  1 skeleton pair : header + getter TAC            ->  pragma, contract decl, state vars, events, structs, enums, modifiers
  N function pairs: header + skeleton + fn TAC     ->  that function's Solidity   (private helpers it calls are appended to the input)

Both use TRL's conversational prompt/completion format so the loss is computed on the completion only.
Split is by contract (train/val), so no function of a validation contract is ever in training.

Usage:
  python prepare_functions.py --dataset giga700-dataset --out data_fn \
      --tokenizer-json ~/.cache/huggingface/hub/.../tokenizer.json --max-tokens 4096
"""
import argparse, csv, hashlib, json, random, re, statistics, sys
from collections import Counter, defaultdict
from pathlib import Path

# ----------------------------------------------------------------------------- prompts
SYS_FUNCTION = (
    "You are an EVM decompiler. Input: recovered facts about a contract, the Solidity declarations "
    "already reconstructed for it (state variables, events, modifiers), and the Gigahorse three-address-code "
    "IR of ONE public function plus any private helpers it calls. Output: that function in Solidity, using the "
    "declared state variable names and the syntax of the stated compiler version, followed by any internal or "
    "private functions it calls and, before them, any interface or library it uses that is not already declared. "
    "Output only Solidity."
)
SYS_CHUNK = (
    "You are an EVM decompiler. Input: recovered facts about a contract, the Solidity declarations already "
    "reconstructed for it, and the Gigahorse three-address-code IR of SEVERAL public functions plus the private "
    "helpers they call. Output: all of those functions in Solidity, in the order given, using the declared state "
    "variable names consistently across them and the syntax of the stated compiler version. Include any internal "
    "function they call and any interface or library they use that is not already declared, each written once. "
    "Output only Solidity."
)
SYS_SKELETON = (
    "You are an EVM decompiler. Input: recovered facts about a contract (public function signatures, storage layout, "
    "access guards, compiler version) and the IR of its auto-generated getter functions. Output: the contract's "
    "declarations in Solidity: pragma, any interface or library the declarations need, contract header, state "
    "variables with visibility, events, structs, enums, modifiers and the internal functions modifiers call. "
    "Do not write public function bodies. Output only Solidity."
)

# ----------------------------------------------------------------------------- bytecode metadata
def compiler_line(bytecode_hex: str) -> str:
    b = bytecode_hex.strip().lower()
    b = b[2:] if b.startswith('0x') else b
    m = re.search(r'64736f6c6343([0-9a-f]{6})', b)            # "solc" + 3 version bytes  (>= 0.5.9)
    if m:
        v = '.'.join(str(int(m.group(1)[i:i + 2], 16)) for i in (0, 2, 4))
        return f'// Compiler: solc {v}'
    if 'a165627a7a72305820' in b:                                 # bzzr0
        return '// Compiler: solc 0.4.7-0.5.8 (exact version not recorded)'
    if 'a265627a7a7231' in b:                                     # bzzr1 without solc field (rare)
        return '// Compiler: solc 0.5.x'
    return '// Compiler: unknown (older than solc 0.4.7)'

# ----------------------------------------------------------------------------- TAC side
_PC = re.compile(r'^0x[0-9a-f]+:\s*')
_CONST_DEF = re.compile(r'(v[0-9a-f]+)\((0x[0-9a-f]+)\)\s*=\s*CONST\s*$')
_CONST_LHS = re.compile(r'^(v[0-9a-f]+)\(0x[0-9a-f]+\)\s*=')
_CONST_USE = re.compile(r'v[0-9a-f]+\((0x[0-9a-f]+)\)')

def compress_tac(text: str) -> str:
    out = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s or s.startswith('=====') or s.startswith('prev=['):
            continue
        if s.startswith('Begin block'):
            out.append('block ' + s.split()[-1]); continue
        if s.startswith('//') or s.startswith('function ') or s == '}':
            out.append(s); continue
        s = _PC.sub('', s)
        s = _CONST_DEF.sub(r'\1 = \2', s)
        s = _CONST_LHS.sub(r'\1 =', s)
        s = _CONST_USE.sub(r'\1', s)
        out.append('  ' + s)
    return '\n'.join(out)

_PUB = re.compile(r'^function (?P<sig>(?P<name>[A-Za-z_$][\w$]*)\((?P<types>[^)]*)\))\(\) public \{')
_PRIV = re.compile(r'^function (?P<addr>0x[0-9a-f]+)\((?P<args>[^)]*)\) private \{')
_CALLPRIV = re.compile(r'CALLPRIVATE v[0-9a-f]+\((0x[0-9a-f]+)\)')

def parse_tac(text: str):
    chunks = re.split(r'^(?=function )', text, flags=re.M)
    header = chunks[0].rstrip()
    public, private = {}, {}
    for ch in chunks[1:]:
        first = ch.split('\n', 1)[0]
        m = _PUB.match(first)
        if m:
            public[m['sig']] = {'name': m['name'], 'types': [t for t in m['types'].split(',') if t], 'body': ch}
            continue
        m = _PRIV.match(first)
        if m:
            private[m['addr']] = ch
    return header, public, private

def enrich_header(header: str, comp_line: str) -> str:
    lines = []
    for l in header.splitlines():
        if l.startswith('// Contract:') or l.startswith('// ---- Gigahorse TAC'):
            continue
        l = re.sub(r'\s+\[from StorageOffset_Type\]', '', l)
        l = re.sub(r'\s+\[stor0x[0-9a-f_]+\]', '', l)                     # tag repeats the slot already on the line
        l = re.sub(r'guarded by stor(0x[0-9a-f]+)(?:_\d+_\d+)?(?:\s+\[[^\]]*\])?', r'guarded by slot \1', l)
        l = re.sub(r'\s{2,}', ' ', l)
        lines.append(l)
    lines.insert(1, comp_line)
    return '\n'.join(lines)

_GETTER_KEEP = re.compile(r'\b(SLOAD|SHA3|CALLDATALOAD|RETURN|AND|DIV|EXP|MSTORE)\b')

def summarize_getter(body: str) -> str:
    """A getter's TAC is boilerplate; keep the signature and the lines that say
    which slot it reads, how the mapping key is hashed and what mask is applied."""
    lines = compress_tac(body).splitlines()
    out, seen = [lines[0]], set()
    for l in lines[1:]:
        if l.startswith('block') or l.startswith('}'): continue
        if _GETTER_KEEP.search(l) and l not in seen:
            seen.add(l); out.append(l)
        if len(out) >= 14: break
    out.append('}')
    return '\n'.join(out)

def helpers_for(body: str, private: dict, max_helpers=4, max_chars=9000):
    """Transitively collect private helpers called from a function body."""
    seen, order, queue = set(), [], [body]
    while queue and len(order) < max_helpers:
        cur = queue.pop(0)
        for addr in _CALLPRIV.findall(cur):
            if addr in seen or addr not in private:
                continue
            seen.add(addr); order.append(addr); queue.append(private[addr])
    out, total = [], 0
    for addr in order:
        t = compress_tac(private[addr])
        if total + len(t) > max_chars:
            out.append(f'// helper {addr} omitted (too long)'); break
        out.append(t); total += len(t)
    return out


# ----------------------------------------------------------------------------- TAC context summary
_KNOWN_TOPICS = {
    'ddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef': 'Transfer(address,address,uint256)',
    '8c5be1e5ebec7d5bd14f71427d1e84f3dd0314c0f7b2291e5b200ac8c7c3b925': 'Approval(address,address,uint256)',
    'e1fffcc4923d04b559f4d29a8bfc6cda04eb5b0d3c460751c2402c5c5cc9109c': 'Deposit(address,uint256)',
    '7fcf532c15f0a6db0bd6d0e038bea71d30d808c7d98cb3bf7268a95bf5081b65': 'Withdrawal(address,uint256)',
    '8be0079c531659141344cd1fd0a4f28419497f9722a3daafe3b4186f6b6457e0': 'OwnershipTransferred(address,address)',
    '62e78cea01bee320cd4e420270b5ea74000d11b0c9f74754ebdbfc544b05a258': 'Paused(address)',
    '5db9ee0a495bf2e6ff9c91a7834c1ba4fdd244a5e8aa4e537bd38aeae4b073aa': 'Unpaused(address)',
    'cc16f5dbb4873280815c1ee09dbe8834ea0a5fb0bff315462690455f581185a7': 'MetadataUpdate(uint256)',
    '17307eab39ab6107e8899845ad3d59bd9653f200f220920489ca2b5937696c31': 'ApprovalForAll(address,address,bool)',
}


def _extract_fn_ops(body: str, private_map: dict, depth=0, visited=None):
    """Extract storage reads/writes, events and external calls from a function's TAC,
    following private helper calls up to 2 levels deep."""
    if visited is None:
        visited = set()
    sload, sstore, logs, calls = set(), set(), [], 0

    for m in re.finditer(r'SLOAD\s+((?:v\w+\()?0x[0-9a-f]+)', body):
        slot = re.search(r'0x([0-9a-f]+)', m.group(1))
        if slot and len(slot.group(1)) <= 4:
            sload.add('0x' + slot.group(1))

    for m in re.finditer(r'SSTORE\s+((?:v\w+\()?0x[0-9a-f]+)', body):
        slot = re.search(r'0x([0-9a-f]+)', m.group(1))
        if slot and len(slot.group(1)) <= 4:
            sstore.add('0x' + slot.group(1))

    for m in re.finditer(r'LOG(\d)\s+(.+)', body):
        args = m.group(2)
        topics = re.findall(r'v\w+\((0x[0-9a-f]{64})\)', args)
        for t in topics:
            name = _KNOWN_TOPICS.get(t[2:], None)
            if name:
                logs.append(name)
            else:
                logs.append('event_' + t[2:10])

    calls += len(re.findall(r'\bCALL\b', body))

    if depth < 2:
        for addr in _CALLPRIV.findall(body):
            if addr in private_map and addr not in visited:
                visited.add(addr)
                sub = _extract_fn_ops(private_map[addr], private_map, depth + 1, visited)
                sload |= sub[0]
                sstore |= sub[1]
                logs += sub[2]
                calls += sub[3]

    return sload, sstore, logs, calls


def summarize_tac_context(public: dict, private: dict, max_chars: int = 4000) -> str:
    """Build a concise summary of what each function accesses in the TAC.

    Output format (one line per function with notable operations):
        // Function operations:
        // transfer(address,uint256): reads slot 0x2,0x3 | writes slot 0x2 | emits Transfer(address,address,uint256)
        // approve(address,uint256): writes slot 0x3 | emits Approval(address,address,uint256)
    """
    lines = ['// Function operations (from TAC analysis):']
    seen_events = set()

    for sig, fn in public.items():
        sload, sstore, logs, calls = _extract_fn_ops(fn['body'], private)
        if not sload and not sstore and not logs and not calls:
            continue
        parts = []
        if sload:
            parts.append('reads slot ' + ','.join(sorted(sload)[:4]))
        if sstore:
            parts.append('writes slot ' + ','.join(sorted(sstore)[:4]))
        if logs:
            unique_logs = []
            for l in logs:
                if l not in unique_logs:
                    unique_logs.append(l)
            parts.append('emits ' + ', '.join(unique_logs[:3]))
            seen_events.update(unique_logs)
        if calls:
            parts.append(str(calls) + ' external call' + ('s' if calls > 1 else ''))

        line = '// ' + sig + ': ' + ' | '.join(parts)
        lines.append(line)

        if sum(len(l) for l in lines) > max_chars:
            lines.append('// ... remaining functions omitted')
            break

    if seen_events:
        lines.append('//')
        lines.append('// Events detected across all functions:')
        for ev in sorted(seen_events):
            if not ev.startswith('event_'):
                lines.append('//   ' + ev)

    return '\n'.join(lines)


# ----------------------------------------------------------------------------- Solidity side
def strip_comments(src: str) -> str:
    """String-aware comment stripper (a '//' inside "http://" must survive)."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c in ('"', "'"):
            j = i + 1
            while j < n and src[j] != c:
                j += 2 if src[j] == '\\' else 1
            out.append(src[i:j + 1]); i = j + 1
        elif src.startswith('//', i):
            j = src.find('\n', i); i = n if j == -1 else j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2); i = n if j == -1 else j + 2
        else:
            out.append(c); i += 1
    s = ''.join(out)
    s = re.sub(r'[ \t]+\n', '\n', s)
    return re.sub(r'\n\s*\n+', '\n\n', s)

def match_brace(s: str, i: int) -> int:
    """i points at '{'; return index of matching '}' (string-aware)."""
    depth, n = 0, len(s)
    while i < n:
        c = s[i]
        if c in ('"', "'"):
            j = i + 1
            while j < n and s[j] != c:
                j += 2 if s[j] == '\\' else 1
            i = j + 1; continue
        if c == '{': depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0: return i
        i += 1
    return -1

_UNIT = re.compile(r'\b(?P<kind>abstract\s+contract|contract|library|interface)\s+(?P<name>\w+)\s*(?:is\s+(?P<bases>[^{]+?))?\s*\{')

def split_units(src: str):
    units = []
    for m in _UNIT.finditer(src):
        end = match_brace(src, m.end() - 1)
        if end == -1: continue
        bases = []
        if m['bases']:
            bases = [re.sub(r'\(.*', '', b).strip() for b in m['bases'].split(',')]
        units.append({'kind': m['kind'].split()[-1], 'name': m['name'], 'bases': bases,
                      'body': src[m.end():end], 'text': src[m.start():end + 1], 'start': m.start()})
    return units

def split_members(body: str):
    """Top-level members of a contract body: (kind, name, params, text)."""
    members, i, n = [], 0, len(body)
    while i < n:
        while i < n and body[i].isspace(): i += 1
        if i >= n: break
        start = i
        depth_paren = 0
        while i < n:
            c = body[i]
            if c in ('"', "'"):
                j = i + 1
                while j < n and body[j] != c:
                    j += 2 if body[j] == '\\' else 1
                i = j + 1; continue
            if c == '(': depth_paren += 1
            elif c == ')': depth_paren -= 1
            elif c == ';' and depth_paren == 0:
                i += 1; break
            elif c == '{':
                j = match_brace(body, i)
                i = n if j == -1 else j + 1; break          # unbalanced brace: consume the rest, never loop
            i += 1
        text = body[start:i].strip()
        if not text: continue
        members.append(classify_member(text))
    return members

_TYPE_NORM = {'uint': 'uint256', 'int': 'int256', 'byte': 'bytes1', 'address payable': 'address'}

def norm_type(t: str) -> str:
    t = t.strip()
    t = re.sub(r'\b(memory|calldata|storage|payable|indexed)\b', '', t).strip()
    t = re.sub(r'\s+', ' ', t)
    base = re.sub(r'\[.*$', '', t); arr = t[len(base):].replace(' ', '')
    base = _TYPE_NORM.get(base, base)
    if not re.match(r'^(u?int\d*|bytes\d*|address|bool|string)$', base):
        base = '?'          # struct / contract / enum: matched loosely
    return base + arr

def split_params(p: str):
    parts, depth, cur = [], 0, ''
    for c in p:
        if c == '(': depth += 1
        if c == ')': depth -= 1
        if c == ',' and depth == 0: parts.append(cur); cur = ''
        else: cur += c
    if cur.strip(): parts.append(cur)
    out = []
    for prm in parts:
        prm = prm.strip()
        if not prm: continue
        toks = prm.split()
        # type is everything except a trailing identifier that is not a keyword
        if len(toks) >= 2 and toks[-1] not in ('memory', 'calldata', 'storage', 'payable', 'indexed'):
            typ = ' '.join(toks[:-1])
        else:
            typ = prm
        out.append(norm_type(typ))
    return out

def classify_member(text: str):
    head = text.split('{', 1)[0]
    m = re.match(r'(function|constructor|modifier|event|struct|enum|using|fallback|receive|error)\b', text)
    kind = m.group(1) if m else 'var'
    name, params = '', []
    if kind == 'function':
        fm = re.match(r'function\s*([\w$]*)\s*\(', text)
        name = fm.group(1) if fm else ''
        if name == '': kind = 'fallback'
    elif kind in ('fallback', 'receive'):
        name = kind
    elif kind in ('modifier', 'event', 'struct', 'enum', 'error'):
        nm = re.match(r'\w+\s+([\w$]+)', text); name = nm.group(1) if nm else ''
    elif kind == 'var':
        # state variable: `type [visibility...] name [= ...];`
        decl = re.split(r'(?<![=<>!])=(?![=>])', text, 1)[0].rstrip(';')   # ignore '=>' in mappings
        nm = re.findall(r'[\w$]+', decl)
        name = nm[-1] if nm else ''
        params = ['public'] if re.search(r'\bpublic\b', decl) else []
    if kind in ('function', 'fallback', 'receive', 'modifier', 'event', 'constructor'):
        pm = re.search(r'\(', head)
        if pm:
            # params = first balanced paren group
            depth, j = 0, pm.start()
            while j < len(head):
                if head[j] == '(': depth += 1
                elif head[j] == ')':
                    depth -= 1
                    if depth == 0: break
                j += 1
            params = split_params(head[pm.start() + 1:j])
    return {'kind': kind, 'name': name, 'params': params, 'text': text}

def dedent(text: str, indent='    ') -> str:
    lines = text.splitlines()
    body = [l for l in lines[1:] if l.strip()]
    if body:
        common = min(len(l) - len(l.lstrip()) for l in body)
        lines = [lines[0]] + [l[common:] if l.strip() else '' for l in lines[1:]]
    return '\n'.join(indent + l if l.strip() else '' for l in lines)

def linearize(units_by_name: dict, name: str, seen=None):
    """Most-derived first, bases right-to-left (approximation of C3)."""
    seen = seen if seen is not None else set()
    if name in seen or name not in units_by_name: return []
    seen.add(name)
    order = [name]
    for b in reversed(units_by_name[name]['bases']):
        order += linearize(units_by_name, b, seen)
    return order

def pick_main(units, header_names: set):
    contracts = [u for u in units if u['kind'] == 'contract']
    if not contracts: return None
    by_name = {u['name']: u for u in units}
    best, best_score = None, -1
    for u in contracts:
        names = set()
        for cn in linearize(by_name, u['name']):
            for mem in by_name[cn]['members']:
                if mem['kind'] == 'function' or (mem['kind'] == 'var' and mem['params'] == ['public']):
                    names.add(mem['name'])
        score = len(names & header_names)
        if score >= best_score:                        # ties -> last in file
            best, best_score = u, score
    return best

def find_function(order, by_name, name, types):
    """Most-derived definition of function `name` whose params best match `types`."""
    candidates = []
    for depth, cn in enumerate(order):
        for mem in by_name[cn]['members']:
            if mem['kind'] == 'function' and mem['name'] == name:
                candidates.append((depth, mem))
    if not candidates: return None
    def score(c):
        depth, mem = c
        if len(mem['params']) != len(types): return (2, depth)
        mism = sum(1 for a, b in zip(mem['params'], types) if a != '?' and a != b)
        return (0 if mism == 0 else 1, depth)
    candidates.sort(key=score)
    d, mem = candidates[0]
    return mem if len(mem['params']) == len(types) else None

# ----------------------------------------------------------------------------- prompt builders (shared with decompile.py)
def function_input(header: str, skeleton: str, fn_body: str, helpers: list) -> str:
    inp = header + '\n\n// ---- Declarations reconstructed so far ----\n' + skeleton + \
          '\n// ---- TAC of the function to decompile ----\n' + compress_tac(fn_body)
    if helpers:
        inp += '\n\n// ---- Private helpers called by this function ----\n' + '\n'.join(helpers)
    return inp

def chunk_input(header: str, skeleton: str, items: list) -> str:
    """items: [{'sig', 'body', 'helpers'}]. One prompt covering several functions, so the model
    writes them together and cannot contradict itself between them. Helpers are deduped."""
    parts = [header, '\n// ---- Declarations reconstructed so far ----\n' + skeleton,
             f'\n// ---- TAC of the {len(items)} function(s) to decompile ----']
    seen_help, helps = set(), []
    for it in items:
        parts.append(compress_tac(it['body']))
        for h in it['helpers']:
            k = h[:80]
            if k not in seen_help: seen_help.add(k); helps.append(h)
    if helps:
        parts.append('\n// ---- Private helpers called by these functions ----')
        parts += helps
    return '\n'.join(parts)

_HELPERS_HDR = '// ---- Private helpers called by th'


def trim_prompt(text: str, over: int, ntok) -> str:
    """Shrink a prompt by `over` tokens, cheapest context first.

    Records were previously DROPPED whole when prompt+completion exceeded the cap, losing about
    9% of them -- systematically the largest functions, i.e. the hard cases we then tested on.
    Measurement showed why that was the wrong remedy: in an over-length record the prompt is 92%
    of the length and the answer is only 289 tokens at the median. The answers already fit; the
    INPUT is what overflows.

    Trimming the prompt is safe in a way truncating a target never is. A clipped completion
    teaches the model to stop early, which corrupts the label; a clipped prompt just gives the
    model less context to work from. So we cut, in order:
      1. the private-helpers block, which is supplementary by construction (median 4,576 tokens)
      2. the tail of the function's own TAC, as a last resort before giving up

    Returns the trimmed prompt, or None if even that cannot get under the cap.
    """
    i = text.find(_HELPERS_HDR)
    if i != -1:
        cut = text[:i].rstrip() + '\n// ---- (private helpers omitted: prompt budget) ----\n'
        if ntok(text) - ntok(cut) >= over:
            return cut
        text, over = cut, over - (ntok(text) - ntok(cut))
    # still over: drop TAC lines from the end, which is where the least-reachable code sits
    lines = text.split('\n')
    lo, hi = 0, len(lines)
    while lo < hi:                      # binary search the longest prefix that fits
        mid = (lo + hi + 1) // 2
        if ntok('\n'.join(lines[:mid])) <= ntok(text) - over: lo = mid
        else: hi = mid - 1
    if lo < len(lines) * 0.4:
        return None                     # more than 60% of the prompt would go; not worth keeping
    return '\n'.join(lines[:lo]) + '\n// ---- (TAC truncated: prompt budget) ----'


def skeleton_input(header: str, getter_tacs: list, tac_context: str = '') -> str:
    getter_text = '\n'.join(getter_tacs)
    if len(getter_text) > 16000:
        getter_text = getter_text[:16000] + '\n// ... remaining getters omitted'
    out = header
    if tac_context:
        out += '\n\n' + tac_context
    if getter_text:
        out += '\n\n// ---- TAC of auto-generated getters ----\n' + getter_text
    return out

def fence(sol: str) -> str:
    return '```solidity\n' + sol + ('' if sol.endswith('\n') else '\n') + '```\n'

def unfence(text: str) -> str:
    m = re.search(r'```(?:solidity)?\s*\n(.*?)```', text, re.S)
    return (m.group(1) if m else text).strip('\n') + '\n'

_MAKE_CHUNK = {}          # cid -> builder, so main() can repack with a real tokenizer

# ----------------------------------------------------------------------------- v2 target closure
_IDENT = re.compile(r'\b[A-Za-z_$][\w$]*\b')
MAX_UNIT_CHARS = 4000

def is_internal_fn(m) -> bool:
    return m['kind'] == 'function' and re.search(r'\b(internal|private)\b', m['text'].split('{', 1)[0]) is not None

def internal_closure(seed_texts, internal_fns: dict, exclude: set) -> list:
    """Internal/private functions referenced (transitively) by the seed texts. Order: first-referenced first."""
    out, seen, queue = [], set(exclude), list(seed_texts)
    while queue:
        t = queue.pop(0)
        for ident in _IDENT.findall(t):
            for key, m in internal_fns.items():
                if key[0] == ident and key not in seen:
                    seen.add(key); out.append(m); queue.append(m['text'])
    return out

def unit_closure(seed_texts, units_by_name: dict, lineage: set, already: set) -> list:
    """Units (interfaces, libraries, other contracts) referenced by name in the seed texts, plus their bases."""
    out, seen, queue = [], set(already), list(seed_texts)
    while queue:
        t = queue.pop(0)
        for ident in _IDENT.findall(t):
            u = units_by_name.get(ident)
            if u is None or ident in lineage or ident in seen: continue
            seen.add(ident)
            if len(u['text']) > MAX_UNIT_CHARS: continue        # too big to ask the model for; assembler may inject SafeMath
            out.append(u); queue.append(u['text'])              # bases and nested references follow
    return out

def compose(units, decl_block: str, fns) -> str:
    parts = [u['text'] for u in units]
    if decl_block: parts.append(decl_block)
    parts += [dedent(f['text'], '') for f in fns]
    return '\n\n'.join(p.strip('\n') for p in parts if p.strip()) + '\n'

def pack_chunks(items: list, base_cost: int, budget: int) -> list:
    """Greedily pack consecutive functions into one example while they fit `budget` characters.
    Consecutive order is deliberate: solc lays related functions out together, so neighbours
    usually share state and helpers, which is exactly what we want inside one generation."""
    groups, cur, cost = [], [], base_cost
    for it in items:
        c = len(it['body']) // 2 + len(it['target']) + sum(len(h) for h in it['helpers']) // 2
        if cur and cost + c > budget:
            groups.append(cur); cur, cost = [], base_cost
        cur.append(it); cost += c
    if cur: groups.append(cur)
    return groups

# ----------------------------------------------------------------------------- per-contract
def build_contract(cid: str, tac: str, sol: str, bytecode: str, stats: Counter, chunk_chars: int = 0):
    comp = compiler_line(bytecode)
    header_raw, public, private = parse_tac(tac)
    header = compress_tac(enrich_header(header_raw, comp))
    src = strip_comments(sol)
    pragma = re.search(r'pragma solidity[^;]*;', src)
    pragma = pragma.group(0) if pragma else 'pragma solidity ^0.4.24;'
    units = split_units(src)
    for u in units:
        u['members'] = split_members(u['body'])
    by_name = {u['name']: u for u in units}
    header_names = {p['name'] for p in public.values()}
    main = pick_main(units, header_names)
    if main is None:
        stats['contract_no_main'] += 1; return None
    order = linearize(by_name, main['name'])

    # ---- skeleton target: declarations merged base-first, derived wins on name clash
    decl_kinds = ('var', 'event', 'struct', 'enum', 'modifier', 'using', 'error')
    decls, seen = [], set()
    for cn in reversed(order):
        for mem in by_name[cn]['members']:
            if mem['kind'] in decl_kinds:
                key = (mem['kind'], mem['name'] or mem['text'])
                if key in seen: continue
                seen.add(key); decls.append(mem)
    # keep source order within kind groups: vars/using first, then events, structs/enums, modifiers
    rank = {'using': 0, 'var': 1, 'struct': 2, 'enum': 2, 'event': 3, 'error': 3, 'modifier': 4}
    decls.sort(key=lambda m: rank[m['kind']])
    lineage = set(order)
    internal_fns = {}                                                   # (name, nparams) -> most-derived definition
    for cn in order:
        for mem in by_name[cn]['members']:
            if is_internal_fn(mem):
                internal_fns.setdefault((mem['name'], len(mem['params'])), mem)
    pub_keys = {(mem['name'], len(mem['params'])) for cn in order for mem in by_name[cn]['members']
                if mem['kind'] == 'function' and not is_internal_fn(mem)}
    decl_texts = [m['text'] for m in decls]
    sk_internal = internal_closure([m['text'] for m in decls if m['kind'] == 'modifier'], internal_fns, pub_keys)
    sk_units = unit_closure(decl_texts + [m['text'] for m in sk_internal], by_name, lineage, set())
    contract_block = 'contract ' + main['name'] + ' {\n' + '\n'.join(dedent(m['text']) for m in decls) + \
                     ('\n' + '\n'.join(dedent(m['text']) for m in sk_internal) if sk_internal else '') + '\n}'
    skeleton = pragma + '\n\n' + compose(sk_units, contract_block, [])
    declared_units = {u['name'] for u in sk_units}
    declared_internal = {(m['name'], len(m['params'])) for m in sk_internal}
    support = [u['text'] for u in units if u['name'] not in order]     # every non-lineage unit, for reference only

    public_vars = {m['name'] for cn in order for m in by_name[cn]['members']
                   if m['kind'] == 'var' and m['params'] == ['public']}

    # ---- pair the TAC functions
    fn_pairs, getter_tacs, items = [], [], []
    for sig, p in public.items():
        name, types = p['name'], p['types']
        if name == 'fallback':
            fb = next((m for cn in order for m in by_name[cn]['members'] if m['kind'] in ('fallback', 'receive')), None)
            if fb is None: stats['fn_implicit_fallback'] += 1; continue
            target = fb['text']; stats['fn_matched_fallback'] += 1
        elif name in public_vars and not any(m['kind'] == 'function' and m['name'] == name
                                             for cn in order for m in by_name[cn]['members']):
            getter_tacs.append(summarize_getter(p['body'])); stats['getter'] += 1; continue
        else:
            mem = find_function(order, by_name, name, types)
            if mem is None:
                stats['fn_unmatched'] += 1; continue
            target = mem['text']; stats['fn_matched'] += 1
        helpers = helpers_for(p['body'], private)
        callees = internal_closure([target], internal_fns, pub_keys | declared_internal)
        fn_units = unit_closure([target] + [m['text'] for m in callees], by_name, lineage, declared_units)
        stats['fn_with_callees'] += bool(callees); stats['fn_with_units'] += bool(fn_units)
        items.append({'sig': sig, 'body': p['body'], 'helpers': helpers,
                      'target': target, 'callees': callees, 'units': fn_units})

    def make_chunk(g):
        inp = chunk_input(header, skeleton, g)
        seen_u, units = set(), []
        for it in g:
            for u in it['units']:
                if u['name'] not in seen_u: seen_u.add(u['name']); units.append(u)
        seen_c, fns = set(), []
        for it in g:
            fns.append({'text': it['target']})
            for c in it['callees']:
                k = (c['name'], len(c['params']))
                if k not in seen_c: seen_c.add(k); fns.append(c)
        sigs = [it['sig'] for it in g]
        return {'id': f'{cid}::' + '+'.join(sigs), 'kind': 'function', 'contract': cid,
                'n_functions': len(g), 'sigs': sigs,
                'prompt': [{'role': 'system', 'content': SYS_FUNCTION if len(g) == 1 else SYS_CHUNK},
                           {'role': 'user', 'content': inp}],
                'completion': [{'role': 'assistant', 'content': fence(compose(units, '', fns))}]}
    _MAKE_CHUNK[cid] = make_chunk
    base_cost = len(header) + len(skeleton)
    groups = pack_chunks(items, base_cost, chunk_chars) if chunk_chars else [[it] for it in items]
    for g in groups:
        fn_pairs.append(make_chunk(g))

    sk_inp = skeleton_input(header, getter_tacs)
    sk_pair = {'id': f'{cid}::skeleton', 'kind': 'skeleton', 'contract': cid,
               'prompt': [{'role': 'system', 'content': SYS_SKELETON}, {'role': 'user', 'content': sk_inp}],
               'completion': [{'role': 'assistant', 'content': fence(skeleton)}]}
    stats['skeleton'] += 1
    return {'skeleton': sk_pair, 'functions': fn_pairs, 'support': support, 'main': main['name'],
            'pragma': pragma, 'header': header, 'skeleton_text': skeleton, 'items': items}

# ----------------------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dataset', default='giga700-dataset')
    ap.add_argument('--out', default='data_fn')
    ap.add_argument('--val-frac', type=float, default=0.1)
    ap.add_argument('--seed', type=int, default=42)
    ap.add_argument('--tokenizer-json', default=None, help='path to a HF tokenizer.json for token stats')
    ap.add_argument('--max-tokens', type=int, default=None, help='drop pairs longer than this (approx, prompt+completion)')
    ap.add_argument('--chunk-chars', type=int, default=0, help='pack several functions per example within this char budget (0 = one per example)')
    ap.add_argument('--trim-prompt', action='store_true',
                    help='before discarding an over-length record, shrink its PROMPT: drop the '
                         'private-helpers block, then truncate the TAC tail. Never touches the '
                         'completion -- a clipped target teaches the model to stop early.')
    ap.add_argument('--pin-val', default=None,
                    help='json list of contract ids to use as the validation split verbatim. '
                         'Needed when merging corpora: the shuffle is over the contract list, so '
                         'adding contracts silently moves the dev set and breaks comparability '
                         'with every earlier round.')
    ap.add_argument('--exclude', default=None,
                    help='json list of contract ids to leave out entirely (cross-corpus '
                         'duplicates, or anything that would contaminate the dev set)')
    ap.add_argument('--chunk-tokens', type=int, default=0, help='pack several functions per example, measured with --tokenizer-json (0 = off)')
    a = ap.parse_args()

    ds, out = Path(a.dataset), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    rows = list(csv.DictReader(open(ds / '_index.csv')))
    excluded = set(json.load(open(a.exclude))) if a.exclude else set()
    stats, seen_src, contracts = Counter(), set(), []
    for r in rows:
        # Batch 6 onward name the column 'id'; giga700 and giga300 call it 'global_id'.
        cid = r.get('global_id') or r['id']
        if cid in excluded: stats['contract_excluded'] += 1; continue
        d = ds / 'dataset' / cid
        if r['status'] != 'OK': stats['contract_status_not_ok'] += 1; continue
        if r['proxy'] == 'Y': stats['contract_proxy'] += 1; continue
        sol = (d / 'source.sol').read_text(errors='ignore')
        if len(sol.strip()) < 50: stats['contract_empty_source'] += 1; continue
        h = hashlib.sha256(sol.encode()).hexdigest()
        if h in seen_src: stats['contract_duplicate'] += 1; continue
        seen_src.add(h)
        tac = (d / 'gigahorse.tac').read_text(errors='ignore')
        bc = (d / 'bytecode.txt').read_text(errors='ignore')
        built = build_contract(cid, tac, sol, bc, stats, chunk_chars=a.chunk_chars)
        if built: contracts.append(built); stats['contract_used'] += 1

    # token stats / filtering
    tok = None
    if a.tokenizer_json:
        from tokenizers import Tokenizer
        tok = Tokenizer.from_file(a.tokenizer_json)

    if a.chunk_tokens:
        assert tok is not None, '--chunk-tokens needs --tokenizer-json'
        budget = a.chunk_tokens
        def nt(rec):
            return len(tok.encode(''.join(m['content'] for m in rec['prompt'] + rec['completion'])).ids) + 24
        for c in contracts:
            mk = _MAKE_CHUNK[c['skeleton']['contract']]
            packed, cur = [], []
            for it in c['items']:
                trial = cur + [it]
                if cur and nt(mk(trial)) > budget:
                    packed.append(mk(cur)); cur = [it]
                else:
                    cur = trial
            if cur: packed.append(mk(cur))
            for rec in packed: stats[f"chunks_of_{min(rec['n_functions'], 6)}"] += 1
            c['functions'] = packed
    def ntok(rec):
        txt = ''.join(m['content'] for m in rec['prompt'] + rec['completion'])
        return len(tok.encode(txt).ids) + 16 if tok else len(txt) // 3
    lens = defaultdict(list)
    for c in contracts:
        keep = []
        for rec in [c['skeleton']] + c['functions']:
            n = ntok(rec)
            if a.max_tokens and n > a.max_tokens and a.trim_prompt:
                one = lambda t: (len(tok.encode(t).ids) if tok else len(t) // 3)
                cut = trim_prompt(rec['prompt'][1]['content'], n - a.max_tokens + 16, one)
                if cut is not None:
                    rec['prompt'][1]['content'] = cut
                    n = ntok(rec)
                    if n <= a.max_tokens:
                        stats['trimmed_to_fit_' + rec['kind']] += 1
            if a.max_tokens and n > a.max_tokens:
                stats[f'dropped_over_{a.max_tokens}_' + rec['kind']] += 1; continue
            lens[rec['kind']].append(n); keep.append(rec)
        c['records'] = keep

    # split by contract
    if a.pin_val:
        pinned = set(json.load(open(a.pin_val)))
        val = [c for c in contracts if c['skeleton']['contract'] in pinned]
        train = [c for c in contracts if c['skeleton']['contract'] not in pinned]
        missing = pinned - {c['skeleton']['contract'] for c in val}
        print(f'pinned val: {len(val)} of {len(pinned)} requested'
              + (f'  MISSING {len(missing)}: {sorted(missing)[:5]}' if missing else ''), flush=True)
    else:
        random.Random(a.seed).shuffle(contracts)
        n_val = max(1, int(len(contracts) * a.val_frac))
        val, train = contracts[:n_val], contracts[n_val:]
    def dump(name, cs):
        n = 0
        with open(out / f'{name}.jsonl', 'w') as f:
            for c in cs:
                for rec in c['records']:
                    out_rec = {k: rec[k] for k in ('id', 'kind', 'prompt', 'completion')}
                    if 'n_functions' in rec: out_rec['n_functions'] = rec['n_functions']
                    if 'sigs' in rec: out_rec['sigs'] = rec['sigs']
                    f.write(json.dumps(out_rec) + '\n'); n += 1
        return n
    n_tr, n_va = dump('train', train), dump('val', val)
    json.dump({c['skeleton']['contract']: {'main': c['main'], 'support': c['support']} for c in val},
              open(out / 'val_support.json', 'w'))
    json.dump([c['skeleton']['contract'] for c in val], open(out / 'val_contracts.json', 'w'), indent=0)

    def q(xs):
        xs = sorted(xs); return {k: xs[int(p * (len(xs) - 1))] for k, p in
                                 [('min', 0), ('med', .5), ('p90', .9), ('p99', .99), ('max', 1)]}
    report = {'contracts': {'train': len(train), 'val': len(val)},
              'records': {'train': n_tr, 'val': n_va},
              'counts': dict(stats),
              'tokens': {k: q(v) for k, v in lens.items()},
              'tokenizer': a.tokenizer_json or 'approx chars/3'}
    json.dump(report, open(out / 'report.json', 'w'), indent=2)
    print(json.dumps(report, indent=2))

if __name__ == '__main__':
    main()
