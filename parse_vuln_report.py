#!/usr/bin/env python3
"""Parse vuln_report.json into a detailed CSV.

Usage:
    python parse_vuln_report.py vuln_report_v2.json -o vuln_detailed_285.csv
"""
import argparse, csv, json, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('report', help='path to vuln_report.json')
    ap.add_argument('-o', '--out', default='vuln_detailed_285.csv')
    args = ap.parse_args()

    with open(args.report) as f:
        data = json.load(f)

    contracts = data.get('contracts', data)
    if isinstance(contracts, dict) and 'summary' in data:
        contracts = data['contracts']

    rows = []
    for contract_name, cr in sorted(contracts.items()):
        n_found = cr.get('vulnerabilities_found', 0)
        n_safe = cr.get('safe_functions', 0)
        n_applied = cr.get('fixes_applied', 0)
        still_ok = cr.get('still_compiles', True)

        findings = cr.get('findings', [])
        if not findings:
            rows.append({
                'contract': contract_name,
                'function': '',
                'vuln_type': 'none',
                'explanation': 'No vulnerabilities detected',
                'fix_status': '',
                'still_compiles': still_ok,
                'total_vulns': 0,
                'total_safe': n_safe,
                'total_fixes_applied': 0,
            })
        else:
            for finding in findings:
                orig = finding.get('original', '')
                fixed = finding.get('fixed', '')
                if orig == fixed:
                    fix_status = 'no_change'
                else:
                    fix_status = 'proposed'
                rows.append({
                    'contract': contract_name,
                    'function': finding.get('function', finding.get('name', '')),
                    'vuln_type': finding.get('vuln_type', ''),
                    'explanation': finding.get('explanation', ''),
                    'fix_status': fix_status,
                    'still_compiles': still_ok,
                    'total_vulns': n_found,
                    'total_safe': n_safe,
                    'total_fixes_applied': n_applied,
                })

    fields = ['contract', 'function', 'vuln_type', 'explanation',
              'fix_status', 'still_compiles', 'total_vulns',
              'total_safe', 'total_fixes_applied']
    with open(args.out, 'w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    print(f'Wrote {len(rows)} rows to {args.out}')
    types = {}
    for r in rows:
        t = r['vuln_type']
        if t and t != 'none':
            types[t] = types.get(t, 0) + 1
    print(f'Vuln types: {dict(sorted(types.items(), key=lambda x: -x[1]))}')
    print(f'Contracts: {len(contracts)}')
    print(f'Total findings: {sum(1 for r in rows if r["vuln_type"] not in ("none", ""))}')

if __name__ == '__main__':
    main()
