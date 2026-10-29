#!/usr/bin/env python3
"""Put every system's baseline_eval.json into one table.

Each row is the SAME 285 contracts scored by the SAME script, so the columns can be read
against each other. Anything measured on a different corpus does not belong here.
"""
import argparse, json, math
from pathlib import Path

COLS = [('compile_rate_nonempty', 'whole contract compiles'), ('fn_compile', 'function compiles'),
        ('sel_declared', 'selectors discovered'), ('sig_exact', 'signatures named exactly'),
        ('sel_abi', 'ABI-compatible selectors'),
        ('state_var_match', 'state vars recovered'), ('similarity', 'token sim. to source')]


def ci(p, n):
    """Wald interval; the sample is 285, so the halfwidth belongs next to every proportion."""
    return 1.96 * math.sqrt(p * (1 - p) / n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('runs', nargs='+', help='run dirs, in the order they should appear')
    ap.add_argument('--out', default='baselines/comparison.json')
    ap.add_argument('--file', default='baseline_eval.json', help='which score file to read')
    a = ap.parse_args()
    S = []
    for r in a.runs:
        d = json.load(open(Path(r) / a.file))['summary']
        d['run'] = r
        S.append(d)

    n = S[0]['contracts']
    w = max(len(s['system']) for s in S) + 2
    print(f'\nSame {n} contracts, same scoring script.\n')
    print(f"{'metric':28s}" + ''.join(f'{s["system"]:>{w}}' for s in S))
    print('-' * (28 + w * len(S)))
    for k, label in COLS:
        print(f'{label:28s}' + ''.join(
            f'{("-" if s.get(k) is None else format(s[k], ".3f")):>{w}}' for s in S))
    print()
    print(f'{"compiling contracts":28s}' + ''.join(
        f'{str(s["compiling_nonempty"]) + "/" + str(n):>{w}}' for s in S))
    print(f'{"  95% CI on that rate":28s}' + ''.join(
        f'{"+/-" + format(ci(s["compile_rate_nonempty"], n), ".3f"):>{w}}' for s in S))
    # A file with no functions compiles for free; say how many of each system's wins were that.
    print(f'{"  (empty shells excluded)":28s}' + ''.join(
        f'{str(s["compiling"] - s["compiling_nonempty"]):>{w}}' for s in S))

    buckets = [b for b in ('novel', 'similar', 'near-duplicate') if all(b in s.get('by_novelty', {}) for s in S)]
    if buckets:
        print('\ncompile rate by novelty (novel = nothing similar in training):')
        for b in buckets:
            nb = S[0]['by_novelty'][b]['n']
            print(f'  {b + " (n=" + str(nb) + ")":26s}' + ''.join(
                f'{format(s["by_novelty"][b]["compile_rate"], ".3f"):>{w}}' for s in S))

    json.dump(S, open(a.out, 'w'), indent=1)
    print(f'\nwritten to {a.out}')


if __name__ == '__main__':
    main()
