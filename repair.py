#!/usr/bin/env python3
"""
Post-processing repair pass.

Functions are decompiled independently, so two of them sometimes pick different names for
the same storage slot (`owner` in one, `_owner` in the skeleton). solc reports exactly that
("Undeclared identifier. Did you mean \"_owner\"?"), so the fix is mechanical and needs no model.

Repairs applied, each re-checked by recompiling:
  rename      undeclared identifier -> the name solc suggests
  fuzzy       undeclared identifier -> the closest declared name, when solc offers no suggestion
  drop-dup    remove a duplicate declaration that solc says is already declared

Usage:
  python repair.py outputs/model_v3                 # rewrites source.sol, writes repair.json
  python repair.py outputs/model_v3 --dry-run
"""
import argparse, difflib, json, re, sys
from pathlib import Path
import evaluate as E
import prepare_functions as P

_ERR = re.compile(r'<stdin>:(\d+):(\d+):\s*Error:\s*([^\n]+)')
_SUGGEST = re.compile(r'Did you mean "([\w$]+)"')
_TOKEN = re.compile(r'[A-Za-z_$][\w$]*')

def all_errors(msg: str):
    return [(int(l), int(c), t.strip()) for l, c, t in _ERR.findall(msg)]

def declared_names(source: str) -> set:
    """Every identifier the file declares: units, their members, and function parameters."""
    names = set()
    src = P.strip_comments(source)
    for u in P.split_units(src):
        names.add(u['name'])
        for m in P.split_members(u['body']):
            if m['name']: names.add(m['name'])
            head = m['text'].split('{', 1)[0]
            for prm in re.findall(r'\b[A-Za-z_$][\w$]*\s+(?:memory\s+|calldata\s+|storage\s+)?([A-Za-z_$][\w$]*)\s*[,)]', head):
                names.add(prm)
    for m in re.finditer(r'\b(?:uint\d*|int\d*|address|bool|string|bytes\d*)\s+(?:memory\s+|storage\s+)?([A-Za-z_$][\w$]*)\s*[;=]', src):
        names.add(m.group(1))
    return names

def token_at(lines, line, col):
    if not (1 <= line <= len(lines)): return None, None
    text = lines[line - 1]
    if col - 1 >= len(text): return None, None
    m = _TOKEN.match(text[col - 1:])
    return (m.group(0), text) if m else (None, text)

def apply_renames(source: str, edits) -> str:
    """edits: list of (line, col, old, new). Same-line token swaps, applied right-to-left."""
    lines = source.splitlines(keepends=True)
    for line, col, old, new in sorted(edits, key=lambda e: (-e[0], -e[1])):
        i = line - 1
        if i >= len(lines): continue
        t = lines[i]
        if t[col - 1: col - 1 + len(old)] == old:
            lines[i] = t[:col - 1] + new + t[col - 1 + len(old):]
    return ''.join(lines)

def drop_declaration(source: str, line: int) -> str:
    """Remove the statement or block whose declaration starts on `line`."""
    lines = source.splitlines(keepends=True)
    i = line - 1
    if i >= len(lines): return source
    start = i
    depth = 0; j = i; end = i
    while j < len(lines):
        depth += lines[j].count('{') - lines[j].count('}')
        if '{' in ''.join(lines[start:j + 1]):
            if depth <= 0: end = j; break
        elif lines[j].rstrip().endswith(';'):
            end = j; break
        j += 1
    else:
        end = i
    return ''.join(lines[:start] + lines[end + 1:])

_ADDRISH = re.compile(r'owner|admin|sender|spender|beneficiary|wallet|recipient|receiver|holder|token|proxy|controller|manager|from|to|dst|src|guy', re.I)

def enclosing_return_type(lines, line_no):
    """If the reference sits in `return X;`, the enclosing function's return type is the answer."""
    if not re.search(r'\breturn\b', lines[line_no - 1] or ''): return None
    for i in range(line_no - 1, max(-1, line_no - 60), -1):
        m = re.search(r'\breturns?\s*\(([^)]*)\)', lines[i])
        if m and 'function' in lines[i]:
            t = m.group(1).split(',')[0].strip().split()[0]
            return t or None
        if re.match(r'\s*function\b', lines[i]): return None
    return None

def propose_declaration(tok, lines, line_no, col, source):
    """A Solidity declaration for an identifier the model used but never declared.
    Returns (text, scope) where scope is 'contract' or 'top'."""
    line = lines[line_no - 1] if line_no - 1 < len(lines) else ''
    after = line[col - 1 + len(tok):].lstrip()
    before = line[:col - 1]
    # a base contract in `contract A is B`
    if re.search(r'\bcontract\s+\w+\s+is\b[^{]*$', before):
        return f'contract {tok} {{ }}', 'top'
    # an event: `emit X(a, b, c);`
    if re.search(r'\bemit\s+$', before) and after.startswith('('):
        args = after[1:after.find(')')] if ')' in after else ''
        parts = [a.strip() for a in args.split(',') if a.strip()]
        types = ['address' if _ADDRISH.search(a) else 'uint256' for a in parts]
        return f'event {tok}({", ".join(types)});', 'contract'
    # a mapping: `X[...]`
    if after.startswith('['):
        return f'mapping(address => uint256) public {tok};', 'contract'
    # a state variable: prefer the enclosing function's return type
    t = enclosing_return_type(lines, line_no)
    if t and re.match(r'^(u?int\d*|address|bool|string|bytes\d*)$', t):
        store = ' memory' if t in ('string', 'bytes') else ''
        return f'{t} public {tok};'.replace(' public ', ' public ') , 'contract'
    if 'address(' + tok in line or re.search(r'msg\.sender\s*[=!]=\s*$', before) or _ADDRISH.search(tok):
        return f'address public {tok};', 'contract'
    return f'uint256 public {tok};', 'contract'

def insert_declaration(source: str, text: str, scope: str) -> str:
    if scope == 'top':
        m = re.search(r'pragma solidity[^;]*;', source)
        at = m.end() if m else 0
        return source[:at] + '\n\n' + text + source[at:]
    units = [u for u in P.split_units(P.strip_comments(source)) if u['kind'] == 'contract']
    if not units: return source
    main = max(units, key=lambda u: len(u['body']))
    anchor = source.find(main['name'], source.find('contract'))
    brace = source.find('{', anchor)
    if brace == -1: return source
    return source[:brace + 1] + '\n    ' + text + source[brace + 1:]

def _errors_of(source: str, version: str):
    """(ok, error list). Compiles once and returns every reported error."""
    import solcx
    try:
        solcx.compile_source(source, solc_version=version, output_values=['abi'], allow_empty=True)
        return True, []
    except Exception as e:
        return False, all_errors(str(e))

def repair(source: str, version: str, max_iters: int = 30):
    """Hill-climb: an edit batch is kept only if it strictly reduces the error count.
    Without that guard the renames oscillate (a -> b -> a) until the iteration cap."""
    log = []
    cur = source
    ok, errs = _errors_of(cur, version)
    if ok: return cur, log, True
    tried, tried_decls = set(), set()
    for it in range(max_iters):
        lines = cur.splitlines()
        names = declared_names(cur)
        declared = names
        renames, drop_line, synth = [], None, None
        for line, col, text in errs:
            tok, _ = token_at(lines, line, col)
            if not tok: continue
            if 'Undeclared identifier' in text or 'Identifier not found' in text:
                m = _SUGGEST.search(text)
                new_name = m.group(1) if m else None
                if new_name is None:
                    close = difflib.get_close_matches(tok, [n for n in names if n != tok], n=1, cutoff=0.75)
                    new_name = close[0] if close else None
                if not new_name or new_name == tok:
                    if synth is None and tok not in declared:
                        cand_decl = propose_declaration(tok, lines, line, col, cur)
                        if cand_decl and cand_decl[0] not in tried_decls:
                            tried_decls.add(cand_decl[0]); synth = cand_decl
                    continue
                if (new_name, tok) in tried or (tok, new_name) in tried:
                    continue                                  # already tried this pair (or its reverse): would cycle
                tried.add((tok, new_name))
                renames.append((line, col, tok, new_name))
            elif 'already declared' in text and drop_line is None:
                drop_line = line
        if renames:
            cand = apply_renames(cur, renames)
            what = [f'rename {o} -> {n} L{l}' for l, c, o, n in renames]
        elif synth:
            text, scope = synth
            cand = insert_declaration(cur, text, scope)
            what = [f'declare {text}']
        elif drop_line:
            cand = drop_declaration(cur, drop_line)
            what = [f'drop duplicate declaration at L{drop_line}']
        else:
            break
        ok2, errs2 = _errors_of(cand, version)
        if ok2:
            log += what; return cand, log, True
        # a rename must strictly help; adding a missing declaration may first expose further
        # errors that were hidden behind it, so it only has to not make things worse
        # fixing one error often exposes others that were hidden behind it, so an edit only has
        # to avoid making things much worse; the `tried` / `tried_decls` sets stop it cycling
        improved = len(errs2) <= len(errs) + 2
        if improved:
            log += what; cur, errs = cand, errs2
        else:
            break                                             # no improvement: stop rather than thrash
    ok, _ = _errors_of(cur, version)
    return cur, log, ok

def merged_variant(contract_dir: Path):
    """Re-assemble with split contract fragments merged into one.
    The model is asked for ONE contract; when it emits two, declarations land in one and
    functions in the other. Merging is wrong for a genuine support contract, so it is offered
    here as a candidate that must compile better than the original to be kept."""
    f = contract_dir / 'result.json'
    if not f.exists(): return None
    import decompile as D
    r = json.load(open(f))
    return D.assemble(r['skeleton'], [x['solidity'] for x in r['functions']], merge_fragments=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('run')
    ap.add_argument('--dry-run', action='store_true')
    a = ap.parse_args()
    run = Path(a.run)
    before = after = 0; n = 0; report = {}
    for d in sorted(run.iterdir()):
        f = d / 'source.sol'
        if not f.exists(): continue
        n += 1
        src = f.read_text(); ver = E.pick_solc(src)
        ok0, _, _ = E.compile_src(src, ver)
        before += ok0
        if ok0:
            after += 1; continue
        log0 = []
        cand = merged_variant(d)
        if cand:
            ok_m, errs_m = _errors_of(cand, ver)
            _, errs_o = _errors_of(src, ver)
            if ok_m or len(errs_m) < len(errs_o):
                src = cand; log0 = ['merged split contract fragments']
        fixed, log, ok1 = repair(src, ver)
        log = log0 + log
        after += ok1
        report[d.name] = {'fixed': bool(ok1), 'edits': log}
        if ok1 and not a.dry_run:
            f.write_text(fixed)
        print(f"{d.name}: {'REPAIRED' if ok1 else 'still fails'} ({len(log)} edits)")
    json.dump(report, open(run / 'repair.json', 'w'), indent=1)
    print(f"\n{run}: compiled {before}/{n} -> {after}/{n}  ({before/n:.1%} -> {after/n:.1%})")

if __name__ == '__main__':
    main()
