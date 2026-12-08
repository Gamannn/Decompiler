#!/usr/bin/env python3
"""
Model-based repair for the failures string matching cannot reach.

`repair.py` fixes names: rename to a close declared name, synthesize a missing declaration,
drop a duplicate, and a handful of mechanical syntax faults. What it cannot do is reason about
types. The residue after it runs is `Member "X" not found`, `Wrong argument count`,
`Invalid implicit conversion` -- errors that need a model.

This asks a code model to fix the smallest window around each error, and keeps the edit only if
recompiling reduces the error count. Same hill-climb discipline as repair.py, so a bad
suggestion costs nothing.

    # on the GPU box, base code model (no adapter): a general code model is usually better at
    # "fix this compiler error" than an adapter fine-tuned to emit Solidity from TAC
    python llm_repair.py outputs/model_v5_repaired --backend local

    # the fine-tuned model instead
    python llm_repair.py outputs/model_v5_repaired --backend local --adapter adapters/v5

    # any OpenAI-compatible endpoint
    python llm_repair.py outputs/model_v5_repaired --backend openai --url http://host:8000/v1

REPORTING: results from this pass are a DIFFERENT SYSTEM from the fine-tuned model alone.
They belong in their own row of the results table, never merged into the model's own number.
"""
import argparse, json, re, sys
from pathlib import Path

import evaluate as E
import repair as R

WINDOW = 14          # lines of context each side of the error
MAX_ROUNDS = 3       # repair attempts per contract

# The classes this pass exists for: rules cannot reason about types or arity, so these are
# what a model is actually needed for. Attack one of these before falling back to errs[0].
SEMANTIC = re.compile(
    r'Member "|Wrong argument count|not implicitly convertible|Invalid implicit conversion|'
    r'Invalid type for argument|Indexed expression|Type \S+ is not|has to be a struct, enum or contract|'
    r'Operator \S+ not compatible|Return argument type|Different number of arguments')

SYS = ("You repair Solidity that almost compiles. You are given a numbered excerpt of a file and "
       "the exact solc errors it raises. Return the corrected excerpt and nothing else: no prose, "
       "no explanation, no line numbers, no markdown fence. Preserve every line that is already "
       "correct, byte for byte. Make the smallest change that removes the errors. Do not invent "
       "new functionality, do not rename things that are declared elsewhere in the file, and do "
       "not add imports or pragmas.")


def window_of(lines, centre, radius=WINDOW):
    lo = max(0, centre - 1 - radius)
    hi = min(len(lines), centre + radius)
    return lo, hi


def build_prompt(lines, lo, hi, errs, version, target):
    numbered = '\n'.join(f'{i + 1}: {lines[i]}' for i in range(lo, hi))
    listed = '\n'.join(f'  line {l}: {t}' for l, _, t in errs if lo < l <= hi)
    tl, _, ttext = target
    offending = lines[tl - 1] if 0 < tl <= len(lines) else ''
    return [
        {'role': 'system', 'content': SYS},
        {'role': 'user', 'content':
            f'Solidity compiler version {version}.\n\n'
            f'solc reports:\n{listed}\n\n'
            f'Excerpt (lines {lo + 1}-{hi}):\n{numbered}\n\n'
            f'The error to fix is on line {tl}:\n    {offending.strip()}\n'
            f'    -> {ttext}\n\n'
            f'That line (or a declaration it depends on, if it is inside this excerpt) MUST change. '
            f'Returning the excerpt unchanged is not an answer. '
            f'Return lines {lo + 1}-{hi} corrected: exactly {hi - lo} lines.'},
    ]


_FENCE = re.compile(r'^\s*```[a-zA-Z]*\s*\n(.*?)\n\s*```\s*$', re.S)
_NUMBERED = re.compile(r'^\s*\d+:\s?')


def clean(reply: str):
    """Strip a markdown fence and any line numbers the model echoed back."""
    m = _FENCE.match(reply.strip())
    body = m.group(1) if m else reply.strip()
    out = [_NUMBERED.sub('', l) for l in body.splitlines()]
    while out and not out[-1].strip():
        out.pop()
    return out


def splice(lines, lo, hi, new_lines):
    return '\n'.join(lines[:lo] + new_lines + lines[hi:])


def repair_one(src, version, backend, log):
    cur = src
    ok, errs = R._errors_of(cur, version)
    if ok or not errs:
        return cur, False
    for _ in range(MAX_ROUNDS):
        if not errs:
            break          # an iteration can leave a failure solc reports with no parsable location
        lines = cur.splitlines()
        # prefer an error a model can actually reason about; fall back to the first one
        target = next((e for e in errs if SEMANTIC.search(e[2])), errs[0])
        line = target[0]
        if not (1 <= line <= len(lines)):
            break
        lo, hi = window_of(lines, line)
        try:
            reply = backend.generate(build_prompt(lines, lo, hi, errs, version, target),
                                     max_new_tokens=1400)
        except Exception as e:                      # a dead backend must not kill the whole run
            log(f'    backend error: {e}')
            break
        new_lines = clean(reply)
        if not new_lines:
            break
        cand = splice(lines, lo, hi, new_lines)
        if cand == cur:
            log('    model returned the excerpt unchanged')
            break
        ok2, errs2 = R._errors_of(cand, version)
        if ok2:
            return cand, True
        if len(errs2) < len(errs):                  # strictly better, or we stop
            cur, errs = cand, errs2
            log(f'    {len(errs2)} errors left')
        else:
            break
    ok, _ = R._errors_of(cur, version)
    return cur, ok


# ---------------------------------------------------------------------------------------------
# Multi-location repair. repair_one() edits ONE window, so it cannot make a fix that needs two
# coordinated edits -- e.g. a helper using a name that only its caller has (b04_contract_136:
# `_allowance(owner, spender)` uses `value`, a parameter of its caller `_burnFrom`). This stage
# shows the model the whole failing function plus read-only declarations, and lets it rewrite a
# BOUNDED set of units, chosen by rule, never by the model:
#   - the function containing the error (always)
#   - its callers, only when the undeclared name is one of THEIR parameters
#   - an interface, only when the error is `Member "x" not found` on that interface's type
# The reply must contain exactly those units (same names), and the edit is kept under the same
# hill-climb rule as repair_one: it compiles, or strictly reduces the error count.

MULTI_SYS = ("You repair Solidity that almost compiles. You are given the exact solc errors, read-only "
             "declarations from the file, and a few units you may edit. Return ONLY the editable units, "
             "complete, in the order given, in one ```solidity block. Keep every unit's name. Make the "
             "smallest change that removes the error, keep the edited units consistent with each other "
             "(a parameter you add must be passed by every caller shown), and do not invent new "
             "functionality.")

# named functions, the unnamed fallback, constructors, and modifiers (whose parens are optional)
_FN_HEAD = re.compile(r'\b(?:function\s+([A-Za-z_$][\w$]*)\s*\(|(function)\s*\(|(constructor)\s*\(|'
                      r'modifier\s+([A-Za-z_$][\w$]*)\s*[({])')


def _paren_end(s, i):
    depth = 0
    for k in range(i, len(s)):
        if s[k] == '(': depth += 1
        elif s[k] == ')':
            depth -= 1
            if depth == 0: return k
    return -1


def defined_units(src):
    """Functions with bodies and interfaces: [{kind, name, start, end, head}] with src[start:end]
    the full text. String-unaware like the rest of the extractors here, so only used on the file
    the pipeline produced."""
    out = []
    for m in _FN_HEAD.finditer(src):
        name = m.group(1) or m.group(4) or ('()' if m.group(2) else 'constructor')
        if src[m.end() - 1] == '{':                                        # `modifier m {`
            cl = m.end() - 2
        else:
            cl = _paren_end(src, m.end() - 1)
        if cl == -1: continue
        semi, brace = src.find(';', cl), src.find('{', cl)
        if brace == -1 or (semi != -1 and semi < brace): continue          # bodiless
        end = R.P.match_brace(src, brace)
        if end == -1: continue
        start = src.rfind('\n', 0, m.start()) + 1
        out.append({'kind': 'function', 'name': name, 'start': start, 'end': end + 1,
                    'head': src[start:brace].strip()})
    for m in re.finditer(r'\binterface\s+([A-Za-z_$][\w$]*)[^{]*\{', src):
        end = R.P.match_brace(src, m.end() - 1)
        if end != -1:
            out.append({'kind': 'interface', 'name': m.group(1), 'start': src.rfind('\n', 0, m.start()) + 1,
                        'end': end + 1, 'head': m.group(0)})
    return out


def _params(head):
    inner = head[head.find('(') + 1: head.rfind(')')] if '(' in head else ''
    return set(re.findall(r'([A-Za-z_$][\w$]*)\s*(?:,|$)', inner.split(')')[0]))


def edit_scope(src, err, all_errs=None):
    """The units the model may rewrite for this error, or None when the error is not inside a
    function."""
    line, col, text = err
    lines = src.splitlines()
    off = sum(len(l) + 1 for l in lines[:line - 1]) + max(col - 1, 0)
    units = defined_units(src)
    fns = [u for u in units if u['kind'] == 'function']
    here = [u for u in fns if u['start'] <= off < u['end']]
    if not here: return None
    f = min(here, key=lambda u: u['end'] - u['start'])
    scope = [f]
    tok = R.token_at(lines, line, col)[0]
    if tok and 'Undeclared identifier' in text and re.match(r'[A-Za-z_$]', f['name']) and f['name'] != 'constructor':
        call = re.compile(rf'(?<![\w$.]){re.escape(f["name"])}\s*\(')
        for g in fns:
            if g is not f and tok in _params(g['head']) and call.search(src[g['start']:g['end']]):
                scope.append(g)
        scope = scope[:4]
    # the SAME error raised in other functions is one fault written several times: fix it coherently
    for l2, c2, t2 in all_errs or []:
        if t2 == text and (l2, c2) != (line, col):
            off2 = sum(len(l) + 1 for l in lines[:l2 - 1]) + max(c2 - 1, 0)
            g = min((u for u in fns if u['start'] <= off2 < u['end']), key=lambda u: u['end'] - u['start'], default=None)
            if g is not None and g not in scope and len(scope) < 4:
                scope.append(g)
    m = re.search(r'Member "[^"]+" not found or not visible after argument-dependent lookup in (?:contract )?([A-Za-z_$][\w$]*)', text)
    if m:
        scope += [u for u in units if u['kind'] == 'interface' and u['name'] == m.group(1)]
    return sorted(scope, key=lambda u: u['start'])


def context_of(src, scope):
    """Read-only declarations: unit headers, state variables, events, modifiers, structs, and the
    signatures of functions the editable units call."""
    body = ''.join(src[u['start']:u['end']] for u in scope)
    keep = []
    for l in src.splitlines():
        t = l.strip()
        if re.match(r'(contract|library|interface|abstract\s+contract)\s', t):
            keep.append(t if t.endswith('{') else t + ' ...')
        elif re.match(r'(event|modifier|struct|enum|using)\s', t) or (
                l.startswith('    ') and not l.startswith('     ') and t.endswith(';')
                and not t.startswith(('return', 'require', 'emit', 'revert', '_'))):
            keep.append('    ' + t)
    called = set(re.findall(r'(?<![\w$])([A-Za-z_$][\w$]*)\s*\(', body))
    names = {u['name'] for u in scope}
    for u in defined_units(src):
        if u['kind'] == 'function' and u['name'] in called and u['name'] not in names:
            keep.append('    ' + re.sub(r'\s+', ' ', u['head']) + ' { ... }')
    return '\n'.join(dict.fromkeys(keep))


def repair_multi(src, version, backend, log):
    cur = src
    ok, errs = R._errors_of(cur, version)
    if ok or not errs:
        return cur, ok
    for _ in range(MAX_ROUNDS):
        # priority as before, but skip an error no editable unit encloses (a contract-level
        # constant) rather than giving up on the contract
        n = len(cur.splitlines())
        order = [e for e in errs if 'Undeclared identifier' in e[2]] + \
                [e for e in errs if SEMANTIC.search(e[2])] + list(errs)
        target, scope = None, None
        for e in order:
            if 1 <= e[0] <= n:
                scope = edit_scope(cur, e, errs)
                if scope:
                    target = e; break
        if not scope:
            break
        listed = '\n'.join(f'  line {l}: {t}' for l, c, t in errs[:8])
        units = '\n\n'.join(cur[u['start']:u['end']] for u in scope)
        names = [f"{u['kind']} {u['name']}" for u in scope]
        msgs = [{'role': 'system', 'content': MULTI_SYS},
                {'role': 'user', 'content':
                    f'Solidity compiler version {version}.\n\nsolc reports:\n{listed}\n\n'
                    f'The error to fix: line {target[0]}: {cur.splitlines()[target[0] - 1].strip()}\n'
                    f'    -> {target[2]}\n\n'
                    f'Read-only declarations from the same file (do not return these):\n{context_of(cur, scope)}\n\n'
                    f'Editable units ({", ".join(names)}):\n```solidity\n{units}\n```\n\n'
                    f'Return exactly these {len(scope)} units, corrected.'}]
        try:
            reply = backend.generate(msgs, max_new_tokens=2000)
        except Exception as e:
            log(f'    backend error: {e}')
            break
        m = re.search(r'```(?:solidity)?\s*\n(.*?)```', reply, re.S)
        new = m.group(1) if m else reply
        got = defined_units(new)
        if sorted((u['kind'], u['name']) for u in got) != sorted((u['kind'], u['name']) for u in scope):
            log(f'    multi: reply units {[u["name"] for u in got]} != {[u["name"] for u in scope]}')
            break
        cand = cur
        for u in sorted(scope, key=lambda u: -u['start']):            # back to front: spans stay valid
            g = next(x for x in got if (x['kind'], x['name']) == (u['kind'], u['name']))
            indent = re.match(r'\s*', cur[u['start']:u['end']]).group(0)
            text = new[g['start']:g['end']]
            text = indent + text.lstrip() if not text.startswith(indent) else text
            cand = cand[:u['start']] + text + cand[u['end']:]
        if cand == cur:
            log('    multi: unchanged'); break
        ok2, errs2 = R._errors_of(cand, version)
        log(f'    multi [{", ".join(names)}]: {len(errs)} -> {"0 (compiles)" if ok2 else len(errs2)}')
        if ok2:
            return cand, True
        # Clearing the target often UNMASKS errors solc had not reached (b04_contract_136: the
        # missing `value` hid two invalid casts), so an edit that removes the target may raise the
        # count by repair.py's usual +2. Only a fully compiling result is ever written.
        key = lambda e, txt: (e[2], R.token_at(txt.splitlines(), e[0], e[1])[0])
        gone = key(target, cur) not in {key(e, cand) for e in errs2}
        if len(errs2) < len(errs) or (gone and len(errs2) <= len(errs) + 2):
            cur, errs = cand, errs2
        else:
            break
    return cur, R._errors_of(cur, version)[0]


# -------------------------------------------------------------------------------------
# Iterative repair: interleave rule repair and model repair up to MAX_OUTER rounds.
# After model repair (single + multi) makes partial progress, re-run rule repair on
# the changed source — rules may now reach errors that were masked or shaped differently.
# The best candidate is kept across all iterations: a compiling version is never discarded.

MAX_OUTER = 3

def repair_iterative(src, version, backend, log):
    """Run model single -> model multi, then re-run rule repair and repeat.
    The input is already rule-repaired (repair.py ran first), so the first iteration
    skips rules. Returns (best_source, compiled_ok)."""
    best = src
    ok_init, errs_init = R._errors_of(src, version)
    best_errs = len(errs_init) if errs_init else 0
    best_ok = ok_init
    if ok_init:
        return src, True

    cur = src
    for outer in range(MAX_OUTER):
        n_before = len(R._errors_of(cur, version)[1] or [])

        # --- re-run rule repair (skip on first iteration: input is already rule-repaired) ---
        if outer > 0:
            rule_fixed, rule_log, rule_ok = R.repair(cur, version)
            if rule_ok:
                log(f'    iter {outer+1}: rule repair compiled')
                return rule_fixed, True
            ok_r, errs_r = R._errors_of(rule_fixed, version)
            n_after_rules = len(errs_r) if errs_r else 0
            if rule_log:
                log(f'    iter {outer+1}: rule repair {len(rule_log)} edits, {n_after_rules} errors')
            cur = rule_fixed
            n_before = n_after_rules

        # --- model single-window repair ---
        model_out, model_ok = repair_one(cur, version, backend, log)
        if model_ok:
            log(f'    iter {outer+1}: single repair compiled')
            return model_out, True

        # --- model multi-location repair (from rule-repaired state, not single's partial) ---
        multi_out, multi_ok = repair_multi(cur, version, backend, log)
        if multi_ok:
            log(f'    iter {outer+1}: multi repair compiled')
            return multi_out, True

        # track best candidate (lowest error count)
        ok_m, errs_m = R._errors_of(multi_out, version)
        n_after = len(errs_m) if errs_m else 0
        if n_after < best_errs:
            best, best_errs, best_ok = multi_out, n_after, ok_m

        # stop if no progress
        if n_after >= n_before:
            log(f'    iter {outer+1}: no progress ({n_after} errors), stopping')
            break
        log(f'    iter {outer+1}: {n_before} -> {n_after} errors, continuing')
        cur = multi_out

    return best, best_ok


def make_backend(a):
    if a.backend == 'openai':
        import decompile as D
        return D.OpenAIBackend(a.url, model=a.model_name)
    sys.path.insert(0, str(Path(__file__).resolve().parent / 'server'))
    from infer import LocalBackend
    return LocalBackend(a.adapter, a.base, a.load_4bit) if a.adapter else _BaseOnly(a.base)


class _BaseOnly:
    """The base code model with no adapter attached."""

    def __init__(self, base):
        import torch
        from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer
        self.torch = torch
        prequant = getattr(AutoConfig.from_pretrained(base), 'quantization_config', None) is not None
        if not prequant:
            raise SystemExit(f'{base} is not prequantized; pass a bnb-4bit repo or use --adapter')
        self.tok = AutoTokenizer.from_pretrained(base)
        self.model = AutoModelForCausalLM.from_pretrained(
            base, dtype=torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16,
            attn_implementation='sdpa', device_map={'': 0}).eval()

    def generate(self, messages, max_new_tokens=1024):
        ids = self.tok.apply_chat_template(messages, add_generation_prompt=True, tokenize=True,
                                           return_tensors='pt', return_dict=True).to('cuda')
        with self.torch.no_grad():
            out = self.model.generate(**ids, max_new_tokens=max_new_tokens, do_sample=False,
                                      pad_token_id=self.tok.pad_token_id or self.tok.eos_token_id)
        return self.tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('run')
    ap.add_argument('--backend', choices=['local', 'openai'], default='local')
    ap.add_argument('--base', default='unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit')
    ap.add_argument('--adapter', default=None, help='omit to use the base code model')
    ap.add_argument('--url', default='http://localhost:8000/v1')
    ap.add_argument('--model-name', default='local')
    ap.add_argument('--load-4bit', action='store_true')
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--multi', action='store_true',
                    help='after the single-window pass fails, try the multi-location pass')
    ap.add_argument('--skip-single', action='store_true',
                    help='multi pass only: for a run whose single-window pass is already on disk '
                         '(failed attempts are never written, so the file is its starting state)')
    ap.add_argument('--iterative', action='store_true',
                    help='interleave rule and model repair up to 3 outer rounds')
    ap.add_argument('--only', default=None, help='comma-separated contract names')
    a = ap.parse_args()

    run = Path(a.run)
    todo = []
    for d in sorted(run.iterdir()):
        f = d / 'source.sol'
        if not f.exists():
            continue
        src = f.read_text()
        if not E.compile_src(src, E.pick_solc(src))[0]:
            todo.append(d)
    before = sum(1 for d in run.iterdir() if (d / 'source.sol').exists()) - len(todo)
    all_failures = list(todo)                 # keep the true denominator when --limit is used
    if a.only:
        todo = [d for d in todo if d.name in a.only.split(',')]
    todo = todo[:a.limit] if a.limit else todo
    print(f'{before} already compile; attempting {len(todo)} failures', flush=True)

    backend = make_backend(a)
    fixed, report = 0, {}
    for i, d in enumerate(todo, 1):
        f = d / 'source.sol'
        src = f.read_text()
        ver = E.pick_solc(src)
        print(f'[{i}/{len(todo)}] {d.name}', flush=True)
        say = lambda s: print(s, flush=True)
        if a.iterative:
            out, ok = repair_iterative(src, ver, backend, say)
        else:
            out, ok = (src, False) if a.skip_single else repair_one(src, ver, backend, say)
            if not ok and (a.multi or a.skip_single):
                out, ok = repair_multi(src, ver, backend, say)    # from the file, not repair_one's partial
        report[d.name] = ok
        if ok:
            f.write_text(out)
            fixed += 1
            print('    FIXED', flush=True)
    json.dump(report, open(run / 'llm_repair.json', 'w'), indent=1)
    n = before + len(all_failures)
    print(f'\n{run}: {before}/{n} -> {before + fixed}/{n}  '
          f'({before / n:.1%} -> {(before + fixed) / n:.1%})  [model-assisted: separate system]')


if __name__ == '__main__':
    main()
