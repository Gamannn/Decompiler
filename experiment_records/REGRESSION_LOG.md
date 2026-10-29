# Regression log

A regression is a contract (or metric) that was good before a change and bad after it, on the same data
and evaluator. Entries are per contract wherever the evidence allows. "Preserved" = whether
earlier improvements survived the change. Tags: [re-scored] 14 Oct, [log], [CLAUDE.md].

| ID | date | change | data | regression | evidence | resolution | improvements preserved? |
|---|---|---|---|---|---|---|---|
| R-01 | 30 Sep | broadened `emit` rule | 285, rules | **−10 contracts**: the rule matched every valid emission [CLAUDE.md] | not saved | reverted | yes, after revert |
| R-02 | 30 Sep | function -> event conversion | 285, rules | produced `event X(...) external;` [CLAUDE.md]; contract count not recorded | not saved | fixed | Not recorded |
| R-03 | 29 Sep | round 7 training (prompt trimming) | dev68 raw | 22 -> 14 vs round 3; per-function compile 0.659 -> 0.536; signature coverage 1.00 -> 0.93 [re-scored / CLAUDE.md] | `outputs/dev_v7` | abandoned | n/a (model not adopted) |
| R-04 | 2 Oct | round 8 vs round 6 | 285, full chain | success 148 -> 136; clean 116 -> 101; McNemar p ≈ 0.07 [re-scored / CLAUDE.md] | `giga300_v6_rep8`, `giga300_v8_rep` | kept only as an ensemble member | yes: the union (172) keeps every round-6 success |
| R-05 | 8 Oct | fix4 (merge + `pick_main`) | 285, full chain | **b05_066** lost in both rounds [re-scored] | `stages_285.json` | fix6: never save a merged-but-failing partial; recovered | yes from fix6 onward |
| R-06 | 9 Oct (found) | fix4 `pick_main` in the merge path | dev68, rule stage | **b02_118** (J = 0.09, independent) compiles under the old rules, fails under fix8, both rounds [re-scored] | `val_dev_v{6,8}_{base,fix8}/repair.json` | **open**: model repair recovers it, so the full chain hides it (EC-18) | full chain yes; rule stage no |
| R-07 | 8 Oct | fix4 rules | 285, semantic | b05_098 round 8 cov_main 1.0 -> 0.0. **Not a real regression**: scorer artefact, the fix4 output is more faithful | `stages_285.json` | logged as EC-15 | yes |
| R-08 | 9 Oct | fix8 multi stage | 285, semantic | 3 unacceptable gains: round 8 b04_138, b05_041 (public selectors changed), b05_165 (withdrawal deleted). They were failures before, so these are new damaged successes, not lost compiles | CLAUDE.md 9 Oct; 14 Oct header diff | **open**: proposed gates G1 / G3 | compile yes; semantic no |
| R-09 | 9 Oct | fix8 multi stage | 285, semantic | drift in 9 gains, e.g. b04_136 drops `emit Approval`, b04_186 drops 2 of 4 `Bid` args, b05_125 discards a return value [CLAUDE.md] | CLAUDE.md 9 Oct | accepted as drift and labelled | compile yes |
| R-10 | 14 Oct | fix8 on the pilot | pilot10 | the only gain (pa_b6x_1014) is unacceptable in round 6 and drift in round 8; 0 compile regressions [log] | `results_pilot_primary/review_labels.csv` | logged as EC-01 / EC-02 | yes (0 compile losses) |
| R-11 | pre-existing rule (in both arms) | drop-duplicate rule | 285, dev, pilot | selectors deleted in compiling files: 6 on the 285 (round 6; all 6 also compile in the control arm), dev b01_198 (base arm not checked), pilot pa_b6x_1014 (compiles only under fix8); locals with initializers deleted in b04_174, b04_184, b05_011 [re-scored 14 Oct] | `repair.json` in each rule dir | function-deletion part **resolved in fix9a** (EXP-19, 0 regressions); redeclared locals (EC-11) still open | n/a: present in the baseline too |
| R-12 | pre-existing | library synthesis | 285 | `safeSub` written as `a0 + a1` in b04_130, b05_092 (both rounds) and b05_185 (round 8; fix4 rule gain) | final `source.sol` files | **open** (EC-13) | n/a |
| R-13 | 8 Oct | control re-run vs 2 Oct run | 285 | round 6 148 -> 147 (union 172 -> 171) with nominally the same rules. Cause: the control imported the edited `decompile.py` [CLAUDE.md] | `giga300_v6_rep8` vs `giga300_v6_base_rep_llm` | kept as discrepancy D-02 | n/a |
| R-14 | 14 Oct | fix9a (EXP-19) vs fix8 | 285, dev68, pilot10 | **none**: 0 per-round compile losses at rule stage and full chain, 0 coverage drops; automatic flags only improved | `indep_eval/results_fix9a_*`, `evidence/fix9a/fix9a_results.json` | — | **yes**: every fix8 success kept |

## Changes verified to have 0 net per-contract regressions (full chain, 285, vs the 8 Oct control) [re-scored]
fix4 (with b05_066 lost and then regained at fix6), fix5, fix6, fix7, fix8. On dev68 (full chain, base vs fix8):
0 regressions. On pilot10: 0 regressions.
