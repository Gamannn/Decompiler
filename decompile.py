#!/usr/bin/env python3
"""
Phase 5: the decompile driver. Whole contract in, one source.sol out.

    TAC + bytecode
      -> split (program)                       header, public functions, private helpers
      -> stage 1 skeleton (1 model call)       pragma, contract, state vars, events, modifiers
      -> stage 2 functions (N model calls)     one Solidity function each, given the skeleton
      -> assemble (program)                    source.sol
The model never sees the loop. Any backend that maps chat messages -> text works.

Usage (Mac, llama.cpp server running the GGUF):
  python decompile.py --backend openai --url http://127.0.0.1:8080/v1 \
      --contracts data_fn/val_contracts.json --dataset giga700-dataset --out outputs/run1

Usage (oracle: uses the TRUE skeleton / functions instead of a model; validates assembly + solc):
  python decompile.py --backend oracle --contracts data_fn/val_contracts.json --out outputs/oracle

On Colab the notebook calls run_contract() with an Unsloth backend (see colab_inference cell).
"""
import argparse, json, re, sys, time
from pathlib import Path
import prepare_functions as P
import declaration_pass as DP

# ----------------------------------------------------------------------------- backends
class OracleBackend:
    """Answers every prompt with the ground truth. Measures the ceiling of the plumbing, not the model."""
    def __init__(self, truth): self.truth = truth          # {prompt_user_text: completion_text}
    def generate(self, messages, max_new_tokens=1024):
        return self.truth.get(messages[-1]['content'], '```solidity\n// ORACLE MISS\n```')

class OpenAIBackend:
    """Any OpenAI-compatible chat endpoint: llama.cpp server, vLLM, Ollama."""
    def __init__(self, url, model='local', temperature=0.0):
        import requests; self.r = requests; self.url = url.rstrip('/'); self.model = model; self.t = temperature
    def generate(self, messages, max_new_tokens=1024):
        resp = self.r.post(f'{self.url}/chat/completions', json={
            'model': self.model, 'messages': messages, 'temperature': self.t, 'max_tokens': max_new_tokens}, timeout=600)
        resp.raise_for_status()
        return resp.json()['choices'][0]['message']['content']

class UnslothBackend:
    """In-process on the training GPU (Colab)."""
    def __init__(self, model, tokenizer): self.model, self.tok = model, tokenizer
    def generate(self, messages, max_new_tokens=1024):
        import torch
        ids = self.tok.apply_chat_template(messages, add_generation_prompt=True, return_tensors='pt',
                                           tokenize=True, return_dict=True).to('cuda')
        with torch.no_grad():
            out = self.model.generate(**ids, max_new_tokens=max_new_tokens, do_sample=False,
                                      pad_token_id=self.tok.eos_token_id)
        return self.tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True)

# ----------------------------------------------------------------------------- split
_STATE_OPS = re.compile(r'\b(SSTORE|LOG[0-4]|CALL|CALLCODE|DELEGATECALL|STATICCALL|CREATE2?|SELFDESTRUCT)\b')

def looks_like_getter(body: str) -> bool:
    """Read-only and short: candidate auto-generated getter (string getters read storage inside a
    private helper, so no SLOAD is required here). False positives only add context to stage 1."""
    c = P.compress_tac(body)
    return _STATE_OPS.search(c) is None and c.count('\n') <= 90

def is_default_fallback(body: str) -> bool:
    """solc's implicit fallback: nothing but a REVERT. There is no source to recover."""
    c = P.compress_tac(body)
    return c.count('\n') <= 8 and 'REVERT' in c and _STATE_OPS.search(c) is None

def declared_public_vars(skeleton: str) -> set:
    """Names of `public` state variables in the skeleton's MAIN contract.
    Must parse units properly: a v2 skeleton often opens with a library, so naive
    first-brace/last-brace slicing reads the library body instead of the contract."""
    units = [u for u in P.split_units(P.strip_comments(skeleton)) if u['kind'] == 'contract']
    names = set()
    bodies = [u['body'] for u in units] or [P.strip_comments(skeleton)]
    for body in bodies:
        for m in P.split_members(body):
            if m['kind'] == 'var' and m['params'] == ['public']:
                names.add(m['name'])
    return names

# ----------------------------------------------------------------------------- assemble
SAFEMATH = """library SafeMath {
    function mul(uint256 a, uint256 b) internal pure returns (uint256) { if (a == 0) { return 0; } uint256 c = a * b; require(c / a == b); return c; }
    function div(uint256 a, uint256 b) internal pure returns (uint256) { require(b > 0); uint256 c = a / b; return c; }
    function sub(uint256 a, uint256 b) internal pure returns (uint256) { require(b <= a); uint256 c = a - b; return c; }
    function add(uint256 a, uint256 b) internal pure returns (uint256) { uint256 c = a + b; require(c >= a); return c; }
}
"""

_TAC_LINE = re.compile(r'^\s*(v[0-9a-f]+\s*=|block 0x|MSTORE|MLOAD|SLOAD|SSTORE|JUMPI?|CALLDATALOAD|CALLDATASIZE|RETURNPRIVATE|CALLPRIVATE|REVERT\b)', re.M)
_DECL_KINDS = ('function', 'fallback', 'receive', 'constructor', 'modifier', 'event', 'struct', 'enum', 'using', 'error')

def is_plausible(m) -> bool:
    """Reject fragments of a degenerate generation. One stray token inside the contract
    body makes solc reject the entire file, so a member that cannot be valid is dropped."""
    t = m['text'].strip()
    if not t or _TAC_LINE.search(t): return False
    if t.count('{') != t.count('}') or t.count('(') != t.count(')'): return False
    if m['kind'] in _DECL_KINDS:
        return bool(re.match(r'(function|constructor|modifier|event|struct|enum|using|error|fallback|receive)\b', t))
    # state variable: `<type> [visibility...] <name> [= ...];`  needs a type and a name
    if not t.endswith(';'): return False
    head = re.split(r'(?<![=<>!])=(?![=>])', t, 1)[0]
    words = re.findall(r'[A-Za-z_$][\w$]*', head)
    return len(words) >= 2 and not re.match(r'^\s*\d', head)

def _parse_completion(text: str):
    """Split a model completion into (pragma, top-level units, contract decl block members, loose functions)."""
    text = P.strip_comments(text)
    pragma = re.search(r'pragma solidity[^;]*;', text)
    units = P.split_units(text)
    # remove unit spans (from the end so offsets stay valid) to leave loose members
    loose = text
    for u in sorted(units, key=lambda u: u['start'], reverse=True):
        loose = loose[:u['start']] + loose[u['start'] + len(u['text']):]
    loose = re.sub(r'pragma solidity[^;]*;', '', loose)
    members = P.split_members(loose)
    return (pragma.group(0) if pragma else None), units, members

def salvage_truncated(text: str) -> str:
    """A skeleton cut off at the generation cap ends inside its LAST unit, which then has no
    closing brace. split_units() skips an unbalanced unit, so every declaration in it vanished,
    and that unit is usually the deployed contract: its functions were then assembled into a
    contract that declares none of the names they use (16 round-6 and 12 round-8 skeletons on the
    285). Keep the unit up to its last COMPLETE member and close it."""
    text = re.sub(r'^\s*```(?:solidity)?\s*\n', '', text)
    text = re.sub(r'\n```\s*$', '\n', text)
    s = P.strip_comments(text)
    heads = list(P._UNIT.finditer(s))
    if not heads or P.match_brace(s, heads[-1].end() - 1) != -1:
        return text
    h = heads[-1]
    depth, last_ok, i, n = 1, None, h.end(), len(s)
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
            if depth == 1: last_ok = i + 1
        elif c == ';' and depth == 1: last_ok = i + 1
        i += 1
    if last_ok is None:
        return s[:h.start()]                      # nothing complete inside: drop the stub header
    return s[:last_ok] + '\n}\n'

def _decl_weight(u) -> int:
    """State variables and modifiers a contract declares: the names functions will reference."""
    return sum(1 for m in P.split_members(u['body']) if m['kind'] in ('var', 'modifier'))

def pick_main(contracts):
    """The contract the functions are assembled into. Longest body was the rule, but an abstract
    ERC20-style contract (bodiless signatures + events) often out-measures the real one, and then
    every function lands where `owner`, `onlyOwner`, `balances` do not exist. Only override when
    the longest contract declares NO state or modifiers and another one does -- otherwise the old
    choice stands, so contracts that compiled before are untouched."""
    main = max(contracts, key=lambda u: len(u['body']))
    if _decl_weight(main) > 0:
        return main
    bases = {b for u in contracts for b in u.get('bases', [])}
    cands = [u for u in contracts if _decl_weight(u) > 0]
    if not cands:
        return main
    leaves = [u for u in cands if u['name'] not in bases] or cands
    return max(leaves, key=lambda u: (_decl_weight(u), len(u['body'])))

def assemble(skeleton: str, functions: list, support: list = None, merge_fragments: bool = False,
             supplementary_decls: str = '', extra_units: list = None) -> str:
    """skeleton: pragma + [units] + 'contract X { decls [+ internal fns] }'.
    functions: completions, each = [units] + one public function [+ internal callees].
    supplementary_decls: extra declarations from the declaration pass, inserted into the main contract.
    extra_units: interface/contract/library stubs from the declaration pass, hoisted as separate units.
    Units are hoisted and deduped by name; functions deduped by (name, arity), bodied preferred."""
    skeleton = salvage_truncated(skeleton)
    pragma, sk_units, sk_members = _parse_completion(skeleton)
    contracts = [u for u in sk_units if u['kind'] == 'contract']
    if contracts:
        main = pick_main(contracts)
        main['members'] = P.split_members(main['body'])
        main_name, main_bases = main['name'], main['bases']
        decl_members = list(main['members'])
        hoisted = []
        body_text = skeleton
        for u in sk_units:
            if u is main: continue
            # The skeleton describes ONE contract. A second `contract` is normally a fragment of
            # the same one (declarations in one half, functions in the other), so merge it --
            # unless it is used as a type (`Foo(addr)` / `Foo x;`), in which case it is a real
            # support contract and must stay separate. Interfaces and libraries always stay.
            used_as_type = u['kind'] == 'contract' and re.search(
                r'\b' + re.escape(u['name']) + r'\s*(\(|[A-Za-z_$][\w$]*\s*[;=,)])',
                body_text.replace(u['text'], ''))
            if merge_fragments and u['kind'] == 'contract' and not used_as_type and u['name'] not in main_bases:
                decl_members += P.split_members(u['body'])
            else:
                hoisted.append(u)
    else:                                                   # model wrote declarations without a contract wrapper
        main_name, main_bases, decl_members, hoisted = 'Decompiled', [], sk_members, [u for u in sk_units]
    seen_units = {u['name'] for u in hoisted}
    all_pub_vars = set()
    for u in sk_units:
        for m in P.split_members(u['body']):
            if m['kind'] == 'var' and m['params'] == ['public']:
                all_pub_vars.add(m['name'])
    decls, fns, seen_fn, dropped = [], [], {}, []
    pub_var_names = set()
    def _has_body(text):
        """True if the member has a real body (not bodiless `;` or empty `{}`)."""
        s = text.rstrip()
        if s.endswith(';'):
            return False
        m_body = re.search(r'\{([^}]*)\}\s*$', s, re.S)
        return bool(m_body and m_body.group(1).strip())
    def add_fn(m):
        key = (m['name'] or m['kind'], len(m['params']))
        if key in seen_fn:
            # Replace bodiless with bodied: skeleton may declare `function f() ... ;`
            # while a function generation provides the full body
            if not _has_body(seen_fn[key]) and _has_body(m['text']):
                idx = next(i for i, f in enumerate(fns) if f == seen_fn[key])
                fns[idx] = m['text']
                seen_fn[key] = m['text']
            return
        if len(m['params']) == 0 and m['name'] in pub_var_names:
            return                     # solc generates this getter from the public variable already
        seen_fn[key] = m['text']; fns.append(m['text'])
    pub_var_names |= all_pub_vars | {m['name'] for m in decl_members if m['kind'] == 'var' and m['params'] == ['public']}
    for m in decl_members:
        if not is_plausible(m): dropped.append(m['text'][:60]); continue
        if m['kind'] in ('function', 'fallback', 'receive', 'constructor'): add_fn(m)
        else: decls.append(m['text'])
    seen_decl = set(re.sub(r'\s+', ' ', d) for d in decls)
    for comp in functions:
        _, units, members = _parse_completion(comp)
        for u in units:
            if u['name'] not in seen_units:
                seen_units.add(u['name']); hoisted.append(u)
        for m in members:
            if not is_plausible(m): dropped.append(m['text'][:60]); continue
            if m['kind'] in ('function', 'fallback', 'receive', 'constructor'): add_fn(m)
            elif m['kind'] in ('event', 'struct', 'enum', 'modifier', 'using', 'var', 'error'):
                k = re.sub(r'\s+', ' ', m['text'])
                if k not in seen_decl: seen_decl.add(k); decls.append(m['text'])
    if support:                                             # oracle/reference mode: exact original units
        for txt in support:
            for u in P.split_units(txt):
                if u['name'] not in seen_units: seen_units.add(u['name']); hoisted.append(u)
    if extra_units:                                          # interface/contract stubs from declaration pass
        for eu_text in extra_units:
            for u in P.split_units(eu_text):
                if u['name'] not in seen_units:
                    seen_units.add(u['name']); hoisted.append(u)
    # Insert supplementary declarations (from declaration pass) after skeleton decls
    supp_block = ''
    if supplementary_decls:
        supp_lines = [l for l in supplementary_decls.strip().split('\n') if l.strip()]
        if supp_lines:
            supp_block = '\n' + '\n'.join(supp_lines) + '\n'
    body = '\n'.join(P.dedent(d) for d in decls) + supp_block + '\n\n' + '\n'.join(P.dedent(f) for f in fns)
    out = (pragma or 'pragma solidity ^0.4.24;') + '\n\n'
    if re.search(r'\.(add|sub|mul|div)\(', body) and 'SafeMath' not in seen_units:
        hoisted.append({'name': 'SafeMath', 'text': SAFEMATH})
        if 'using SafeMath' not in body: body = '    using SafeMath for uint256;\n' + body
    # bases must precede derived units: stable topological order
    ordered, placed = [], set()
    pending = list(hoisted)
    while pending:
        progressed = False
        for u in list(pending):
            bases = [b for b in u.get('bases', []) if b in seen_units]
            if all(b in placed for b in bases):
                ordered.append(u); placed.add(u['name']); pending.remove(u); progressed = True
        if not progressed:                                   # cycle or unknown base: emit the rest as-is
            ordered += pending; break
    # The main contract is emitted between the units, not after all of them: anything that
    # inherits from it (directly or transitively) must follow it, or solc rejects the file with
    # "Definition of base has to precede definition of derived contract".
    dependents, changed = set(), True
    while changed:
        changed = False
        for u in ordered:
            if u['name'] in dependents: continue
            bs = u.get('bases', [])
            if main_name in bs or any(b in dependents for b in bs):
                dependents.add(u['name']); changed = True
    out += ''.join(u['text'].strip('\n') + '\n\n' for u in ordered if u['name'] not in dependents)
    inh = (' is ' + ', '.join(main_bases)) if main_bases and all(b in seen_units for b in main_bases) else ''
    out += f'contract {main_name}{inh} {{\n{body}\n}}\n\n'
    out += ''.join(u['text'].strip('\n') + '\n\n' for u in ordered if u['name'] in dependents)
    if dropped:
        out += '\n// dropped %d malformed fragment(s) from the model output\n' % len(dropped)
    return out

# ----------------------------------------------------------------------------- driver
def _count_tokens(backend, text: str) -> int:
    tok = getattr(backend, 'tok', None)
    if tok is None: return len(text) // 3
    try: return len(tok(text)['input_ids'])
    except Exception: return len(text) // 3

def run_contract(cid: str, tac: str, bytecode: str, backend, oracle_skeleton: str = None,
                 max_fn_tokens=1024, log=print, chunk_budget: int = 0) -> dict:
    t0 = time.time()
    header_raw, public, private = P.parse_tac(tac)
    header = P.compress_tac(P.enrich_header(header_raw, P.compiler_line(bytecode)))

    # stage 1: skeleton
    getters = [P.summarize_getter(p['body']) for p in public.values()
               if p['name'] != 'fallback' and looks_like_getter(p['body'])]
    if oracle_skeleton is not None:
        skeleton = oracle_skeleton
    else:
        msgs = [{'role': 'system', 'content': P.SYS_SKELETON},
                {'role': 'user', 'content': P.skeleton_input(header, getters)}]
        skeleton = P.unfence(backend.generate(msgs, max_new_tokens=1500))
    pub_vars = declared_public_vars(skeleton)

    # stage 2: functions. With chunk_budget > 0 several consecutive functions go in ONE call, matching
    # how the model was trained: functions written together cannot disagree about names.
    todo = []
    skipped = []
    for sig, p in public.items():
        if p['name'] in pub_vars and looks_like_getter(p['body']):
            skipped.append(sig); continue                        # the skeleton's public var generates it
        if p['name'] == 'fallback' and is_default_fallback(p['body']):
            skipped.append(sig); continue                        # compiler-generated revert, nothing to write
        todo.append({'sig': sig, 'body': p['body'], 'helpers': P.helpers_for(p['body'], private)})

    if chunk_budget:
        groups, cur = [], []
        for it in todo:
            trial = cur + [it]
            if cur and _count_tokens(backend, P.chunk_input(header, skeleton, trial)) + max_fn_tokens > chunk_budget:
                groups.append(cur); cur = [it]
            else:
                cur = trial
        if cur: groups.append(cur)
    else:
        groups = [[it] for it in todo]

    fn_out = []
    for g in groups:
        sigs = [it['sig'] for it in g]
        sys_p = P.SYS_FUNCTION if len(g) == 1 else P.SYS_CHUNK
        msgs = [{'role': 'system', 'content': sys_p},
                {'role': 'user', 'content': P.chunk_input(header, skeleton, g)}]
        budget = max_fn_tokens * max(1, len(g))
        try:
            text = P.unfence(backend.generate(msgs, max_new_tokens=budget))
            ok = True
        except Exception as e:                                   # one bad chunk never kills the contract
            text, ok = f'// decompilation failed for {", ".join(sigs)}: {type(e).__name__}\n', False
        fn_out.append({'sig': '+'.join(sigs), 'sigs': sigs, 'ok': ok, 'solidity': text})
        log(f'  {cid} [{len(g)}] {sigs[0]}{"..." if len(g) > 1 else ""}  {"ok" if ok else "FAILED"}')

    # stage 3: supplementary declaration pass — fill skeleton gaps using generated function evidence
    fn_texts = [f['solidity'] for f in fn_out if f['ok']]
    fn_solidity = [f['solidity'] for f in fn_out]
    supplementary_decls = ''
    decl_outer_units = []
    n_decl_calls = 0
    if fn_texts and oracle_skeleton is None:
        def _assemble_with_decls(decls, units=None):
            return assemble(skeleton, fn_solidity, supplementary_decls=decls, extra_units=units)
        def _compile(src):
            from evaluate import pick_solc as _ps
            import solcx
            ver = _ps(src)
            try:
                solcx.compile_source(src, solc_version=ver, output_values=['abi'], allow_empty=True)
                return True, None, ''
            except Exception as e:
                return False, None, str(e)
        supplementary_decls, decl_outer_units, n_decl_calls = DP.run_declaration_pass(
            skeleton, fn_texts, header, backend, log=log,
            assemble_fn=_assemble_with_decls, compile_fn=_compile)

    source = assemble(skeleton, fn_solidity, supplementary_decls=supplementary_decls,
                      extra_units=decl_outer_units)
    return {'id': cid, 'skeleton': skeleton, 'functions': fn_out, 'getters_skipped': skipped,
            'supplementary_decls': supplementary_decls,
            'n_functions': sum(len(f.get('sigs', [f['sig']])) for f in fn_out),
            'source': source, 'seconds': round(time.time() - t0, 1),
            'n_calls': len(fn_out) + (0 if oracle_skeleton else 1) + n_decl_calls}

def load_oracle(dataset: Path, cids):
    """Build ground-truth answers for every prompt of the given contracts (for --backend oracle)."""
    import csv
    truth, skel = {}, {}
    idx = {r['global_id']: r for r in csv.DictReader(open(dataset / '_index.csv'))}
    for cid in cids:
        d = dataset / 'dataset' / cid
        built = P.build_contract(cid, (d / 'gigahorse.tac').read_text(errors='ignore'),
                                 (d / 'source.sol').read_text(errors='ignore'),
                                 (d / 'bytecode.txt').read_text(errors='ignore'), __import__('collections').Counter())
        if not built: continue
        for rec in [built['skeleton']] + built['functions']:
            truth[rec['prompt'][1]['content']] = rec['completion'][0]['content']
        skel[cid] = built['skeleton_text']
    return truth, skel

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--dataset', default='giga700-dataset')
    ap.add_argument('--contracts', required=True, help='json list of contract ids, or a single id')
    ap.add_argument('--out', required=True)
    ap.add_argument('--backend', choices=['oracle', 'openai'], default='openai')
    ap.add_argument('--url', default='http://127.0.0.1:8080/v1')
    ap.add_argument('--oracle-skeleton', action='store_true', help='use the true declarations, model only writes functions')
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--chunk-budget', type=int, default=0, help='pack functions into one call within this token budget')
    a = ap.parse_args()

    ds, out = Path(a.dataset), Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cids = json.load(open(a.contracts)) if a.contracts.endswith('.json') else [a.contracts]
    cids = cids[:a.limit] if a.limit else cids
    truth, skel = load_oracle(ds, cids) if (a.backend == 'oracle' or a.oracle_skeleton) else ({}, {})
    backend = OracleBackend(truth) if a.backend == 'oracle' else OpenAIBackend(a.url)
    for i, cid in enumerate(cids, 1):
        d = ds / 'dataset' / cid
        if (out / cid / 'source.sol').exists():
            print(f'[{i}/{len(cids)}] {cid} exists, skipping'); continue
        print(f'[{i}/{len(cids)}] {cid}')
        res = run_contract(cid, (d / 'gigahorse.tac').read_text(errors='ignore'),
                           (d / 'bytecode.txt').read_text(errors='ignore'), backend,
                           oracle_skeleton=skel.get(cid) if (a.oracle_skeleton or a.backend == 'oracle') else None,
                           chunk_budget=a.chunk_budget)
        (out / cid).mkdir(exist_ok=True)
        (out / cid / 'source.sol').write_text(res['source'])
        json.dump({k: v for k, v in res.items() if k != 'source'}, open(out / cid / 'result.json', 'w'), indent=1)
    print('done ->', out)

if __name__ == '__main__':
    main()
