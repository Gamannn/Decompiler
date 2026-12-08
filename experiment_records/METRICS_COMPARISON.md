# Metrics comparison

All numbers were re-scored on 14 Oct from saved outputs (`evidence/all_scores.json`,
`evidence/stages_285.json`) unless tagged [log] or [CLAUDE.md]. **success** = compiles and has at least one
function. Tables are kept separate on purpose. **Never add, average or compare numbers across tables.**
Different datasets, different tuning status.

## Table A: 285 test set. IN-SPLIT for repair since 30 Sep (rules were tuned on these contracts)

The same raw generations feed every row (round 6 = `adapters/v6`, round 8 = `runs/v8/adapter` with
`--chunk-budget 7600`). Solc is chosen by `evaluate.pick_solc`. Full chain = rules + single-window model repair
(+ multi-location model repair for fix8).

| pipeline | output dirs | rules: r6 / r8 / union | full chain r6 (clean) | r8 (clean) | **union (clean /233)** | net regressions vs control |
|---|---|---|---|---|---|---|
| raw generation | `giga300_v{6,8}` | — | ok 89, success 86 (60) | ok 89, success 83 (54) | — | — |
| 2 Oct (pre-tuning) | `giga300_v6_rep8`, `giga300_v8_rep` | — | 148 (116) | 136 (101) | **172 = 60.4% (134)** | — |
| **control / baseline** (rules of 5 Oct, re-run 8 Oct) | `*_base_rep[_llm]` | 131 / 119 / 151 | 147 (115) | 136 (101) | **171 = 60.0% (133)** | — |
| fix4 | `*_fix_rep4[_llm]` | 134 / 120 / — | 150 (118) | 136 (100) | 174 (136) | 0 (b05_066 lost, regained at fix6) |
| fix5 | `*_fix_rep5[_llm]` | 136 / 122 / — | 152 (119) | 138 (102) | 176 (137) | 0 |
| fix6 | `*_fix_rep6[_llm]` | 136 / 122 / — | 153 (120) | 139 (103) | **177 = 62.1% (138)** | 0 |
| fix7 | `*_fix_rep7[_llm]` | 136 / 122 / — | 153 (120) | 141 (105) | **177 = 62.1% (138)** | 0 |
| **fix8** | `*_fix_rep8[_llm]` | 136 / 122 / 157 | **161 (128)** | **151 (114)** | **187 = 65.6% (147 = 63.1%)** | 0 |
| **fix9a** (EXP-19: variable/function collision renames the variable) | `*_fix9a[_llm]` | 136 / 122 / 157 | **162 (129)** | 151 (114) | **188 = 66.0% (148 = 63.5%)** | 0 vs fix8 |
| fix9a + iterative (EXP-24) | `*_fix9a_iter` | — | 168 (135) | 159 (122) | **193 = 67.7% (153 = 65.7%)** | 0 vs fix9a |
| **declpass + fix9a** (EXP-25) | `*_declpass_fix9a` | 174 / 178 / — | **180 (145)** | **180 (139)** | **210 = 73.7% (167 = 71.7%)** | 0 union; v6 −2, v8 −1 per-round |
| declpass2 + fix9a (EXP-26: contract-type + dedup) | `*_declpass2_fix9a` | 148 / 142 / — | 178 (140) | 181 (138) | 212 = 74.4% (166 = 71.2%) | **4 union vs EXP-25**; +6 gains, −4 regressions |

fix9a vs fix8 automatic flags (`indep_eval/results_fix9a_285`):
- round 6: unacceptable 15 -> 8, selector breaks 10 -> 4;
- round 8: unacceptable 11 -> 11, selector breaks 4 -> 4.

The +1 (b05_188) is labelled drift. These are the first `score.py` flag counts for the 285.

Semantic fidelity of the fix8 gains (18 per-round gains) [CLAUDE.md, re-checked 14 Oct]: 6 faithful, 9 drift,
3 unacceptable. With the 3 unacceptable gains removed: union 186 (clean 146). With faithful gains only: 181
(clean 141) [CLAUDE.md].

Two notes:
- The control (171) and the 2 Oct run (172) differ by one round-6 contract. The control's `merged_variant`
  imported the already-edited `decompile.py` [CLAUDE.md 9 Oct]. Both figures are kept (D-02).
- `ok` counts (empty shells included) are 5–7 higher. Example: fix8 union ok = 192. Do not mix ok and success.

Earlier single-system figures on the 285 (not comparable to the fix-series rows because of different models or
repair code):

| system | ok/285 | success/285 | clean success /233 | source |
|---|---|---|---|---|
| Round 3 + rules + model repair (26 Sep) | 129 = 45.3% | 126 | 94 (ok 97 = 41.6%) | `giga300_final` |
| Panoramix / heimdall / heimdall+resolve | 1 / 2 / 2 | 0 / 0 / 0 | — | [log] `baselines/comparison.json` |
| Declaration pass only, raw -> dp (6 Oct, model-assisted) | v6 113, v8 117 | v6 110, v8 111 | — | [log] `dp_285_v*.log` |
| Oracle ceiling | 83.2% | — | 82.4% | [CLAUDE.md] |

SmartHalo is reported only on 73 contracts: 13/73 = 17.8% vs ours 27/73 [log] `baselines/comparison_73.json`.

## Table B: dev68 (validation set). NOT independent: 15 exact duplicates of 285 contracts

Same raw generations in both arms. Baseline = pre-fix4 code (`indep_eval/code_base`), fix8 = `indep_eval/code_fix8`.

| subset | n | r6 base -> fix8 | r8 base -> fix8 | **union base -> fix8** |
|---|---|---|---|---|
| all dev68, full chain | 68 | 33 -> 35 | 35 -> 35 | **44 -> 44** |
| independent (maxJ < 0.30) | **22** | 13 -> 13 | 12 -> 12 | **15 -> 15** |
| fix9a vs fix8, full chain | 68 / 22 | 35 -> 35 | 35 -> 35 | 44 -> 44 / 15 -> 15 (r8 b01_198 coverage 0.889 -> 1.0; unacceptable 2 -> 1) |
| all dev68, rule stage only | 68 | 28 -> 28 | 28 -> 27 | — |
| independent, rule stage only | 22 | 11 -> 10 | 10 -> 9 | — |

Error-instance metrics on all 68 [log] (`indep_eval/smoke_dev68_results/aggregate.json`):

| metric | base | fix8 |
|---|---|---|
| sibling-scope instances resolved | 6/122 = 4.9% | 56/122 = 45.9% |
| sibling-scope contracts fully resolved | 3/21 | 5/21 |
| common-error instances resolved | 6/124 | 6/124 |
| common-error contracts fully resolved | 6/20 | 6/20 |

Instance gains concentrate in a few contracts. Report at contract level.

Model-generation comparisons on dev68 (full chain unless noted):

| model | raw | full chain |
|---|---|---|
| round 3 (`model_v3`, `model_v3_llm`) | 22 | 30 |
| round 6 | 21 | 33 (`dev_v6_rep_cmp`) |
| round 7 | 14 | — |
| round 8 | 15 | 35 (`dev_v8_rep`) |
| round 9 single | 21 | 28 |
| round 9 chunked | 23 | 31 |
| merged v6+v8 adapter, single | 18 | 31 |
| merged v6+v8 adapter, chunked | 16 | 29 |
| union r6 ∪ r8 | — | 44 |
| union r9 single ∪ r9 chunked | — | 35 |

## Table C: independent pilot. 10 primary contracts, outside every corpus [log]

Source: `indep_eval/results_pilot_primary/{aggregate.json,per_contract.csv,review_labels.csv}`. Max 4-gram Jaccard
vs the corpus is ≤ 0.185. 5 of the 10 are Solidity 0.8 bridges.

| metric | baseline | fix8 |
|---|---|---|
| round 6 success | 0/10 | 1/10 (pa_b6x_1014, **unacceptable**: selector lost) |
| round 8 success | 0/10 | 1/10 (pa_b6x_1014, **drift**) |
| **union success** | **0/10** (Wilson 0–0.28) | **1/10** (Wilson 0.02–0.40), McNemar p = 1.0 |
| regressions | — | 0 |
| common-error contracts fully resolved | 0/4 | 0/4 |
| sibling-scope contracts fully resolved | 0/4 | 1/4 (the unacceptable compile) |
| faithful improvements | — | **0** |
| run set of 16 (with 6 family duplicates), union | 0/16 | 1/16 |
| **fix9a** (EXP-19) vs fix8 | — | union 1 -> 1; pa_b6x_1014 r6 coverage 0.917 -> 1.0, **unacceptable -> drift**; faithful improvements still 0 |

Evaluator caveat: `pick_solc` sends `^0.8` pragmas to 0.4.26 (EC-03). The same applies to both arms. Recompiled
with 0.8.26, the bridges still compile 0/5.

## Table D: batch7 independent (59 contracts, max 4-gram Jaccard < 0.30 vs all 1,975 corpus contracts)

Source: `indep_eval/batch7/ids_indep59.json`. Era: 55/59 are 0.4.x (2 are 0.3.x, 2 are 0.5.x). maxJ median
0.146 (near the 0.14 null), max 0.293. Same raw generations in both pipeline variants. Adapters: `adapters/v6`
and `runs/v8/adapter` (`--chunk-budget 7600`), greedy decoding.

| pipeline | v6 | v8 | **union** |
|---|---|---|---|
| fix9a (rules + standard model repair) | 10/59 | 8/59 | **14/59 (23.7%)** |
| fix9a + iterative (EXP-24) | 11/59 | 8/59 | **15/59 (25.4%)** |
| **declpass + fix9a** (EXP-25) | 13/59 | 10/59 | **16/59 (27.1%)** |

Regressions: 0 union in all rows vs the row above. declpass v8 lost b7_contract_1135 (v6 gained it).
The only iterative-specific gain is b7_contract_1044 (v6). declpass union gains: b7_contract_1073, b7_contract_1163.

## Table E: Quality metrics for declpass + fix9a (EXP-25), the best result

Measured 18 Nov on the 285 in-split outputs. Signature/selector recovery compares ABI of compiling
output against ABI of original source. 4-gram Jaccard measures token-level similarity to original.

### Per-round (285 in-split)

| metric | v6 declpass | v8 declpass |
|---|---|---|
| Compile rate (ok) | 181/285 = 63.5% | 180/285 = 63.2% |
| Success (non-degen) | 180/285 = 63.2% | 180/285 = 63.2% |
| Functions recovered | 2,785 (avg 15.4) | 2,852 (avg 15.8) |
| Signature recovery (name) | 2,544/2,738 = 92.9% | 2,621/2,772 = 94.6% |
| Selector recovery (name+types) | 2,539/2,742 = 92.6% | 2,615/2,777 = 94.2% |
| Mean 4-gram Jaccard vs original | 0.126 | 0.128 |

### Union (285 in-split)

| metric | value |
|---|---|
| Union success | 210/285 = 73.7%, clean 167/233 = 71.7% |
| Functions recovered (best per contract) | 3,402 (avg 16.2) |
| Signature recovery (name) | 3,049/3,236 = 94.2% |
| Selector recovery (name+types) | 3,043/3,242 = 93.9% |
| Mean 4-gram Jaccard | 0.146 (null 0.14) |

### Batch7 independent (59 contracts)

| metric | v6 | v8 | union |
|---|---|---|---|
| Compile rate | 13/59 = 22.0% | 10/59 = 16.9% | 16/59 = 27.1% |
| Functions recovered | 360 (avg 27.7) | 221 (avg 22.1) | 399 (avg 24.9) |

Signature/selector recovery not available for batch7 (original sources not in matching path).

## Verification of the numbers quoted in the request

| claim | verified? | evidence |
|---|---|---|
| Baseline 171/285 combined | **yes**, as the 8 Oct control. The 2 Oct pre-tuning union is 172 (D-02) | `giga300_v{6,8}_base_rep_llm` |
| fix6 / fix7 177/285 combined | **yes**, both 177 (clean 138) | `*_fix_rep6_llm`, `*_fix_rep7_llm` |
| fix8 187/285, clean 147/233 | **yes** | `*_fix_rep8_llm` |
| Development set 15 -> 15 | **yes**, but only for the **independent 22** of dev68. All 68: 44 -> 44 | `val_dev_*` |
| Pilot: 10 deduplicated, 0 -> 1, no confirmed faithful gain | **yes** | `results_pilot_primary/` |
