#!/usr/bin/env python3
"""
Post-compilation vulnerability detection and repair.

Takes compiling Solidity output from the decompiler pipeline, sends each function
to the vulnerability-detection adapter, applies fixes, and re-verifies compilation.

Usage (on the server, after the decompiler pipeline):
  python vuln_detect.py outputs/giga300_v6_declpass_fix9a \
      --adapter runs/vuln_v1/adapter --out outputs/giga300_v6_vuln

Usage (with OpenAI-compatible endpoint):
  python vuln_detect.py outputs/giga300_v6_declpass_fix9a \
      --backend openai --url http://host:8000/v1 --out outputs/giga300_v6_vuln
"""

import argparse, json, os, re, shutil, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import evaluate as E

VULN_TYPES = {
    'reentrancy', 'integer_overflow', 'access_control', 'front_running',
    'denial_of_service', 'delegatecall', 'unchecked_call',
    'timestamp_dependence', 'frozen_ether', 'bad_randomness', 'other', 'none',
}

SYS_VULN = (
    "You are a Solidity security auditor. You receive a Solidity function that may contain "
    "a vulnerability. Identify the vulnerability type (one of: reentrancy, integer_overflow, "
    "access_control, front_running, denial_of_service, delegatecall, unchecked_call, "
    "timestamp_dependence, frozen_ether, bad_randomness, other, none) and produce a minimally-fixed "
    "version of the function. If the function has no vulnerability, set vuln_type to \"none\" and "
    "return the function unchanged. "
    "Output valid JSON with three keys: \"vuln_type\" (the category or \"none\"), \"fixed\" (the corrected "
    "Solidity code, or the original if safe), and \"explanation\" (one sentence describing the fix, "
    "or \"No vulnerability detected.\" if safe). Output only the JSON."
)

# ---------------------------------------------------------------------------
# Function extraction
# ---------------------------------------------------------------------------

# Matches function/constructor/fallback/receive declarations
_FN_RE = re.compile(
    r'^[ \t]*(?:function\s+(\w+)|constructor|fallback|receive)'
    r'\s*\([^)]*\)[^{;]*\{',
    re.MULTILINE
)

def extract_functions(source: str) -> list[dict]:
    """Extract top-level function bodies from Solidity source.

    Returns list of dicts with keys: name, start, end, text, pragma.
    """
    # Find pragma
    pragma_m = re.search(r'pragma\s+solidity\s+([^;]+);', source)
    pragma = pragma_m.group(1).strip() if pragma_m else '^0.8.0'

    functions = []
    for m in _FN_RE.finditer(source):
        name = m.group(1) or m.group(0).split('(')[0].strip().split()[-1]
        start = m.start()
        # Find matching closing brace
        depth = 0
        end = start
        in_string = False
        escape_next = False
        quote_char = None
        for i in range(m.start(), len(source)):
            c = source[i]
            if escape_next:
                escape_next = False
                continue
            if c == '\\' and in_string:
                escape_next = True
                continue
            if in_string:
                if c == quote_char:
                    in_string = False
                continue
            if c in ('"', "'"):
                in_string = True
                quote_char = c
                continue
            if c == '{':
                depth += 1
            elif c == '}':
                depth -= 1
                if depth == 0:
                    end = i + 1
                    break

        fn_text = source[start:end].strip()
        # Skip empty/bodiless functions
        body_m = re.search(r'\{([^}]*)\}\s*$', fn_text, re.S)
        if body_m and not body_m.group(1).strip():
            continue

        functions.append({
            'name': name,
            'start': start,
            'end': end,
            'text': fn_text,
            'pragma': pragma,
        })

    return functions


def parse_vuln_response(response: str) -> dict | None:
    """Parse the LLM's JSON response. Returns dict or None on failure."""
    # Try direct JSON parse
    response = response.strip()
    # Strip markdown code fences if present
    if response.startswith('```'):
        response = re.sub(r'^```(?:json)?\s*', '', response)
        response = re.sub(r'\s*```\s*$', '', response)

    try:
        obj = json.loads(response)
    except json.JSONDecodeError:
        # Try to find JSON in the response
        m = re.search(r'\{[^{}]*"vuln_type"[^{}]*\}', response, re.S)
        if not m:
            # Try with nested braces (fixed code may contain braces)
            m = re.search(r'\{.*"vuln_type".*\}', response, re.S)
        if not m:
            return None
        try:
            obj = json.loads(m.group(0))
        except json.JSONDecodeError:
            return None

    # Validate required fields
    if not isinstance(obj, dict):
        return None
    if 'vuln_type' not in obj or 'fixed' not in obj:
        return None
    if obj['vuln_type'] not in VULN_TYPES:
        return None

    obj['is_safe'] = (obj['vuln_type'] == 'none')
    return obj


def apply_fix(source: str, fn: dict, fixed_text: str) -> str:
    """Replace a function in the source with its fixed version."""
    return source[:fn['start']] + fixed_text + source[fn['end']:]


# ---------------------------------------------------------------------------
# Main pipeline
# ---------------------------------------------------------------------------

def scan_contract(source: str, backend, verbose=False) -> tuple[list[dict], int]:
    """Scan a compiling contract for vulnerabilities.

    Returns (findings, n_safe) where findings is a list of dicts for VULNERABLE
    functions only, and n_safe is the count of functions classified as safe.
    """
    functions = extract_functions(source)
    if verbose:
        print(f'  extracted {len(functions)} functions', flush=True)

    findings = []
    n_safe = 0
    for fn in functions:
        messages = [
            {"role": "system", "content": SYS_VULN},
            {"role": "user", "content": f"pragma solidity {fn['pragma']};\n\n{fn['text']}"},
        ]

        try:
            response = backend.generate(messages, max_new_tokens=1024)
        except Exception as e:
            if verbose:
                print(f'    {fn["name"]}: LLM error: {e}', flush=True)
            continue

        result = parse_vuln_response(response)
        if result is None:
            if verbose:
                print(f'    {fn["name"]}: unparseable response', flush=True)
            continue

        if result.get('is_safe'):
            n_safe += 1
            if verbose:
                print(f'    {fn["name"]}: none (safe)', flush=True)
            continue

        findings.append({
            'function': fn['name'],
            'vuln_type': result['vuln_type'],
            'fixed': result['fixed'],
            'explanation': result.get('explanation', ''),
            'original': fn['text'],
            'fn_meta': fn,
        })

        if verbose:
            print(f'    {fn["name"]}: {result["vuln_type"]} — {result.get("explanation", "")[:80]}',
                  flush=True)

    return findings, n_safe


def apply_fixes(source: str, findings: list[dict], solc_ver: str,
                verbose=False) -> tuple[str, list[dict]]:
    """Apply vulnerability fixes one at a time, re-verifying compilation after each.

    Returns (final_source, applied_findings).
    """
    applied = []
    current = source

    # Apply fixes in reverse order (bottom-up) to preserve offsets
    sorted_findings = sorted(findings, key=lambda f: f['fn_meta']['start'], reverse=True)

    for finding in sorted_findings:
        # Re-extract the function at the current position (offsets may have shifted)
        fn = finding['fn_meta']
        candidate = apply_fix(current, fn, finding['fixed'])

        ok, _, err = E.compile_src(candidate, solc_ver)
        if ok:
            current = candidate
            applied.append(finding)
            if verbose:
                print(f'    applied fix: {finding["function"]} ({finding["vuln_type"]})', flush=True)
        else:
            if verbose:
                print(f'    rejected fix: {finding["function"]} — compilation failed', flush=True)

    return current, applied


def make_backend(a):
    """Create the LLM backend (same pattern as llm_repair.py)."""
    if a.backend == 'openai':
        import decompile as D
        return D.OpenAIBackend(a.url, model=a.model_name)
    sys.path.insert(0, str(Path(__file__).resolve().parent / 'server'))
    from infer import LocalBackend
    return LocalBackend(a.adapter, a.base, a.load_4bit)


def main():
    ap = argparse.ArgumentParser(description='Post-compilation vulnerability detection and repair')
    ap.add_argument('run', help='directory with contract outputs (each subdir has source.sol)')
    ap.add_argument('--out', required=True, help='output directory')
    ap.add_argument('--backend', choices=['local', 'openai'], default='local')
    ap.add_argument('--base', default='unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit')
    ap.add_argument('--adapter', default='runs/vuln_v2/adapter',
                    help='path to the vulnerability adapter')
    ap.add_argument('--url', default='http://localhost:8000/v1')
    ap.add_argument('--model-name', default='local')
    ap.add_argument('--load-4bit', action='store_true')
    ap.add_argument('--limit', type=int, default=None)
    ap.add_argument('--only', default=None, help='comma-separated contract names')
    ap.add_argument('--scan-only', action='store_true',
                    help='detect vulnerabilities without applying fixes')
    ap.add_argument('-v', '--verbose', action='store_true')
    a = ap.parse_args()

    run = Path(a.run)
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)

    # Collect compiling contracts
    contracts = []
    for d in sorted(run.iterdir()):
        f = d / 'source.sol'
        if not f.exists():
            continue
        src = f.read_text()
        solc_ver = E.pick_solc(src)
        ok, _, _ = E.compile_src(src, solc_ver)
        if ok:
            fns = extract_functions(src)
            if len(fns) > 0:  # non-degenerate
                contracts.append((d, src, solc_ver))

    if a.only:
        names = set(a.only.split(','))
        contracts = [(d, s, v) for d, s, v in contracts if d.name in names]
    if a.limit:
        contracts = contracts[:a.limit]

    print(f'Scanning {len(contracts)} compiling contracts for vulnerabilities', flush=True)

    backend = make_backend(a)

    total_findings = 0
    total_applied = 0
    total_still_compiles = 0
    total_safe = 0
    total_functions = 0
    report = {}

    for i, (d, src, solc_ver) in enumerate(contracts, 1):
        name = d.name
        print(f'[{i}/{len(contracts)}] {name}', flush=True)

        # Copy original to output
        out_dir = out / name
        out_dir.mkdir(exist_ok=True)
        (out_dir / 'source_original.sol').write_text(src)

        # Scan for vulnerabilities
        findings, n_safe = scan_contract(src, backend, verbose=a.verbose)
        n_fns = len(extract_functions(src))
        total_findings += len(findings)
        total_safe += n_safe
        total_functions += n_fns

        contract_report = {
            'contract': name,
            'functions_scanned': n_fns,
            'functions_safe': n_safe,
            'vulnerabilities_found': len(findings),
            'findings': [],
        }

        if findings and not a.scan_only:
            # Apply fixes
            fixed_src, applied = apply_fixes(src, findings, solc_ver, verbose=a.verbose)
            total_applied += len(applied)

            # Verify final output still compiles
            ok, _, _ = E.compile_src(fixed_src, solc_ver)
            if ok:
                total_still_compiles += 1
                (out_dir / 'source.sol').write_text(fixed_src)
            else:
                # Keep original if fixes broke compilation
                (out_dir / 'source.sol').write_text(src)
                print(f'  WARNING: fixes broke compilation, keeping original', flush=True)

            contract_report['fixes_applied'] = len(applied)
            contract_report['still_compiles'] = ok
        else:
            (out_dir / 'source.sol').write_text(src)
            contract_report['fixes_applied'] = 0
            contract_report['still_compiles'] = True

        for f in findings:
            contract_report['findings'].append({
                'function': f['function'],
                'vuln_type': f['vuln_type'],
                'explanation': f['explanation'],
                'original': f['original'][:200],
                'fixed': f['fixed'][:200],
            })

        report[name] = contract_report

    # Summary
    print(f'\n=== Summary ===', flush=True)
    print(f'Contracts scanned: {len(contracts)}', flush=True)
    print(f'Functions scanned: {total_functions}', flush=True)
    print(f'Functions classified safe: {total_safe}/{total_functions}'
          f' ({100*total_safe/max(total_functions,1):.1f}%)', flush=True)
    print(f'Vulnerabilities found: {total_findings}', flush=True)
    contracts_clean = sum(1 for cr in report.values() if cr['vulnerabilities_found'] == 0)
    print(f'Contracts with 0 vulnerabilities: {contracts_clean}/{len(contracts)}'
          f' ({100*contracts_clean/max(len(contracts),1):.1f}%)', flush=True)
    if not a.scan_only:
        print(f'Fixes applied: {total_applied}', flush=True)
        print(f'Still compiling after fixes: {total_still_compiles}/{len(contracts)}', flush=True)

    # Breakdown by vuln type
    type_counts = {}
    for name, cr in report.items():
        for f in cr['findings']:
            vt = f['vuln_type']
            type_counts[vt] = type_counts.get(vt, 0) + 1
    print(f'\nBy vulnerability type:', flush=True)
    for vt, count in sorted(type_counts.items(), key=lambda x: -x[1]):
        print(f'  {vt}: {count}', flush=True)

    # Save report
    summary = {
        'contracts_scanned': len(contracts),
        'functions_scanned': total_functions,
        'functions_safe': total_safe,
        'safe_rate': round(total_safe / max(total_functions, 1), 4),
        'vulnerabilities_found': total_findings,
        'contracts_clean': contracts_clean,
        'fixes_applied': total_applied if not a.scan_only else None,
        'still_compiling': total_still_compiles if not a.scan_only else None,
        'by_type': dict(sorted(type_counts.items(), key=lambda x: -x[1])),
    }
    report_path = out / 'vuln_report.json'
    with open(report_path, 'w') as f:
        json.dump({'summary': summary, 'contracts': report}, f, indent=2)
    print(f'\nReport saved to {report_path}', flush=True)


if __name__ == '__main__':
    main()
