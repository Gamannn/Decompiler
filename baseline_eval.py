#!/usr/bin/env python3
"""
Score any decompiler's whole-contract output on the giga300 test set, one protocol for all.

`evaluate.py` scores OUR runs and uses our own skeleton to compile a function in isolation.
That is the right test for us and the wrong test for a baseline, which brings its own shell.
So this re-derives everything from the .sol file alone and nothing else, and is meant to be
run over ours and over every baseline, so the rows can sit in one table.

  compiles            the whole file, with the solc version its own pragma asks for
  fn_compile          each function alone inside THE FILE'S OWN shell (state vars, events,
                      structs, modifiers -- everything that is not a function). Both systems
                      are therefore wrapped in their own furniture, never in each other's.
  sel_declared        of the selectors the ORIGINAL bytecode dispatches on, how many does the
                      output claim? Heimdall names a function Unresolved_3ccfd60b, so its
                      claim is read from the name; ours is keccak of the signature we emit.
                      This measures ENTRY-POINT DISCOVERY and ignores naming.
  sig_exact           of those selectors, how many does the output declare with the RIGHT NAME
                      AND TYPES, read from the source text. Unlike sel_abi this is not gated on
                      the file compiling, so it separates "can it name a function" from "can it
                      produce valid Solidity" -- heimdall with signature resolution recovers real
                      names but almost never compiles, and sel_abi alone would hide that.
  sel_abi             the same, but from the selectors the recompiled contract would ACTUALLY
                      dispatch on (keccak of the name it really declares). This is ABI
                      COMPATIBILITY: a caller's existing calldata still reaches the function.
                      A decompiler that cannot name a function scores 0 here however well it
                      recovered the body, and that gap is the point of the measurement.
  similarity          token similarity to the original source
  state_var_match     storage-bearing state variables recovered, against the original source

Usage:
  python baseline_eval.py --run baselines/heimdall --name heimdall
  python baseline_eval.py --run outputs/giga300_final --name ours
"""
import argparse, json, re, statistics
from pathlib import Path

import evaluate as E
import equivalence as Q
import prepare_functions as P


_SIGSEL = re.compile(r'^//\s+(\w+\([^)]*\))\s+\[(0x[0-9a-fA-F]+)\]', re.M)


def sig_to_selector(tac: str) -> dict:
    """Gigahorse prints both halves, so no keccak is needed to relate a name to its selector."""
    return {m.group(1): m.group(2).lower() for m in _SIGSEL.finditer(tac)
            if not m.group(1).startswith('fallback')}


_UNRESOLVED = re.compile(r'\bUnresolved_([0-9a-fA-F]{8})\b')


def exact_signature_selectors(src: str, s2s: dict) -> set:
    """Selectors claimed through a signature written out in full: right name, right types."""
    return {s2s[s] for s in source_signatures(src) if s in s2s}


def declared_selectors(src: str, s2s: dict) -> set:
    """What the output CLAIMS to cover: an Unresolved_<sel> name states its selector outright,
    and a signature we emit verbatim is claimed through the mapping Gigahorse already gives us."""
    out = {'0x' + m.group(1).lower() for m in _UNRESOLVED.finditer(src)}
    out |= exact_signature_selectors(src, s2s)
    return out


def shell_and_functions(src: str):
    """Keep the ENTIRE file -- pragma, libraries, interfaces, base contracts -- and strip the main
    contract down to one function at a time.

    An earlier version rebuilt a synthetic `contract Shell` from the main unit alone. That threw
    away every base contract, so our own output scored 0.149 here against the 0.579 evaluate.py
    measures, and one contract that compiles whole had all of its functions "fail". Each system
    must be compiled inside its own furniture, and its bases are part of that furniture.
    """
    src = P.strip_comments(src)
    units = P.split_units(src)
    if not units:
        return None, []
    u = max(units, key=lambda x: len(x['body']))
    members = P.split_members(u['body'])
    isfn = lambda m: m['kind'] in ('function', 'fallback', 'receive')
    fns = [m['text'] for m in members if isfn(m)]
    keep = '\n'.join(m['text'] for m in members if not isfn(m))   # constructor counts as furniture
    bend = u['start'] + len(u['text']) - 1
    bstart = bend - len(u['body'])
    head, tail = src[:bstart], src[bend:]
    return (lambda fn: f'{head}\n{keep}\n{fn}\n{tail}'), fns


_FNSIG = re.compile(r'\bfunction\s+([A-Za-z_$][\w$]*)\s*\(([^)]*)\)')
# Panoramix emits Python-shaped pseudocode, not Solidity: `def balanceOf(address account):` and a
# storage block of `name is uint256 at storage 2`. Scoring it with the Solidity patterns alone
# would report 0 names recovered, which is false -- it looks selectors up in a registry and gets
# them. The `at storage` tail makes the variable pattern unambiguous, so these are safe to apply
# to every run.
_PAN_FN = re.compile(r'^def\s+([A-Za-z_$][\w$]*)\s*\(([^)]*)\)', re.M)
_PAN_VAR = re.compile(r'^\s+([A-Za-z_$][\w$]*)\s+is\s+.*\bat storage\b', re.M)


def panoramix_state_vars(src: str) -> set:
    return set(_PAN_VAR.findall(src))


def source_signatures(src: str) -> set:
    """Signatures the file DECLARES, read from the text, so a file that fails to compile is still
    measured. Scoring this off the compiled ABI would have credited only the compiling systems."""
    src = P.strip_comments(src)
    out = {f"{m.group(1)}({','.join(P.split_params(m.group(2)))})" for m in _FNSIG.finditer(src)}
    for m in _PAN_FN.finditer(src):
        if not m.group(1).startswith('_'):          # _fallback carries no selector
            out.add(f"{m.group(1)}({','.join(P.split_params(m.group(2)))})")
    for u in P.split_units(src):                 # a public state variable answers a selector too,
        for m in P.split_members(u['body']):     # through the getter solc generates for it
            if m['kind'] == 'var' and m['name'] and 'public' in m['params']:
                out.add(f"{m['name']}()")
    return out


_SOLC_MSG = re.compile(r'^(?:Error|TypeError|DeclarationError|ParserError|SyntaxError)?:?\s*(.+)$')


def compile_err(src: str, version: str) -> str:
    """`evaluate.compile_src` keeps only the first line containing "Error", and a solc run that
    fails through stderr has no such line -- every heimdall failure came back as the useless
    "An error occurred during execution". Recompile here just to keep the whole message."""
    import solcx
    try:
        solcx.compile_source(src, solc_version=version, output_values=['abi'], allow_empty=True)
        return ''
    except Exception as e:
        return real_error(str(e))


def real_error(msg: str) -> str:
    """Dig the actual diagnostic out of a solcx subprocess failure."""
    if 'An error occurred' not in msg:
        return msg
    lines = [l.strip() for l in msg.splitlines()]
    try:
        body = lines[lines.index('> stderr:') + 1:]
    except ValueError:
        return msg
    for l in body:
        if l and not l.startswith(('-->', '|', '=', '^')) and not l[:1].isdigit():
            return l[:200]
    return msg[:200]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--run', required=True)
    ap.add_argument('--name', required=True)
    ap.add_argument('--dataset', default='giga300')
    ap.add_argument('--ids', default=None, help='file of contract ids, one per line')
    ap.add_argument('--novelty', default='giga300/novelty.json')
    ap.add_argument('--no-fn', action='store_true')
    ap.add_argument('--out', default='baseline_eval.json',
                    help='filename inside the run dir; change it so a subset run does not\n                          overwrite the full-corpus result')
    a = ap.parse_args()

    run, ds = Path(a.run), Path(a.dataset)
    novelty = json.load(open(a.novelty)) if Path(a.novelty).exists() else {}
    ids = ([l.strip() for l in open(a.ids) if l.strip()] if a.ids
           else sorted(d.name for d in run.iterdir() if (d / 'source.sol').exists()))

    rows = []
    for cid in ids:
        f = run / cid / 'source.sol'
        if not f.exists():
            rows.append({'id': cid, 'bucket': novelty.get(cid, {}).get('bucket'), 'produced': False,
                         'compiles': False, 'fn_compile': None, 'sel_declared': 0.0,
                         'sel_abi': 0.0, 'similarity': None, 'state_var_match': None})
            continue
        src = f.read_text(errors='ignore')
        ver = E.pick_solc(src)
        ok, abis, err = E.compile_src(src, ver)
        err = real_error(err) if ok else (compile_err(src, ver) or err)

        cdir = ds / 'dataset' / cid
        tac = (cdir / 'gigahorse.tac').read_text(errors='ignore')
        truth_src = (cdir / 'source.sol').read_text(errors='ignore')
        s2s = sig_to_selector(tac)
        want = set(s2s.values())

        abi_sigs = Q.selectors_from_abi(abis) if ok else set()
        got_abi = {s2s[s] for s in abi_sigs if s in s2s}      # ABI-compatible only if the
        got_dec = declared_selectors(src, s2s) | got_abi      # confirmed implies declared
        got_sig = exact_signature_selectors(src, s2s)
        r_dec = len(got_dec & want) / len(want) if want else None
        r_sig = len(got_sig & want) / len(want) if want else None
        r_abi = len(got_abi & want) / len(want) if want else None

        make, fns = shell_and_functions(src)
        fn_rate = None
        if not a.no_fn and make and fns:
            n_ok = sum(1 for fn in fns if E.compile_src(make(fn), ver)[0])
            fn_rate = n_ok / len(fns)

        tv = Q.state_vars(truth_src)
        ov = Q.state_vars(src) | panoramix_state_vars(src)
        rows.append({'id': cid, 'bucket': novelty.get(cid, {}).get('bucket'), 'produced': True,
                     'compiles': ok, 'error': err, 'fn_compile': fn_rate,
                     'sel_declared': r_dec, 'sig_exact': r_sig, 'sel_abi': r_abi,
                     'n_functions': len(fns), 'similarity': E.similarity(src, truth_src),
                     'state_var_match': (len(ov & tv) / len(tv)) if tv else None})
        print(f"{cid}  {'COMPILES' if ok else 'fails   '}  fn={fn_rate if fn_rate is None else round(fn_rate,2)}  "
              f"sel_dec={r_dec if r_dec is None else round(r_dec,2)}  "
              f"sel_abi={r_abi if r_abi is None else round(r_abi,2)}  {('' if ok else err[:60])}", flush=True)

    def mean(key, sub=None):
        xs = [r[key] for r in (sub or rows) if r.get(key) is not None]
        return round(statistics.mean(xs), 3) if xs else None

    from collections import Counter
    n = len(rows)
    top = Counter(re.sub(r'\d+', 'N', r['error'])[:90] for r in rows if r.get('error'))
    summary = {'system': a.name, 'contracts': n,
               'produced': sum(1 for r in rows if r['produced']),
               'compiling': sum(1 for r in rows if r['compiles']),
               'compile_rate': round(sum(1 for r in rows if r['compiles']) / n, 3),
               # An output with no functions at all compiles trivially. Both of heimdall's two
               # successes were empty shells, so the headline rate has to exclude them.
               'compiling_nonempty': (ne := sum(1 for r in rows if r['compiles'] and r.get('n_functions'))),
               'compile_rate_nonempty': round(ne / n, 3),
               'fn_compile': mean('fn_compile'), 'sel_declared': mean('sel_declared'),
               'sig_exact': mean('sig_exact'), 'sel_abi': mean('sel_abi'), 'similarity': mean('similarity'),
               'state_var_match': mean('state_var_match'),
               'top_errors': top.most_common(8)}
    if novelty:
        summary['by_novelty'] = {
            b: {'n': len(s),
                'compile_rate': round(sum(1 for r in s if r['compiles'] and r.get('n_functions')) / len(s), 3),
                'fn_compile': mean('fn_compile', s), 'sel_declared': mean('sel_declared', s)}
            for b in ('novel', 'similar', 'near-duplicate')
            if (s := [r for r in rows if r['bucket'] == b])}

    json.dump({'summary': summary, 'rows': rows}, open(run / a.out, 'w'), indent=1)
    print(f'\n==== {a.name} on {n} contracts ====')
    for k, v in summary.items():
        if k not in ('by_novelty', 'top_errors'):
            print(f'  {k:18s} {v}')
    for e, c in summary['top_errors']:
        print(f'    {c:4d}  {e}')
    for b, v in summary.get('by_novelty', {}).items():
        print(f"  {b:16s} n={v['n']:3d}  compile={v['compile_rate']}  fn={v['fn_compile']}  sel_dec={v['sel_declared']}")


if __name__ == '__main__':
    main()
