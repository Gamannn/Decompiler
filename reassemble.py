#!/usr/bin/env python3
"""Rebuild source.sol from a run's saved result.json files, using the current assembler.

Assembly is pure code, so an assembler fix can be applied to finished runs without
re-running the model. Usage:  python reassemble.py outputs/model_v2
"""
import json, sys
from pathlib import Path
import decompile as D

run = Path(sys.argv[1])
n = 0
for d in sorted(run.iterdir()):
    f = d / 'result.json'
    if not f.exists(): continue
    r = json.load(open(f))
    (d / 'source.sol').write_text(D.assemble(r['skeleton'], [x['solidity'] for x in r['functions']]))
    n += 1
print(f'reassembled {n} contracts in {run}')
