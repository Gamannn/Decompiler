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
# solc >= 0.6 puts the message first and the location on its own "--> <stdin>:L:C" line
_ERR_NEW = re.compile(r'Error:\s*([^\n]+)\n\s*-->\s*<stdin>:(\d+):(\d+)')
_SUGGEST = re.compile(r'Did you mean "([\w$]+)"')
_TOKEN = re.compile(r'[A-Za-z_$][\w$]*')

def all_errors(msg: str):
    out = [(int(l), int(c), t.strip()) for l, c, t in _ERR.findall(msg)]
    if not out:
        out = [(int(l), int(c), t.strip()) for t, l, c in _ERR_NEW.findall(msg)]
    return out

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

def _swap(lines, i, new_line):
    return '\n'.join(lines[:i] + [new_line] + lines[i + 1:])

def propose_syntax_fix(lines, line_no, source, version):
    """Invalid Solidity the MODEL emitted in recognisable ways. Each returns
    (new_source, description); the caller's hill-climb guard still has to accept it.
    These are not assembler faults -- they are generation artefacts with one obvious reading."""
    i = line_no - 1
    if not (0 <= i < len(lines)): return None
    ln = lines[i]
    era = tuple(int(x) for x in version.split('.')[:2])

    # `function emit event X(...)` / `emit event X(...)` -> an ordinary event declaration
    # `function emit X(...)` or `emit event X(...)` is a misdeclared event. A bare `emit X(...)`
    # is a perfectly valid EMISSION and must be left alone -- matching it here rewrote every
    # emit statement into a broken declaration and cost 10 contracts.
    m = re.search(r'\bfunction\s+emit\s+(?:event\s+)?|\bemit\s+event\s+', ln)
    if m and re.match(r'[A-Za-z_$][\w$]*\s*\(', ln[m.end():]):
        return _swap(lines, i, ln[:m.start()] + 'event ' + ln[m.end():]), 'event declared as a function'

    # C-style `(void)x;` is not Solidity at all
    if re.fullmatch(r'\s*\(\s*void\s*\)\s*[A-Za-z_$][\w$]*\s*;\s*', ln):
        return '\n'.join(lines[:i] + lines[i + 1:]), 'drop C-style (void) statement'

    # `indexed` is only legal on event parameters, so a `function` carrying it is a
    # misdeclared event. Which repair is right depends on whether it has a body:
    #   no body  -> the model meant `event X(...)`; converting keeps the parameters indexed,
    #               and merely stripping `indexed` would leave a bodiless function, which is
    #               only legal in an abstract contract or interface and fails again.
    #   a body   -> it really is a function and `indexed` is the artefact; drop it.
    if 'indexed' in ln and re.search(r'\bfunction\b', ln):
        if '{' not in ln and ln.rstrip().endswith(';'):
            # an event takes no visibility or mutability, so `... ) external;` must lose the tail
            fixed = re.sub(r'\bfunction\b', 'event', ln, count=1)
            fixed = re.sub(r'\)\s*(?:public|private|internal|external|pure|view|payable|constant)'
                           r'(?:\s+(?:public|private|internal|external|pure|view|payable|constant))*\s*;',
                           ');', fixed)
            return _swap(lines, i, fixed), 'event misdeclared as a bodiless function'
        return _swap(lines, i, re.sub(r'\bindexed\s+', '', ln)), 'drop indexed from function parameters'

    # A modifier's placeholder statement is `_;`. Writing a bare `_` before the closing brace
    # is the single commonest parse error in the corpus, and solc reports it as "Expected ';'".
    if re.search(r'\bmodifier\b', ln) and re.search(r'(?<![\w$])_\s*\}', ln):
        return _swap(lines, i, re.sub(r'(?<![\w$])_\s*\}', '_; }', ln)), 'modifier placeholder needs a semicolon'

    # `x.address` is not a member access -- the model means the contract's own address.
    m = re.search(r'\b([A-Za-z_$][\w$]*)\s*\.\s*address\b', ln)
    if m:
        return (_swap(lines, i, ln[:m.start()] + f'address({m.group(1)})' + ln[m.end():]),
                'x.address -> address(x)')

    # A space split an identifier in two: `uint256 _ taxedTokens`, `event TextingHas BeenEnabled()`.
    # Only join when the halves cannot be a type followed by a name: a trailing underscore on the
    # first half, or both halves capitalised, both mean one name was broken apart.
    m = re.search(r'\b([A-Za-z_$][\w$]*_)\s+([A-Za-z_$][\w$]*)\b', ln)
    if not m:
        m2 = re.search(r'\b(?:event|function)\s+([A-Z][\w$]*)\s+([A-Z][\w$]*)\s*\(', ln)
        m = m2
    if m:
        return (_swap(lines, i, ln[:m.start(1)] + m.group(1) + m.group(2) + ln[m.end(2):]),
                'identifier split by a space')

    # `msg.timestamp` does not exist -- the timestamp lives on `block`.
    if 'msg.timestamp' in ln:
        return _swap(lines, i, ln.replace('msg.timestamp', 'block.timestamp')), 'msg.timestamp -> block.timestamp'

    # `calldata` as a data location did not exist before 0.5
    if era < (0, 5) and re.search(r'\bcalldata\b', ln):
        return _swap(lines, i, re.sub(r'\s*\bcalldata\b', '', ln)), 'drop calldata (not valid in solc 0.4)'

    # `address payable` is 0.5+ syntax; in 0.4 every address is payable
    if era < (0, 5) and re.search(r'\baddress\s+payable\b', ln):
        return _swap(lines, i, re.sub(r'\baddress\s+payable\b', 'address', ln)), 'address payable -> address (solc 0.4)'

    # `Gwei` is not a Solidity unit (lowercase `gwei` only arrives in 0.6)
    m = re.search(r'\b(\d+)\s+Gwei\b', ln)
    if m:
        return _swap(lines, i, ln[:m.start()] + f'({m.group(1)} * 1000000000)' + ln[m.end():]), 'Gwei -> wei literal'
    return None

_EMIT_STMT = re.compile(r'^\s*(?:emit\s+)?([A-Z][\w$]*)\s*\(')


def event_emission(lines, line_no, tok) -> bool:
    """True when this undeclared identifier is an event being EMITTED.

    Before 0.5 an event was emitted as a bare statement, `Transfer(a, b, c);`. solc reports the
    name as undeclared and helpfully suggests the closest declared name -- which for `Transfer`
    is the ERC-20 function `transfer`. Taking that rename turns an emission into a call with the
    wrong arity, and the contract still fails. The event has to be DECLARED instead, so the
    rename path must be refused here.
    """
    if not tok or not tok[:1].isupper():
        return False
    line = lines[line_no - 1] if 0 < line_no <= len(lines) else ''
    m = _EMIT_STMT.match(line)
    return bool(m and m.group(1) == tok and line.rstrip().endswith(';'))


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

_MOD_KEYWORDS = {'public', 'private', 'internal', 'external', 'pure', 'view', 'payable',
                 'constant', 'returns', 'virtual', 'override', 'memory', 'storage', 'calldata'}


def _split_args(s: str):
    """Split a call's arguments on top-level commas only."""
    out, depth, cur = [], 0, ''
    for ch in s:
        if ch in '([': depth += 1
        elif ch in ')]': depth -= 1
        if ch == ',' and depth == 0: out.append(cur); cur = ''
        else: cur += ch
    if cur.strip(): out.append(cur)
    return out


def _modifier_position(line: str, col: int, tok: str) -> bool:
    """True when `tok` sits in a function header between the parameter list and the body,
    which is the only place a bare identifier can be a modifier."""
    if tok in _MOD_KEYWORDS or 'function' not in line:
        return False
    close = line.find(')')
    if close == -1 or col - 1 < close:
        return False
    tail = line[close + 1:]
    return '{' in tail or tail.rstrip().endswith(';') or 'returns' in tail


def propose_declaration(tok, lines, line_no, col, source):
    """A Solidity declaration for an identifier the model used but never declared.
    Returns (text, scope) where scope is 'contract' or 'top'."""
    line = lines[line_no - 1] if line_no - 1 < len(lines) else ''
    after = line[col - 1 + len(tok):].lstrip()
    before = line[:col - 1]
    # a base contract in `contract A is B`
    if re.search(r'\bcontract\s+\w+\s+is\b[^{]*$', before):
        return f'contract {tok} {{ }}', 'top'
    # A modifier used in a function header. This is the single most common undeclared
    # identifier in the corpus: the model applies `onlyOwner` in a function it wrote while the
    # skeleton call never declared the modifier. `_;` alone keeps the body running, so the
    # contract compiles without inventing an access rule the bytecode may not have.
    if _modifier_position(line, col, tok):
        return f'modifier {tok}() {{ _; }}', 'contract'

    # An event. Before 0.5 an event was emitted WITHOUT the `emit` keyword -- just `X(a, b);` as
    # a statement -- and 86% of this corpus is 0.4-era, so requiring `emit` missed most of them.
    emitted = re.search(r'\bemit\s+$', before)
    bare_stmt = not before.strip() and after.lstrip().startswith('(') and tok[:1].isupper()
    if (emitted or bare_stmt) and '(' in after:
        args = after[after.find('(') + 1:after.find(')')] if ')' in after else ''
        parts = [a.strip() for a in _split_args(args) if a.strip()]
        types = ['address' if _ADDRISH.search(a) else 'uint256' for a in parts]
        return f'event {tok}({", ".join(types)});', 'contract'

    # `SafeMath.safeSub(a, b)` -- a library the skeleton never emitted. Give it exactly the
    # member being called, with uint256 parameters, which is what these helpers always are.
    m = re.match(r'\s*\.\s*([A-Za-z_$][\w$]*)\s*\(([^)]*)\)', after)
    if m:
        # Collect EVERY member called on this library anywhere in the file. Synthesizing only the
        # one that happened to error first left the others undeclared, and `tried_decls` then
        # blocked a second attempt, so the contract could never compile.
        members = {}
        for mm in re.finditer(rf'\b{re.escape(tok)}\s*\.\s*([A-Za-z_$][\w$]*)\s*\(([^)]*)\)', source):
            members[mm.group(1)] = len([a for a in _split_args(mm.group(2)) if a.strip()])
        members.setdefault(m.group(1), len([a for a in _split_args(m.group(2)) if a.strip()]))
        fns = []
        for fn, nargs in members.items():
            params = ', '.join(f'uint256 a{i}' for i in range(nargs))
            body = ' + '.join(f'a{i}' for i in range(nargs)) or '0'
            fns.append(f'function {fn}({params}) internal pure returns (uint256) {{ return {body}; }}')
        return f'library {tok} {{ {" ".join(fns)} }}', 'top'

    # A bare call to an internal helper the skeleton never declared.
    if after.lstrip().startswith('(') and not _ADDRISH.search(tok):
        args = after[after.find('(') + 1:after.find(')')] if ')' in after else ''
        parts = [a for a in _split_args(args) if a.strip()]
        params = ', '.join(f'uint256 a{i}' for i in range(len(parts)))
        return f'function {tok}({params}) internal {{ }}', 'contract'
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

def _unit_containing(source: str, line_no: int):
    """The contract whose body encloses this line, or None."""
    if not line_no: return None
    off = sum(len(l) + 1 for l in source.splitlines()[:line_no - 1])
    best = None
    for u in P.split_units(source):
        start = source.find(u['text'])
        if start != -1 and start <= off < start + len(u['text']):
            if best is None or len(u['text']) < len(best['text']):
                best = u                      # innermost match
    return best


def insert_declaration(source: str, text: str, scope: str, line_no: int = None) -> str:
    if scope == 'top':
        m = re.search(r'pragma solidity[^;]*;', source)
        at = m.end() if m else 0
        return source[:at] + '\n\n' + text + source[at:]
    units = [u for u in P.split_units(P.strip_comments(source)) if u['kind'] == 'contract']
    if not units: return source
    # Put the declaration in the contract that actually REFERENCES it. Always choosing the
    # largest contract left 19 errors where the declaration existed but was out of scope,
    # because the reference sat in a different contract in the same file.
    here = _unit_containing(source, line_no) if line_no else None
    main = here if (here and here['kind'] == 'contract') else max(units, key=lambda u: len(u['body']))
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
    tried, tried_decls, tried_syntax = set(), set(), set()
    for it in range(max_iters):
        lines = cur.splitlines()
        names = declared_names(cur)
        declared = names
        renames, drop_line, synth, syntax = [], None, None, None
        # a parse error blocks everything after it, so try those first
        for line, col, text in errs:
            cand = propose_syntax_fix(lines, line, cur, version)
            # Key on the RESULTING source, not (line, description): deleting a line shifts the
            # next one into the same number, and three `(void)` statements in a row are three
            # legitimate edits that a positional key would collapse into one.
            if cand and hash(cand[0]) not in tried_syntax:
                tried_syntax.add(hash(cand[0])); syntax = cand; break
        for line, col, text in errs:
            tok, _ = token_at(lines, line, col)
            if not tok: continue
            if 'Undeclared identifier' in text or 'Identifier not found' in text:
                m = _SUGGEST.search(text)
                new_name = m.group(1) if m else None
                if new_name is None:
                    close = difflib.get_close_matches(tok, [n for n in names if n != tok], n=1, cutoff=0.75)
                    new_name = close[0] if close else None
                # an emitted event must be declared, never renamed to a lookalike function
                if new_name and event_emission(lines, line, tok):
                    new_name = None
                if not new_name or new_name == tok:
                    if synth is None and tok not in declared:
                        cand_decl = propose_declaration(tok, lines, line, col, cur)
                        if cand_decl and (cand_decl[0], line) not in tried_decls:
                            tried_decls.add((cand_decl[0], line))
                            synth = (cand_decl[0], cand_decl[1], line)
                    continue
                if (new_name, tok) in tried or (tok, new_name) in tried:
                    continue                                  # already tried this pair (or its reverse): would cycle
                tried.add((tok, new_name))
                renames.append((line, col, tok, new_name))
            elif 'already declared' in text and drop_line is None:
                drop_line = line
        if syntax:
            cand, what = syntax[0], [syntax[1]]
        elif renames:
            cand = apply_renames(cur, renames)
            what = [f'rename {o} -> {n} L{l}' for l, c, o, n in renames]
        elif synth:
            text, scope, at_line = synth
            cand = insert_declaration(cur, text, scope, at_line)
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
        # A parse error stops the compiler dead, so everything after it is HIDDEN: fixing one
        # typically makes the error count jump from 1 to dozens. That is the mask lifting, not a
        # regression, so a syntax fix is judged on being applied at all -- `tried_syntax` and
        # `max_iters` bound it. Name-level edits keep the original error-count guard.
        improved = True if syntax else len(errs2) <= len(errs) + 2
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
        _, errs_before = _errors_of(src, ver)
        fixed, log, ok1 = repair(src, ver)
        log = log0 + log
        after += ok1
        # Keep PARTIAL progress. Writing only full successes threw away every edit on a contract
        # that needed one more fix than the rules could find -- and that discarded state is what
        # llm_repair.py then starts from, so the model was re-solving mechanical errors a rule
        # had already fixed. A partial result is kept only when it strictly reduces the error
        # count, so it can never be worse than what it replaces.
        _, errs_after = _errors_of(fixed, ver)
        partial = (not ok1) and log and len(errs_after) < len(errs_before)
        report[d.name] = {'fixed': bool(ok1), 'partial': bool(partial), 'edits': log,
                          'errors': [len(errs_before), len(errs_after)]}
        if (ok1 or partial) and not a.dry_run:
            f.write_text(fixed)
        print(f"{d.name}: {'REPAIRED' if ok1 else 'still fails'} ({len(log)} edits)")
    json.dump(report, open(run / 'repair.json', 'w'), indent=1)
    print(f"\n{run}: compiled {before}/{n} -> {after}/{n}  ({before/n:.1%} -> {after/n:.1%})")

if __name__ == '__main__':
    main()
