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
    todo = todo[:a.limit] if a.limit else todo
    print(f'{before} already compile; attempting {len(todo)} failures', flush=True)

    backend = make_backend(a)
    fixed, report = 0, {}
    for i, d in enumerate(todo, 1):
        f = d / 'source.sol'
        src = f.read_text()
        ver = E.pick_solc(src)
        print(f'[{i}/{len(todo)}] {d.name}', flush=True)
        out, ok = repair_one(src, ver, backend, lambda s: print(s, flush=True))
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
