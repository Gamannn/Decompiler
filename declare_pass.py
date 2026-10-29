#!/usr/bin/env python3
"""
Declare the names the SKELETON forgot.

Measured on 6 Oct against `outputs/giga300_v6_rep8`: 167 of 170 undeclared-identifier errors are
names used in TWO OR MORE functions, spelled consistently. The functions agree with each other.
What is missing is the DECLARATION -- `balances` (33 contracts), `allowed` (13), `Owner` (11),
`onlyOwner` (8) -- all of which belong to the contract skeleton, which is generated in its own
call BEFORE any function exists and therefore cannot know what the functions will reference.
Chunking functions together cannot reach this: the missing declaration is in no function at all.

`repair.py` already synthesizes declarations and gets the KIND or TYPE wrong in 6 of 8 cases --
it declares a mapping as a function, then solc says "Indexed expression has to be a type, mapping
or array". It guesses from regex context. A model can read `_allowance[account][msg.sender]` and
conclude `mapping(address => mapping(address => uint256))`.

So: one extra model call per contract, showing every undeclared name together with the lines that
USE it, asking only for declarations. Same hill-climb discipline as repair.py and llm_repair.py --
an edit is kept only if recompiling reduces the error count, so a bad answer costs nothing.

    python declare_pass.py outputs/giga300_v6 --backend local
    python declare_pass.py outputs/giga300_v6 --backend openai --url http://host:8000/v1

Run it BEFORE repair.py: it supplies the declarations repair would otherwise guess at.

REPORTING: this is another model-assisted stage, like llm_repair.py. It belongs in its own row,
never merged into the fine-tuned model's own number.
"""
import argparse, json, re, sys
from pathlib import Path

import evaluate as E
import repair as R

MAX_USES = 6          # usage lines shown per name; enough to infer a type, short enough to stay cheap
MAX_NAMES = 12        # names per call; beyond this the prompt stops being about declarations

SYS = ("You write Solidity declarations. You are given identifiers that a contract uses but never "
       "declares, each with the lines that use it. For each identifier output exactly one line:\n"
       "    <name> :: <declaration>\n"
       "Infer the type from the usage. Output nothing else: no prose, no explanation, no fence.\n"
       "Guidance:\n"
       "  x[a] indexed once      -> mapping(address => uint256) x;\n"
       "  x[a][b] indexed twice  -> mapping(address => mapping(address => uint256)) x;\n"
       "  X(a, b); as a STATEMENT -> event X(address a, uint256 b);\n"
       "  used after ) in a function header -> modifier X() { _; }\n"
       "  X.member(a, b)         -> library X { function member(uint256 a, uint256 b) internal "
       "pure returns (uint256) { return a; } }\n"
       "  X(addr).member(...)    -> interface X { function member() external; }\n"
       "  otherwise a state variable of the type the usage implies.\n"
       "Declare ONLY the names listed. Never redeclare anything the file already has.")


def undeclared(src, version):
    """[(name, [usage lines])] for every undeclared-identifier error solc reports."""
    ok, errs = R._errors_of(src, version)
    if ok:
        return []
    lines = src.splitlines()
    names = []
    for (ln, col, text) in errs:
        if 'Undeclared identifier' not in text and 'Identifier not found' not in text:
            continue
        tok, _ = R.token_at(lines, ln, col)
        if tok and tok not in [n for n, _ in names]:
            names.append((tok, ln))
    out = []
    for tok, _ in names:
        pat = re.compile(rf'(?<![\w$]){re.escape(tok)}(?![\w$])')
        uses = [l.strip() for l in lines if pat.search(l)]
        out.append((tok, uses[:MAX_USES]))
    return out[:MAX_NAMES]


def build_prompt(items, version):
    body = []
    for tok, uses in items:
        body.append(f'  {tok}')
        for u in uses:
            body.append(f'      used: {u[:160]}')
    return [
        {'role': 'system', 'content': SYS},
        {'role': 'user', 'content':
            f'Solidity compiler version {version}.\n\n'
            f'These identifiers are used but never declared:\n\n' + '\n'.join(body) +
            f'\n\nOutput exactly {len(items)} line(s), one per identifier, '
            f'in the form `<name> :: <declaration>`.'},
    ]


_LINE = re.compile(r'^\s*([A-Za-z_$][\w$]*)\s*::\s*(.+?)\s*$')


def parse(reply, wanted):
    """{name: declaration} for the names we asked about, ignoring anything else the model says."""
    out = {}
    for raw in reply.splitlines():
        raw = raw.strip().strip('`')
        m = _LINE.match(raw)
        if not m:
            continue
        name, decl = m.group(1), m.group(2)
        if name in wanted and name not in out and decl:
            if not decl.rstrip().endswith(('}', ';')):
                decl = decl.rstrip() + ';'
            out[name] = decl
    return out


def scope_of(decl):
    """A library/interface/contract is a top-level unit; everything else lives in the contract."""
    return 'top' if re.match(r'\s*(library|interface|contract|struct|enum)\b', decl) else 'contract'


def apply_decls(src, decls, first_line):
    cur = src
    for name, decl in decls.items():
        try:
            cur = R.insert_declaration(cur, decl, scope_of(decl), first_line.get(name))
        except Exception:
            continue
    return cur


def declare_one(src, version, backend, log):
    items = undeclared(src, version)
    if not items:
        return src, False
    ok, errs = R._errors_of(src, version)
    lines = src.splitlines()
    first_line = {}
    for tok, _ in items:
        pat = re.compile(rf'(?<![\w$]){re.escape(tok)}(?![\w$])')
        first_line[tok] = next((i + 1 for i, l in enumerate(lines) if pat.search(l)), None)
    try:
        reply = backend.generate(build_prompt(items, version), max_new_tokens=900)
    except Exception as e:
        log(f'    backend error: {e}')
        return src, False
    decls = parse(reply, {t for t, _ in items})
    if not decls:
        log('    model returned no usable declaration')
        return src, False

    cand = apply_decls(src, decls, first_line)
    ok2, errs2 = R._errors_of(cand, version)
    if ok2:
        log(f'    all {len(decls)} declarations accepted')
        return cand, True
    if len(errs2) < len(errs):
        log(f'    {len(errs)} -> {len(errs2)} errors with {len(decls)} declarations')
        return cand, False

    # All together made it worse. Keep only the declarations that help on their own -- one bad
    # type guess should not discard the rest.
    cur, base = src, len(errs)
    kept = 0
    for name, decl in decls.items():
        trial = apply_decls(cur, {name: decl}, first_line)
        okx, ex = R._errors_of(trial, version)
        if okx:
            log(f'    kept {name} (compiles)')
            return trial, True
        if len(ex) < base:
            cur, base, kept = trial, len(ex), kept + 1
    if kept:
        log(f'    kept {kept} of {len(decls)} declarations, {len(errs)} -> {base} errors')
    return cur, False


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
    all_failures = list(todo)
    todo = todo[:a.limit] if a.limit else todo
    print(f'{before} already compile; attempting {len(todo)} failures', flush=True)

    import llm_repair as L
    backend = L.make_backend(a)
    fixed, improved, report = 0, 0, {}
    for i, d in enumerate(todo, 1):
        f = d / 'source.sol'
        src = f.read_text()
        ver = E.pick_solc(src)
        print(f'[{i}/{len(todo)}] {d.name}', flush=True)
        out, ok = declare_one(src, ver, backend, lambda s: print(s, flush=True))
        report[d.name] = ok
        # Keep a strict improvement even when it does not compile: repair.py runs next and
        # starts from whatever is on disk. Discarding partial progress is the bug that cost
        # this project a whole repair stage once already.
        if out != src:
            f.write_text(out)
            if ok:
                fixed += 1
                print('    FIXED', flush=True)
            else:
                improved += 1
    json.dump(report, open(run / 'declare_pass.json', 'w'), indent=1)
    n = before + len(all_failures)
    print(f'\n{run}: {before}/{n} -> {before + fixed}/{n}  '
          f'({before / n:.1%} -> {(before + fixed) / n:.1%}); '
          f'{improved} more improved but still failing  [model-assisted: separate system]')


if __name__ == '__main__':
    main()
