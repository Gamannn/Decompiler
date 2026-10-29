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

def names_in_scope(source: str, line_no: int) -> set:
    """Lookalike-rename targets visible at `line_no`: units and their members, plus the parameters
    and locals of the ENCLOSING function only. declared_names() also holds every other function's
    parameters, and renaming to one of those (`owner` -> `_owner`, `value` -> `_value`) can only
    produce another undeclared identifier, since a parameter is never in scope elsewhere."""
    names = set()
    src = P.strip_comments(source)
    for u in P.split_units(src):
        names.add(u['name'])
        for m in P.split_members(u['body']):
            if m['name']: names.add(m['name'])
    lines = source.splitlines()[:line_no]
    start = next((k for k in range(len(lines) - 1, -1, -1)
                  if re.search(r'\b(?:function|modifier|constructor)\b', lines[k])), None)
    if start is not None:
        local = '\n'.join(lines[start:])
        names |= set(re.findall(r'\b[A-Za-z_$][\w$]*(?:\[\d*\])*\s+(?:memory\s+|calldata\s+|storage\s+)?([A-Za-z_$][\w$]*)\s*[,);=]', local))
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

    # 0.5 requires `calldata` for an external function's reference-type PARAMETERS (0.6.9 relaxed
    # it). Only the parameter list changes: `returns (string memory)` is correct as written.
    if (0, 5) <= era and tuple(int(x) for x in version.split('.')[:3]) < (0, 6, 9) and re.search(r'\bfunction\b', ln) \
            and re.search(r'\bexternal\b', ln) and 'memory' in ln:
        op = ln.find('(', re.search(r'\bfunction\b', ln).end())
        cl = _match_paren(ln, op) if op != -1 else -1
        if cl != -1 and re.search(r'\bmemory\b', ln[op:cl]):
            fixed = ln[:op] + re.sub(r'\bmemory\b', 'calldata', ln[op:cl]) + ln[cl:]
            return _swap(lines, i, fixed), 'external parameter memory -> calldata (solc 0.5)'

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

def _mask(src: str) -> str:
    """Same length as src, with comments and string literals blanked to spaces (newlines kept), so
    every regex below sees code only and its offsets index the original text."""
    out, i, n = list(src), 0, len(src)
    def blank(a, b):
        for k in range(a, min(b, n)):
            if out[k] != '\n': out[k] = ' '
    while i < n:
        c = src[i]
        if c in ('"', "'"):
            j = i + 1
            while j < n and src[j] != c and src[j] != '\n':
                j += 2 if src[j] == '\\' else 1
            blank(i, j + 1); i = j + 1
        elif src.startswith('//', i):
            j = src.find('\n', i); j = n if j == -1 else j
            blank(i, j); i = j
        elif src.startswith('/*', i):
            j = src.find('*/', i + 2); j = n if j == -1 else j + 2
            blank(i, j); i = j
        else:
            i += 1
    return ''.join(out)

def propose_collision_rename(source: str, line_no: int):
    """fix9a. "Identifier already declared" because a STATE VARIABLE and a FUNCTION of the same contract
    share a name. A real contract cannot hold both, so one is invented; the function carries the code
    and the public selector, so keep it and rename the variable. drop-duplicate deleted the function
    instead (pa_b6x_1014 `getDeposit`, b04_149 `Donated`, b05_060 five getters ...).

    Token-aware, and limited to the contract that declares both: comments and strings are masked;
    a member access `x.N`, any call `N(` and the `function N` declaration are left alone; functions or
    modifiers that declare their own parameter/local `N` (shadowing) are skipped whole.
    A public variable is demoted to internal (its getter would collide with the function); the edit
    says so. Returns (new_source, description) or None."""
    unit = _unit_containing(source, line_no)
    if not unit: return None
    ustart = source.find(unit['text'])
    if ustart == -1: return None
    utext = unit['text']; masked = _mask(utext)
    body0 = masked.find('{') + 1
    # top-level spans of functions / modifiers / constructors / fallback in this contract
    spans, i = [], body0
    for m in re.finditer(r'\b(function|modifier|constructor)\b', masked):
        if m.start() < i: continue
        depth = masked[body0:m.start()].count('{') - masked[body0:m.start()].count('}')
        if depth != 0: continue
        j = m.end()
        while j < len(masked) and masked[j] not in '{;': j += 1
        end = P.match_brace(masked, j) if j < len(masked) and masked[j] == '{' else j
        if end == -1: return None
        spans.append((m.start(), end + 1, masked[m.start():j])); i = end + 1
    # the name: whatever top-level declaration starts on the reported line
    off = sum(len(l) + 1 for l in source.splitlines()[:line_no - 1]) - ustart
    seg = masked[max(off, 0):masked.find('\n', max(off, 0)) if masked.find('\n', max(off, 0)) != -1 else len(masked)]
    fm = re.search(r'\bfunction\s+([A-Za-z_$][\w$]*)\s*\(', seg)
    if fm: name = fm.group(1)
    else:
        decl = re.split(r'(?<![=<>!])=(?![=>])', seg, 1)[0]
        ids = re.findall(r'[A-Za-z_$][\w$]*', decl)
        name = ids[-1] if ids else None
    if not name: return None
    has_fn = any(re.match(rf'function\s+{re.escape(name)}\s*\(', h) for _, _, h in spans)
    # the variable: a top-level `... name [= ...];` outside every function span
    var = None
    for m in re.finditer(rf'(?<![\w$.]){re.escape(name)}(?![\w$])\s*(=(?![=>])|;)', masked):
        p = m.start()
        if p < body0 or any(a <= p < b for a, b, _ in spans): continue
        if masked[body0:p].count('{') - masked[body0:p].count('}') != 0: continue
        st = max(masked.rfind(';', 0, p), masked.rfind('{', 0, p), masked.rfind('}', 0, p)) + 1
        stmt = masked[st:p]
        if re.search(r'\b(function|event|modifier|struct|enum|emit|return)\b', stmt): continue
        var = (st, p); break
    if not (has_fn and var): return None
    taken = declared_names(source)
    new = next(c for c in (name + '_', name + '_v', name + '_var', name + '_v2') if c not in taken)
    # spans that shadow `name` with a parameter or local declaration
    def shadows(text):
        head = text.split('{', 1)[0]
        if re.search(rf'[\w$\]]\s+(?:memory\s+|storage\s+|calldata\s+)?{re.escape(name)}\s*[,)]', head): return True
        return re.search(rf'\b(?:u?int\d*|address(?:\s+payable)?|bool|string|bytes\d*|var|[A-Z][\w$]*(?:\[\])?)\s+(?:memory\s+|storage\s+)?{re.escape(name)}\s*[=;,)]', text.split('{', 1)[1] if '{' in text else '') is not None
    skip = [(a, b) for a, b, _ in spans if shadows(masked[a:b])]
    edits = []
    for m in re.finditer(rf'(?<![\w$]){re.escape(name)}(?![\w$])', masked):
        p, q = m.start(), m.end()
        if any(a <= p < b for a, b in skip): continue
        before = masked[:p].rstrip(); after = masked[q:].lstrip()
        if before.endswith('.'): continue                      # member access: another object's member
        if after.startswith('('): continue                      # a call, or the function's own declaration
        if re.search(r'\b(function|event|modifier|emit)$', before): continue
        edits.append((p, q))
    if not edits: return None
    out = utext
    for p, q in reversed(edits):
        out = out[:p] + new + out[q:]
    desc = f'rename variable {name} -> {new} (collides with function {name})'
    # demote a public variable: its auto-getter `name()` would clash with the kept function
    vst, vp = var
    shift = sum(len(new) - (q - p) for p, q in edits if p < vst)
    vdecl = out[vst + shift: vp + shift + len(new)]
    if re.search(r'\bpublic\b', _mask(vdecl)):
        out = out[:vst + shift] + re.sub(r'\bpublic\b', 'internal', vdecl, 1) + out[vp + shift + len(new):]
        desc += '; public variable getter removed (demoted to internal)'
    return source[:ustart] + out + source[ustart + len(utext):], desc

def _drop_would_delete_function_colliding_with_var(source: str, line_no: int) -> bool:
    """fix9a guard: never delete a function whose clash is with a variable of the same contract."""
    lines = source.splitlines()
    if not (1 <= line_no <= len(lines)): return False
    fm = re.search(r'\bfunction\s+([A-Za-z_$][\w$]*)\s*\(', _mask(lines[line_no - 1]))
    if not fm: return False
    unit = _unit_containing(source, line_no)
    if not unit: return False
    name = re.escape(fm.group(1))
    return re.search(rf'(?<![\w$.]){name}\s*(=(?![=>])|;)', _mask(unit['text'])) is not None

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
    # Locate the unit by its HEADER. A bare find() of the name hit the first mention anywhere
    # (`ERC20 public token;` inside another contract) and inserted into a modifier body.
    hm = re.search(rf'\b(?:contract|library|interface)\s+{re.escape(main["name"])}\b[^{{;]*\{{', source)
    if not hm: return source
    brace = hm.end() - 1
    return source[:brace + 1] + '\n    ' + text + source[brace + 1:]

def propose_scope_fix(tok, line_no, source):
    """`tok` IS declared in this file, but in a sibling unit, not the one that uses it.
    synthesize-on-undeclared skips any name declared_names() already knows, and solc's
    "Did you mean" is then an identity rename, so this class was never repaired (37 round-6 and
    49 round-8 occurrences on the 285, e.g. a modifier in `Ownable` used from a contract that does
    not inherit it, or a constant in the contract used from a library).
    Candidates, cheapest first: inherit the declaring contract; copy the declaration across."""
    here = _unit_containing(source, line_no)
    if here is None:
        return []
    pv = re.search(r'pragma\s+solidity\s*[\^>=<~\s]*(\d+)\.(\d+)', source)
    era = (int(pv.group(1)), int(pv.group(2))) if pv else (0, 4)
    units = P.split_units(P.strip_comments(source))
    owners = []
    for u in units:
        if u['name'] == here['name']:
            continue
        for m in P.split_members(u['body']):
            if m['name'] == tok and m['kind'] in ('var', 'modifier', 'event', 'struct', 'enum', 'function'):
                owners.append((u, m))
    out, stub = [], []
    head = re.search(rf'\b(contract|library|interface)\s+{re.escape(here["name"])}\b([^{{]*)\{{', source)
    for u, m in owners:
        kind_ok = here['kind'] == 'contract' and u['kind'] == 'contract' and u['name'] not in here['bases']
        if kind_ok and head:
            bases = here['bases'] + [u['name']]
            new_head = f'{head.group(1)} {here["name"]} is {", ".join(bases)} {{'
            cand = source[:head.start()] + new_head + source[head.end():]
            # a base must precede its derived contract
            cand = _move_before(cand, u['name'], here['name'])
            out.append((cand, f'inherit {u["name"]} into {here["name"]} for {tok}'))
        # The reverse shape: a STUB contract's member (typically `modifier onlyOwner` calling
        # `isOwner()`) needs a function that only the contract USING the stub defines -- the model
        # split one `Ownable` across two units. Make the user inherit the stub and give the stub a
        # bodiless declaration the user implements. Pre-0.6 only (0.6 needs virtual/override), and
        # only on evidence: the user must reference one of the stub's own members.
        if (m['kind'] == 'function' and here['kind'] == 'contract' and u['kind'] == 'contract'
                and here['name'] not in u['bases'] and u['name'] not in here['bases'] and era < (0, 6)):
            sig = P.dedent(m['text']).split('{', 1)[0].strip()
            stub_names = {x['name'] for x in P.split_members(here['body']) if x['name']}
            uses = any(re.search(rf'(?<![\w$.]){re.escape(n)}(?![\w$])', u['body']) for n in stub_names)
            uh = re.search(rf'\bcontract\s+{re.escape(u["name"])}\b([^{{]*)\{{', source)
            if uses and uh and head and 'private' not in sig and re.match(r'function\s', sig):
                new_uh = f'contract {u["name"]} is {", ".join(u["bases"] + [here["name"]])} {{'
                cand = source[:uh.start()] + new_uh + source[uh.end():]
                h2 = re.search(rf'\bcontract\s+{re.escape(here["name"])}\b[^{{]*\{{', cand)
                cand = cand[:h2.end()] + '\n    ' + sig + ';' + cand[h2.end():]
                cand = _move_before(cand, here['name'], u['name'])
                stub.append((cand, f'inherit {here["name"]} into {u["name"]}, declare {tok} in it'))
        if m['kind'] != 'function':
            text = P.dedent(m['text']).strip()
            if here['kind'] == 'library' and m['kind'] == 'var' and 'constant' not in text:
                continue                                  # libraries hold only constants
            if head:
                at = source.find('{', head.start()) + 1
                out.append((source[:at] + '\n    ' + text + source[at:],
                            f'copy {tok} from {u["name"]} into {here["name"]}'))
    return stub + out                 # the evidenced stub shape first: the loop tries one


def _match_paren(s, i):
    """i points at '('; index of the matching ')', or -1."""
    depth = 0
    for k in range(i, len(s)):
        if s[k] == '(': depth += 1
        elif s[k] == ')':
            depth -= 1
            if depth == 0: return k
    return -1


def propose_external_to_public(tok, source, version):
    """solc says "Undeclared identifier. Did you mean `tok`?" -- suggesting the very name it
    rejected -- when `tok` is an EXTERNAL function called from inside its own contract: external
    functions are not visible internally. Making it public keeps its ABI and makes the internal
    call legal. Interface members must stay external, so only contract members are changed."""
    for m in re.finditer(rf'\bfunction\s+{re.escape(tok)}\s*\(', source):
        u = _unit_containing(source, source.count('\n', 0, m.start()) + 1)
        if u is None or u['kind'] != 'contract':
            continue
        op = m.end() - 1
        cl = _match_paren(source, op)
        if cl == -1:
            continue
        end = min([k for k in (source.find('{', cl), source.find(';', cl)) if k != -1] or [-1])
        if end == -1 or not re.search(r'\bexternal\b', source[cl:end]):
            continue
        params = source[op:cl]
        if tuple(int(x) for x in version.split('.')[:2]) >= (0, 5):
            params = re.sub(r'\bcalldata\b', 'memory', params)
        tail = re.sub(r'\bexternal\b', 'public', source[cl:end], count=1)
        return source[:op] + params + tail + source[end:], f'external {tok} called internally -> public'
    return None


def _move_before(source, base, derived):
    """Move unit `base` to just before unit `derived` when it currently follows it."""
    units = P.split_units(source)
    b = next((u for u in units if u['name'] == base), None)
    d = next((u for u in units if u['name'] == derived), None)
    if not b or not d or b['start'] < d['start']:
        return source
    s = source[:b['start']] + source[b['start'] + len(b['text']):]
    at = s.find(d['text'])
    return s[:at] + b['text'] + '\n\n' + s[at:] if at != -1 else source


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
        renames, drop_line, synth, syntax, scope_fix = [], None, None, None, None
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
                # Declared as a member of a SIBLING unit: that is direct evidence of what the name
                # means, stronger than solc's lookalike suggestion. Taken before renames because a
                # failed rename (`Transfer` -> `transfer`) ends the hill-climb before this is tried.
                if scope_fix is None and tok in declared:
                    for cand_src, desc in propose_scope_fix(tok, line, cur):
                        if hash(cand_src) not in tried_syntax:
                            scope_fix = (cand_src, desc); break
                    if scope_fix:
                        continue
                m = _SUGGEST.search(text)
                new_name = m.group(1) if m else None
                if new_name is None:
                    close = difflib.get_close_matches(tok, [n for n in names_in_scope(cur, line) if n != tok], n=1, cutoff=0.75)
                    new_name = close[0] if close else None
                # an emitted event must be declared, never renamed to a lookalike function
                if new_name and event_emission(lines, line, tok):
                    new_name = None
                if new_name == tok and scope_fix is None:
                    ext = propose_external_to_public(tok, cur, version)
                    if ext and hash(ext[0]) not in tried_syntax:
                        scope_fix = ext
                        continue
                if not new_name or new_name == tok:
                    if synth is None and tok not in declared:
                        cand_decl = propose_declaration(tok, lines, line, col, cur)
                        if cand_decl and (cand_decl[0], line) not in tried_decls:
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
        # Mark a candidate tried only when it is APPLIED. Marking it when merely proposed lost it
        # whenever a higher-priority edit won that iteration: b05_contract_074's `address public
        # owner;` was proposed beside a rename, recorded as tried, and never offered again once
        # `owner` was the last error left.
        elif scope_fix:
            tried_syntax.add(hash(scope_fix[0]))
            cand, what = scope_fix[0], [scope_fix[1]]
        elif renames:
            cand = apply_renames(cur, renames)
            what = [f'rename {o} -> {n} L{l}' for l, c, o, n in renames]
        elif synth:
            text, scope, at_line = synth
            tried_decls.add((text, at_line))
            cand = insert_declaration(cur, text, scope, at_line)
            what = [f'declare {text}']
        elif drop_line and (coll := propose_collision_rename(cur, drop_line)) and hash(coll[0]) not in tried_syntax:
            # fix9a: a variable/function name collision is resolved by renaming the variable, never by
            # deleting the function. No fallback to drop: if the rename is rejected the contract stays failing.
            tried_syntax.add(hash(coll[0]))
            cand, what = coll[0], [coll[1]]
        elif drop_line and _drop_would_delete_function_colliding_with_var(cur, drop_line):
            break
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
        # An external->public edit is certain (solc names the very identifier, and its declaration
        # says `external`) and lifts the name-resolution mask, so it is judged like a syntax fix.
        certain = syntax or (scope_fix and scope_fix[1].startswith('external '))
        improved = True if certain else len(errs2) <= len(errs) + 2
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
        # Repair BOTH the file and its merged-fragments variant and keep the better END state.
        # Choosing on the starting error count let the merge win while it deleted the very
        # sibling contract a scope fix needs (b05_contract_097: merged 1 error -> stuck at 2;
        # unmerged, inheriting the sibling compiles).
        _, errs_before = _errors_of(src, ver)
        fixed, log, ok1 = repair(src, ver)
        cand = None if ok1 else merged_variant(d)
        if cand:
            # Judge the merge on its END state only. solc stops at the first error of some kinds,
            # so a merge that clears the original error and unmasks the next one starts at "1"
            # just like the unmerged file, and a start-count gate never let it be tried.
            if True:
                fixed_m, log_m, ok_m2 = repair(cand, ver)
                n_m = len(_errors_of(fixed_m, ver)[1]); n_o = len(_errors_of(fixed, ver)[1])
                if ok_m2 or (not ok1 and n_m < n_o):
                    fixed, log, ok1 = fixed_m, ['merged split contract fragments'] + log_m, ok_m2
        after += ok1
        # Keep PARTIAL progress. Writing only full successes threw away every edit on a contract
        # that needed one more fix than the rules could find -- and that discarded state is what
        # llm_repair.py then starts from, so the model was re-solving mechanical errors a rule
        # had already fixed. A partial result is kept only when it strictly reduces the error
        # count, so it can never be worse than what it replaces.
        _, errs_after = _errors_of(fixed, ver)
        partial = (not ok1) and log and len(errs_after) < len(errs_before)
        # A scope edit that clears every original error but unmasks an equal number behind it
        # (solc stops early, so "1 -> 1" is often a different error) is still progress, and
        # model repair must start from it rather than re-face the scope error it cannot see.
        # Same for external->public, and the count may RISE: these edits are certain, and the error
        # they clear is one model repair already failed on (an identity "Did you mean X?"), so it
        # must start from the unmasked errors instead. Keyed on (message, token), not line, because
        # an inserted declaration shifts every line below it.
        if (not ok1) and not partial and any(e.startswith(('inherit ', 'copy ', 'external ')) for e in log):
            def key(es, text):
                L = text.splitlines()
                return {(t, token_at(L, l, c)[0]) for l, c, t in es}
            partial = not (key(errs_before, src) & key(errs_after, fixed))
        # A merge deletes whole contracts, so a merged file that still fails is a bad place for model
        # repair to start: on the 285, 17 such partials converted 0 and cost b05_contract_066, whose
        # deleted `ERC20Token` contract had been re-synthesized as an address variable.
        if (not ok1) and log and log[0] == 'merged split contract fragments':
            partial = False
        report[d.name] = {'fixed': bool(ok1), 'partial': bool(partial), 'edits': log,
                          'errors': [len(errs_before), len(errs_after)]}
        if (ok1 or partial) and not a.dry_run:
            f.write_text(fixed)
        print(f"{d.name}: {'REPAIRED' if ok1 else 'still fails'} ({len(log)} edits)")
    json.dump(report, open(run / 'repair.json', 'w'), indent=1)
    print(f"\n{run}: compiled {before}/{n} -> {after}/{n}  ({before/n:.1%} -> {after/n:.1%})")

if __name__ == '__main__':
    main()
