# Solidity Vulnerability (Vulnerable → Fixed) Dataset

A dataset of Solidity smart-contract **function pairs**, each showing the same
function **with a known vulnerability** and its **minimally-fixed version**, for
training/evaluating an LLM vulnerability detection-and-repair module (e.g. on top
of a decompiler).

## Files

| File | Records | Contents |
|------|---------|----------|
| `solidity_vuln_pairs.jsonl` | 678 | Full records (adds full compilable contract context) |
| `solidity_vuln_pairs_minimal.jsonl` | 678 | Just the 5 core fields |

One JSON object per line (JSONL).

## Record schema

```json
{
  "id": "reentrancy_0000",
  "vuln_type": "reentrancy",
  "pragma": "^0.8.0",
  "vulnerable": "function withdraw(uint qty) public { ... }",
  "fixed": "function withdraw(uint qty) public nonReentrant { ... }",
  "explanation": "Added a nonReentrant mutex modifier ...",
  "vulnerable_contract": "// full self-contained contract that compiles",
  "fixed_contract": "// full self-contained contract that compiles"
}
```

The minimal file omits `id`, `vulnerable_contract` and `fixed_contract`.

## Coverage (9 vulnerability types)

| vuln_type | pairs | era |
|-----------|-------|-----|
| integer_overflow | 115 | 0.4 / 0.5 / 0.6 (pre-0.8) |
| front_running (TOD) | 96 | 0.8 |
| frozen_ether | 83 | 0.8 |
| reentrancy | 83 | 0.8 |
| denial_of_service | 79 | 0.8 |
| unchecked_call | 69 | 0.8 |
| access_control | 56 | 0.8 |
| timestamp_dependence | 52 | 0.8 |
| delegatecall | 45 | 0.8 |
| **Total** | **678** | |

## Guarantees

- **Every `vulnerable_contract` and `fixed_contract` compiles** under the solc
  version in its `pragma` (checked with solc 0.4.26 / 0.5.17 / 0.6.12 / 0.8.26).
  Records that did not compile on either side were dropped.
- **Pairs are unique** (deduplicated on the `(vulnerable, fixed)` text).
- **Fixes are minimal** — only what is needed to remove the vulnerability.
- **Era-aware** — integer-overflow examples use pre-0.8 Solidity (where overflow
  is not auto-checked); the rest use 0.8.

## How it was built

Synthetic generation from real-world vulnerability patterns (the "synthetic
injection" approach): each type has several structural templates (withdraw,
ERC-20 transfer, crowdsale, staking, proxy, lottery, etc.), parameterised over
pools of contract/variable/function names to produce varied, realistic pairs.
Every pair is then compiled on both arms and only compiling pairs are kept.

Regenerate or extend:
```bash
python3 generate.py     # -> out/_raw_records.json
python3 finalize.py     # dedup + compile-check -> out/*.jsonl
```

## Notes / honest caveats

- These are **synthetic** patterns, not mined from audit reports. They are ideal
  for teaching the model the canonical vulnerable→fixed transformations and for
  augmentation. To complement them, mix in real audit findings from
  Code4rena / Sherlock and the SWC Registry / SmartBugs for distribution realism.
- `vulnerable` is labelled by **construction** (we injected the pattern), not by
  running a detector over it.
- The fix shown is **one** valid remediation; some bugs have several (e.g.
  reentrancy via CEI reorder *or* a nonReentrant guard — both appear in the set).
