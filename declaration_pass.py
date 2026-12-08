#!/usr/bin/env python3
"""
Supplementary declaration pass: fills skeleton gaps after function generation.

The skeleton is generated before functions, so it cannot predict what identifiers
the functions will reference. This module scans generated function bodies, finds
identifiers the skeleton does not declare, classifies them by usage pattern, and
makes one extra LLM call to infer the missing declarations from actual usage.

Inserted between function generation and assembly in run_contract().
"""
import re
from collections import defaultdict

import prepare_functions as P

# ---- Solidity built-ins and keywords that should never be treated as missing declarations ----
_SOLIDITY_KEYWORDS = frozenset("""
    pragma solidity contract library interface struct enum event modifier function constructor
    fallback receive using is returns return if else for while do break continue throw
    delete new var constant immutable override virtual abstract payable external internal
    public private view pure memory storage calldata indexed anonymous emit revert require
    assert assembly true false this super now selfdestruct suicide block msg tx abi
    gasleft blockhash keccak256 sha256 sha3 ripemd160 ecrecover addmod mulmod
    type bytes32 bytes4 bytes20 bytes1 bytes2 bytes8 bytes16 byte
    uint uint8 uint16 uint32 uint64 uint128 uint256
    int int8 int16 int32 int64 int128 int256
    address bool string bytes wei ether szabo finney gwei
    seconds minutes hours days weeks years
    push pop length transfer send call delegatecall staticcall callcode
    value gas selector encode decode encodePacked encodeWithSelector encodeWithSignature
    data sender origin gasprice number timestamp difficulty gaslimit coinbase
    balance code codehash
""".split())

# Common global functions / type members that are not user declarations
_BUILTINS = frozenset("""
    require assert revert keccak256 sha256 sha3 ripemd160 ecrecover addmod mulmod
    abi gasleft blockhash selfdestruct suicide type address
""".split())

# ERC standard names the model commonly uses that may appear without declaration
# but are NOT skeleton-level — they come from inherited interfaces
_COMMON_INHERITED = frozenset("""
    SafeMath IERC20 IERC721 ERC20 ERC721 Ownable Context ReentrancyGuard
    Pausable AccessControl
""".split())

SYS_DECLARATION_PASS = (
    "You are an EVM decompiler. You are given a partial Solidity contract: the existing skeleton "
    "declarations (state variables, events, modifiers, structs) and the reconstructed function bodies. "
    "Some identifiers used in the function bodies are NOT declared in the skeleton. For each missing "
    "identifier listed below, infer its declaration from how it is used in the function bodies. "
    "Output ONLY the missing Solidity declarations (state variables, mappings, events, modifiers, "
    "structs, enums, interface/contract stubs, or using-for directives), one per identifier. "
    "When an identifier is used as a type cast like `Name(addr)` or as a state variable type "
    "like `Name public varName`, emit a minimal interface or contract stub with the members "
    "actually called on instances of that type. Use the syntax of the stated "
    "compiler version. Do NOT output function bodies. Do NOT redeclare identifiers already in the "
    "skeleton. Output only Solidity."
)


def _extract_declared_names(skeleton: str) -> set:
    """All names declared at contract level in the skeleton: vars, events, modifiers, structs, etc."""
    names = set()
    clean = P.strip_comments(skeleton)
    units = P.split_units(clean)
    # Collect names from unit-level declarations (libraries, interfaces, contracts)
    for u in units:
        names.add(u['name'])
        for m in P.split_members(u['body']):
            names.add(m['name'])
        # Also capture base names
        for b in u.get('bases', []):
            names.add(b)
    # Also capture loose members (skeleton without a contract wrapper)
    for u in units:
        body_removed = clean.replace(u['text'], '')
    if not units:
        body_removed = clean
    else:
        body_removed = clean
        for u in sorted(units, key=lambda u: u['start'], reverse=True):
            body_removed = body_removed[:u['start']] + body_removed[u['start'] + len(u['text']):]
    for m in P.split_members(body_removed):
        names.add(m['name'])
    # using X for Y -> X is declared
    for m_using in re.finditer(r'using\s+(\w+)\s+for\b', clean):
        names.add(m_using.group(1))
    names.discard('')
    return names


def _extract_function_identifiers(fn_text: str) -> dict:
    """Extract identifiers from a single function body with usage-pattern classification.

    Returns {name: set of usage patterns} where patterns are:
        'indexed'   - used as Name[...] (mapping/array)
        'called'    - used as Name(...) (event/function/modifier)
        'dotted'    - used as Name.member(...) (library/contract)
        'bare'      - bare reference (state variable, constant, or other)
        'modifier'  - appears in function header as modifier
    """
    idents = defaultdict(set)
    clean = P.strip_comments(fn_text)

    # Extract modifier names from function headers (between closing param paren and opening brace)
    fn_header_match = re.match(r'function\s+\w+\s*\([^)]*\)\s*(.*?)\{', clean, re.S)
    if fn_header_match:
        header_tail = fn_header_match.group(1)
        # Strip the returns(...) clause — names inside it are return variables, not modifiers
        header_no_returns = re.sub(r'\breturns\s*\([^)]*\)', '', header_tail)
        header_words = re.findall(r'\b([A-Za-z_$][\w$]*)\b', header_no_returns)
        vis_kw = {'public', 'private', 'internal', 'external', 'view', 'pure', 'payable',
                  'virtual', 'override', 'returns', 'memory', 'storage', 'calldata'}
        type_kw = {'uint256', 'uint', 'int256', 'int', 'address', 'bool', 'bytes', 'bytes32',
                   'string', 'uint8', 'uint128', 'uint64', 'int8', 'int128'}
        for w in header_words:
            if w not in vis_kw and w not in type_kw and w not in _SOLIDITY_KEYWORDS:
                idents[w].add('modifier')

    # Get the function body (inside braces), with string literals blanked out
    brace = clean.find('{')
    body = clean[brace + 1:] if brace != -1 else clean
    # Remove string literal contents to avoid false positives from English text
    body = re.sub(r'"[^"]*"', '""', body)
    body = re.sub(r"'[^']*'", "''", body)

    # Pattern: Name[...] → mapping or array
    for m in re.finditer(r'\b([A-Za-z_$][\w$]*)\s*\[', body):
        idents[m.group(1)].add('indexed')

    # Pattern: Name(...) → event emission, function call, or type cast
    for m in re.finditer(r'\b([A-Za-z_$][\w$]*)\s*\(', body):
        name = m.group(1)
        if name not in _SOLIDITY_KEYWORDS:
            idents[name].add('called')

    # Pattern: Name.member → library or contract reference
    for m in re.finditer(r'\b([A-Za-z_$][\w$]*)\s*\.', body):
        name = m.group(1)
        if name not in _SOLIDITY_KEYWORDS and name not in ('msg', 'tx', 'block', 'abi', 'super', 'this', 'type'):
            idents[name].add('dotted')

    # All other identifiers: bare references
    for m in re.finditer(r'\b([A-Za-z_$][\w$]*)\b', body):
        name = m.group(1)
        if name not in _SOLIDITY_KEYWORDS:
            idents[name]  # ensure key exists even with no patterns yet
            if not idents[name]:  # only add 'bare' if no other pattern recorded
                idents[name].add('bare')

    return dict(idents)


def _is_local_variable(name: str, fn_text: str) -> bool:
    """Check if a name is declared as a local variable or parameter in the function."""
    clean = P.strip_comments(fn_text)
    # Check function parameters
    param_match = re.match(r'function\s+\w+\s*\(([^)]*)\)', clean)
    if param_match:
        params_str = param_match.group(1)
        param_names = re.findall(r'\b(\w+)\s*(?:,|\)|\Z)', params_str)
        # Also catch `type name` patterns
        for pm in re.finditer(r'(?:uint\d*|int\d*|address|bool|bytes\d*|string|mapping\([^)]+\))\s+(?:memory\s+|storage\s+|calldata\s+)?(\w+)', params_str):
            param_names.append(pm.group(1))
        if name in param_names:
            return True

    # Check local variable declarations inside body
    brace = clean.find('{')
    body = clean[brace + 1:] if brace != -1 else clean
    # Match built-in types: `uint256 name`, `address name`, etc.
    local_decls = re.findall(
        r'(?:uint\d*|int\d*|address|bool|bytes\d*|string|bytes)\s+(?:memory\s+|storage\s+|calldata\s+)?(\w+)\s*[;=,)]',
        body)
    if name in local_decls:
        return True
    # Match user-defined types: `TypeName name` (capitalized type followed by lowercase name)
    for m in re.finditer(r'\b([A-Z]\w*)\s+(\w+)\s*[;=]', body):
        if m.group(2) == name:
            return True

    return False


def _classify_candidate(name: str, patterns: set, excerpts: list = None) -> str:
    """Classify a missing identifier into a declaration kind.

    Returns one of: 'mapping', 'event', 'modifier', 'library', 'contract_type',
                     'state_var', 'struct', 'unknown'
    """
    if 'modifier' in patterns:
        return 'modifier'
    if 'indexed' in patterns:
        return 'mapping'
    if 'dotted' in patterns:
        return 'library'
    if 'called' in patterns and name[0:1].isupper():
        # Capital Name(...) could be event emission OR contract type cast.
        # Detect type-cast / state-var-type patterns from excerpts:
        #   Name varName = Name(addr)   — type cast assignment
        #   Name public/private varName — state variable typed as contract
        #   Name(addr).member(...)      — cast then member access
        if excerpts:
            type_cast_re = re.compile(
                r'\b' + re.escape(name) + r'\s+'
                r'(?:public\s+|private\s+|internal\s+)?'
                r'[a-z_]\w*\s*[;=,)]'
            )
            cast_assign_re = re.compile(
                r'[a-z_]\w*\s*=\s*' + re.escape(name) + r'\s*\('
            )
            cast_member_re = re.compile(
                re.escape(name) + r'\s*\([^)]*\)\s*\.'
            )
            for ex in excerpts:
                if type_cast_re.search(ex) or cast_assign_re.search(ex) or cast_member_re.search(ex):
                    return 'contract_type'
        if 'bare' not in patterns and 'indexed' not in patterns:
            return 'event'
        return 'unknown'
    if 'called' in patterns:
        return 'unknown'
    if 'bare' in patterns:
        return 'state_var'
    return 'unknown'


def _collect_usage_excerpts(name: str, fn_texts: list, max_excerpts: int = 6) -> list:
    """Collect relevant lines from function bodies that use the identifier."""
    excerpts = []
    for fn_text in fn_texts:
        lines = fn_text.split('\n')
        for line in lines:
            if re.search(r'\b' + re.escape(name) + r'\b', line):
                stripped = line.strip()
                if stripped and len(excerpts) < max_excerpts:
                    excerpts.append(stripped)
    return excerpts


def scan_missing_identifiers(skeleton: str, fn_texts: list) -> list:
    """Scan generated function bodies for identifiers not declared in the skeleton.

    Returns a list of candidate dicts:
        {'name': str, 'kind': str, 'patterns': set, 'excerpts': list, 'fn_count': int}
    sorted by fn_count descending (cross-function identifiers first).
    """
    declared = _extract_declared_names(skeleton)
    # Add Solidity built-ins and common inherited names
    declared |= _SOLIDITY_KEYWORDS | _BUILTINS | _COMMON_INHERITED

    # Collect identifiers across all functions
    all_idents = defaultdict(lambda: {'patterns': set(), 'fn_count': 0})
    fn_names = set()  # names of the generated functions themselves

    for fn_text in fn_texts:
        clean_fn = P.strip_comments(fn_text)
        # Record ALL function names defined in this text (public, internal, private helpers)
        for fn_name_match in re.finditer(r'\bfunction\s+(\w+)', clean_fn):
            fn_names.add(fn_name_match.group(1))
        # Record contract/library/interface names defined in function output
        # (the assembler hoists these as units, so they are not missing)
        for unit_match in re.finditer(r'\b(?:contract|library|interface)\s+(\w+)', clean_fn):
            fn_names.add(unit_match.group(1))

        fn_idents = _extract_function_identifiers(fn_text)
        seen_in_fn = set()
        for name, patterns in fn_idents.items():
            if name in declared:
                continue
            if _is_local_variable(name, fn_text):
                continue
            all_idents[name]['patterns'] |= patterns
            if name not in seen_in_fn:
                all_idents[name]['fn_count'] += 1
                seen_in_fn.add(name)

    # Function names defined in this contract are not missing declarations
    declared |= fn_names

    candidates = []
    for name, info in all_idents.items():
        if name in declared:
            continue
        # Skip single-character names (likely loop variables or TAC artifacts)
        if len(name) <= 1:
            continue
        # Skip names that look like TAC variables (v0a1b2c3)
        if re.match(r'^v[0-9a-f]+$', name):
            continue
        # Skip numeric-looking identifiers
        if name.isdigit():
            continue

        excerpts = _collect_usage_excerpts(name, fn_texts)
        kind = _classify_candidate(name, info['patterns'], excerpts)
        candidates.append({
            'name': name,
            'kind': kind,
            'patterns': info['patterns'],
            'excerpts': excerpts,
            'fn_count': info['fn_count'],
        })

    # Sort: cross-function first (more confident), then by name for stability
    candidates.sort(key=lambda c: (-c['fn_count'], c['name']))
    return candidates


def build_declaration_prompt(skeleton: str, fn_texts: list, candidates: list,
                             header: str = '') -> str:
    """Build the user prompt for the declaration-inference LLM call.

    Includes: existing skeleton (read-only), missing identifiers with usage excerpts,
    and classification hints.
    """
    parts = []
    if header:
        parts.append(header)
    parts.append('\n// ---- Existing skeleton (read-only, do NOT redeclare these) ----')
    parts.append(skeleton)
    parts.append('\n// ---- Missing identifiers to declare ----')
    parts.append('// For each identifier below, infer the correct Solidity declaration')
    parts.append('// from how it is used in the function excerpts.\n')

    for c in candidates:
        kind_hint = {
            'mapping': 'likely a mapping or array',
            'event': 'likely an event',
            'modifier': 'likely a modifier',
            'library': 'likely a library or contract reference',
            'contract_type': 'likely a contract or interface type (emit an interface stub)',
            'state_var': 'likely a state variable',
            'struct': 'likely a struct',
            'unknown': 'type uncertain',
        }.get(c['kind'], 'type uncertain')

        parts.append(f'// MISSING: {c["name"]} ({kind_hint}, used in {c["fn_count"]} function(s))')
        for ex in c['excerpts'][:4]:
            parts.append(f'//   usage: {ex}')
        parts.append('')

    parts.append('// ---- Function bodies for context ----')
    # Include function bodies but truncated to keep prompt manageable
    total_chars = 0
    for fn_text in fn_texts:
        if total_chars > 12000:
            parts.append('// ... remaining functions omitted for prompt budget')
            break
        parts.append(fn_text.strip())
        parts.append('')
        total_chars += len(fn_text)

    return '\n'.join(parts)


def validate_declarations(new_decls: str, skeleton: str, candidates: list,
                          fn_texts: list = None) -> tuple:
    """Validate LLM-generated declarations before assembly.

    Checks:
    - Syntax: must parse as valid Solidity members
    - No duplicates: don't redeclare what's in the skeleton or function bodies
    - No function bodies: only declarations allowed
    - No raw statements (var x = ..., assignments)
    Returns (inner_decls: str, outer_units: list[str]).
      inner_decls: declarations to insert into the main contract body.
      outer_units: interface/contract/library stubs to hoist as separate units.
    """
    declared = _extract_declared_names(skeleton)
    if fn_texts:
        for ft in fn_texts:
            ft_clean = P.strip_comments(ft)
            ft_units = P.split_units(ft_clean)
            for u in ft_units:
                declared.add(u['name'])
                for mbr in P.split_members(u['body']):
                    declared.add(mbr['name'])
            for mbr in P.split_members(ft_clean):
                declared.add(mbr['name'])
    candidate_names = {c['name'] for c in candidates}

    clean = P.strip_comments(new_decls)
    clean = re.sub(r'pragma solidity[^;]*;', '', clean)

    units = P.split_units(clean)
    outer_units = []
    inner_body_parts = []

    if units:
        for u in units:
            if u['kind'] in ('interface', 'library') and u['name'] not in declared:
                if u['text'].count('{') == u['text'].count('}') and u['text'].count('(') == u['text'].count(')'):
                    outer_units.append(u['text'])
                    declared.add(u['name'])
                continue
            if u['kind'] == 'contract' and u['name'] in candidate_names and u['name'] not in declared:
                if u['text'].count('{') == u['text'].count('}') and u['text'].count('(') == u['text'].count(')'):
                    outer_units.append(u['text'].replace('contract ', 'interface ', 1))
                    declared.add(u['name'])
                continue
            inner_body_parts.append(u['body'])
        clean_body = '\n'.join(inner_body_parts) if inner_body_parts else ''
        # Also include text outside any unit
        remaining = clean
        for u in sorted(units, key=lambda u: u['start'], reverse=True):
            remaining = remaining[:u['start']] + remaining[u['start'] + len(u['text']):]
        if remaining.strip():
            clean_body = remaining + '\n' + clean_body if clean_body else remaining
    else:
        clean_body = clean

    valid_parts = []
    members = P.split_members(clean_body)

    for m in members:
        name = m['name']
        if name in declared:
            continue
        if m['kind'] in ('fallback', 'receive', 'constructor'):
            continue
        if m['kind'] == 'function':
            if '{' in m['text'] and not re.search(r'\{\s*\}', m['text']):
                continue
        stripped = m['text'].strip()
        if re.match(r'^var\s+', stripped):
            continue
        if re.match(r'^\w+\s*=\s*', stripped):
            continue
        if re.match(r'^(require|emit|return|revert|assert|delete)\b', stripped):
            continue
        if m['text'].count('{') != m['text'].count('}'):
            continue
        if m['text'].count('(') != m['text'].count(')'):
            continue
        valid_parts.append(m['text'])
        declared.add(name)

    inner = '\n'.join(P.dedent(p) for p in valid_parts) if valid_parts else ''
    return inner, outer_units


def _extract_caret_name(error_lines: list, error_idx: int) -> str:
    """Extract the identifier name from solc's caret-annotated source line.

    solc error format:
        <stdin>:LINE:COL: Error: <message>
        <source line>
        ^---^
    The identifier sits between the first and last caret.
    """
    if error_idx + 2 >= len(error_lines):
        return ''
    code_line = error_lines[error_idx + 1]
    caret_line = error_lines[error_idx + 2]
    start = caret_line.find('^')
    end = caret_line.rfind('^') + 1
    if start < 0 or start >= len(code_line):
        return ''
    fragment = code_line[start:end].strip()
    # Clean: remove trailing [, (, ., ; etc. to get the bare identifier
    m = re.match(r'([A-Za-z_$][\w$]*)', fragment)
    return m.group(1) if m else ''


def _remove_bad_declarations(decls: str, error_msg: str) -> str:
    """Remove declarations that caused compile errors.

    Handles:
    - "Name has to refer to a struct, enum or contract" → wrong kind
    - "Identifier already declared" → duplicate
    - "Definition of base has to precede" → ordering/wrong kind
    """
    if not decls or not error_msg:
        return decls

    lines_err = error_msg.split('\n')
    to_remove = set()

    for i, line in enumerate(lines_err):
        if ('Name has to refer to a struct' in line or
            'Identifier already declared' in line or
            'Definition of base has to precede' in line):
            name = _extract_caret_name(lines_err, i)
            if name:
                to_remove.add(name)

    if not to_remove:
        return decls

    decl_lines = [l for l in decls.split('\n') if l.strip()]
    kept = []
    for line in decl_lines:
        remove_this = False
        for name in to_remove:
            if re.search(r'\b' + re.escape(name) + r'\b', line):
                remove_this = True
                break
        if not remove_this:
            kept.append(line)

    return '\n'.join(kept) if kept else ''


def _extract_new_undeclared(error_msg: str, already_handled: set) -> list:
    """Extract undeclared identifier names from compile errors that weren't in the original scan."""
    lines_err = error_msg.split('\n')
    names = []
    seen = set()
    for i, line in enumerate(lines_err):
        if 'Undeclared identifier' in line:
            name = _extract_caret_name(lines_err, i)
            if name and name not in already_handled and name not in _SOLIDITY_KEYWORDS and name not in seen:
                names.append(name)
                seen.add(name)
    return names


def run_declaration_pass(skeleton: str, fn_texts: list, header: str,
                         backend, log=print,
                         assemble_fn=None, compile_fn=None) -> tuple:
    """Run the full declaration pass with compile-validate loop.

    Args:
        skeleton: existing skeleton text
        fn_texts: list of generated function body texts
        header: TAC header for context
        backend: LLM backend with .generate(messages, max_new_tokens)
        log: logging function
        assemble_fn: callable(supplementary_decls, extra_units) -> source string
        compile_fn: callable(source) -> (ok, abi, error_msg)

    Returns:
        (supplementary_decls: str, outer_units: list[str], n_llm_calls: int)
    """
    candidates = scan_missing_identifiers(skeleton, fn_texts)
    if not candidates:
        log('  declaration pass: no missing identifiers found, skipping LLM call')
        return '', [], 0

    log(f'  declaration pass: {len(candidates)} missing identifier(s) found, '
        f'{sum(1 for c in candidates if c["fn_count"] >= 2)} cross-function')

    prompt_text = build_declaration_prompt(skeleton, fn_texts, candidates, header)

    msgs = [
        {'role': 'system', 'content': SYS_DECLARATION_PASS},
        {'role': 'user', 'content': prompt_text},
    ]
    try:
        raw = P.unfence(backend.generate(msgs, max_new_tokens=1500))
    except Exception as e:
        log(f'  declaration pass: LLM call failed: {type(e).__name__}: {e}')
        return '', [], 1

    validated, outer_units = validate_declarations(raw, skeleton, candidates, fn_texts=fn_texts)
    n_llm_calls = 1
    if not validated and not outer_units:
        log('  declaration pass: LLM returned no valid declarations')
        return '', [], n_llm_calls

    n_decls = len([l for l in validated.split('\n') if l.strip()]) if validated else 0
    log(f'  declaration pass: {n_decls} inner declaration(s), {len(outer_units)} outer unit(s) added')

    if not assemble_fn or not compile_fn:
        return validated, outer_units, n_llm_calls

    handled_names = {c['name'] for c in candidates}
    MAX_ITERS = 2

    for iteration in range(MAX_ITERS):
        source = assemble_fn(validated, outer_units)
        ok, abi, err = compile_fn(source)

        if ok:
            log(f'  declaration pass: compiles after iteration {iteration + 1}')
            return validated, outer_units, n_llm_calls

        if not err:
            break

        changed = False

        if ('Name has to refer to a struct' in err or
            'Identifier already declared' in err or
            'Definition of base has to precede' in err):
            cleaned = _remove_bad_declarations(validated, err)
            if cleaned != validated:
                removed_count = len(validated.split('\n')) - len(cleaned.split('\n')) if cleaned else len(validated.split('\n'))
                log(f'  declaration pass iter {iteration + 1}: removed {removed_count} bad declaration(s)')
                validated = cleaned
                changed = True

        new_undeclared = _extract_new_undeclared(err, handled_names)
        if new_undeclared:
            log(f'  declaration pass iter {iteration + 1}: {len(new_undeclared)} new undeclared name(s): {", ".join(new_undeclared[:5])}')
            new_candidates = []
            for name in new_undeclared:
                excerpts = _collect_usage_excerpts(name, fn_texts)
                if not excerpts:
                    continue
                patterns = set()
                for fn_text in fn_texts:
                    fn_idents = _extract_function_identifiers(fn_text)
                    if name in fn_idents:
                        patterns |= fn_idents[name]
                kind = _classify_candidate(name, patterns, excerpts)
                new_candidates.append({
                    'name': name, 'kind': kind, 'patterns': patterns,
                    'excerpts': excerpts, 'fn_count': len(excerpts),
                })
                handled_names.add(name)

            if new_candidates:
                prompt_text = build_declaration_prompt(skeleton, fn_texts, new_candidates, header)
                msgs = [
                    {'role': 'system', 'content': SYS_DECLARATION_PASS},
                    {'role': 'user', 'content': prompt_text},
                ]
                try:
                    raw2 = P.unfence(backend.generate(msgs, max_new_tokens=1500))
                    n_llm_calls += 1
                    extra_inner, extra_outer = validate_declarations(raw2, skeleton, new_candidates, fn_texts=fn_texts)
                    if extra_inner:
                        existing_lines = set(l.strip() for l in validated.split('\n') if l.strip())
                        new_lines = [l for l in extra_inner.split('\n') if l.strip() and l.strip() not in existing_lines]
                        if new_lines:
                            validated = (validated + '\n' + '\n'.join(new_lines)).strip()
                            log(f'  declaration pass iter {iteration + 1}: added {len(new_lines)} new declaration(s)')
                            changed = True
                    if extra_outer:
                        existing_outer = set(u.strip() for u in outer_units)
                        for eu in extra_outer:
                            if eu.strip() not in existing_outer:
                                outer_units.append(eu)
                                changed = True
                except Exception as e:
                    log(f'  declaration pass iter {iteration + 1}: LLM call failed: {type(e).__name__}: {e}')
                    n_llm_calls += 1

        if 'declaration expected' in err.lower():
            pass

        if not changed:
            break

    return validated, outer_units, n_llm_calls
