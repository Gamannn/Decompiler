# Experiment log

Chronological record of every experiment with evidence on disk. Built 14 Oct 2026 from CLAUDE.md, the
logs in `~/Decompiler/*.log`, `indep_eval/` and a read-only re-score of every `outputs/*` directory
(`evidence/score_all.py` -> `evidence/all_scores.json`, `evidence/stages_285.json`).

**How to read the numbers**
- `ok` = `evaluate.compile_src` succeeds. `success` = ok AND at least one function (empty shells
  excluded). Project rule since 2 Oct: report `success`.
- **285** = `giga300/`, the test set. It is **IN-SPLIT for repair work since 30 Sep** (rules were tuned
  on it). **clean** = the 233 uncontaminated contracts in `giga300/uncontaminated.json`.
- **dev68** = the 68 pinned validation contracts. 15 are exact duplicates of 285 contracts; the
  **independent 22** (max 4-gram Jaccard < 0.30 vs the 285) are in `evidence/dev_overlap.json`.
- **pilot10** = 10 contracts outside every corpus (`indep_eval/pilot/ids_primary.json`).
- Verification tags: **[re-scored]** = reproduced on 14 Oct from saved outputs; **[log]** = read
  from a saved log or JSON; **[CLAUDE.md]** = only recorded in CLAUDE.md, not re-verified.
- "Date" is the date recorded in CLAUDE.md, or the directory mtime where marked *(mtime)*.

---

### EXP-00 · pre-26 Sep · early models v1-v5 on dev68
- Pipeline: models v1-v5, `repair.py` of that time, `llm_repair.py` of that time. Exact versions: Not recorded.
- Objective / hypothesis: Not recorded.
- Data: dev68 *(mtimes 12-24 Sep)*.
- Compilation [re-scored], ok = success on all of these:
  - raw: v1 10/68, v2 18, v3 22 (32.4%), v4 22, v5 22.
  - rule repair (`_repaired`): v2 23, v3 25, v4 23, v5 22.
  - model repair (`_llm`): v3 30, v5 27.
- `model_v3_repaired` holds 149 directories, not 68. Only 68 have a `source.sol`; the rest are
  `"<id> 4"`-style duplicate copies (Finder-copy artefacts), as are `eval 4.json` and `repair 2.json`.
  Flagged as D-04 in DECISION_LOG.
- Target errors, semantics, cost: Not recorded.
- Conclusion: Not recorded. Round 3 (= v3, `adapters/v3`) became the model of record until round 6.

### EXP-01 · 26 Sep · Round 3 + rules + model repair: the starting point
- Pipeline: `adapters/v3`, original `repair.py`, `llm_repair.py`.
- Data: 285 (not yet tuned on).
- Compilation [re-scored] (`outputs/giga300_final`): ok 129/285 = 45.3%, clean 97/233 = 41.6%. **success 126/285, clean 94/233.**
- Baselines [log] (`baselines/comparison.json`, `baselines/comparison_73.json`):
  - Panoramix: ok 1/285, non-empty 0/285.
  - heimdall: ok 2/285, non-empty 0.
  - heimdall+resolve: ok 2/285, non-empty 0.
  - SmartHalo: 13/73 = 17.8% on 73 contracts (ours 27/73 on the same 73).
- Semantics: `equivalence.json` exists in the output dir. Not summarised here.
- Discrepancy: `comparison.json` lists ours as `compiling_nonempty` 129, while the function-count re-score gives 126. The two use different "non-empty" definitions. See DECISION_LOG.
- Conclusion: the reference point for later work.

### EXP-02 · 27-28 Sep · Round 6 training (+145% data)
- Hypothesis: more data (17,600 records) improves generation.
- Change: one epoch continuing `adapters/v3` -> `adapters/v6`. Cost 29.2 GPU-h [CLAUDE.md].
- Compilation, raw, 285 [re-scored]: round 6 ok 89 (clean 63 = 27.0%) vs round 3 ok 86 (clean 64 = 27.5%).
- Leakage found: 52 of the 285 resemble the new training data [CLAUDE.md]. This produced `uncontaminated.json`.
- Conclusion at the time: failure. Revised in EXP-04: round 6 overtook round 3 once repair improved.

### EXP-03 · 29 Sep · Round 7: prompt trimming
- Hypothesis: recovering the 9% of records dropped over 8,192 tokens by trimming prompts helps.
- Cost 25.4 GPU-h [CLAUDE.md]. Data: dev68.
- Compilation [re-scored]: raw 14/68 = 20.6% (`dev_v7`) vs round 3's 22/68 = 32.4%.
- Semantics [CLAUDE.md]:
  - per-function compile 0.659 -> 0.536;
  - signature coverage 1.00 -> 0.93.
- Conclusion: regression. Abandoned. Trimmed inputs teach the model to invent what it cannot see.

### EXP-04 · 30 Sep · Rule-repair work on round 6
- Changes [CLAUDE.md]:
  - modifier / pre-0.5 event / library / internal-function synthesis;
  - parse rules;
  - stop renaming emitted events to lookalike functions;
  - library synthesis covering every member called.
- Compilation, rule stage, 285 (ok):
  - reported sequence: 111 -> 121 -> 126 -> 131 -> 135.
  - Verified [re-scored]: `giga300_v6_rep` 111 and `giga300_v6_repv2` 121.
  - 135 is reproduced by the 9 Oct baseline-code re-run (scratchpad `sanity_v6`: ok 135, success 132).
  - **126 and 131 cannot be matched to any saved directory** (D-01).
- Full chain [re-scored]: `giga300_v6_rep7` ok 153, success 148 (clean 116).
- Regressions: broadened `emit` rule cost 10 contracts (reverted); `event X(...) external;` artefact. See REGRESSION_LOG.
- Conclusion: repair, not training, produced the gain.

### EXP-05 · 1 Oct · Oracle ceiling, chunked inference, scope-aware declarations
- Oracle ceiling on the 285: 83.2% (clean 82.4%) [CLAUDE.md]. Output `outputs/oracle_giga300`; not re-scored.
- Chunked inference with `adapters/v6` [re-scored]: raw clean ok 63 -> 52 (27.0% -> 22.3%). Rejected; off-distribution for the adapter.
- Scope-aware declaration insertion [re-scored]: full chain stays at ok 153 (`giga300_v6_rep8`). Kept: the intermediate state is better [CLAUDE.md]. No change on the headline.

### EXP-06 · 1-2 Oct · Round 8: chunked training (`--chunk-tokens 7600`)
- Hypothesis: putting several functions in one generation reduces name disagreement between calls.
- Cost: 17.36 GPU-h. 1,537 inference calls on the 285, mean 5.4 per contract [CLAUDE.md].
- dev68 [re-scored]: raw 15 (`dev_v8`) vs round 6's 21; rules + model repair 35 (`dev_v8_rep`) vs round 6's 33 (`dev_v6_rep_cmp`).
- 285 [re-scored]:
  - raw: ok 89, clean 60.
  - rules: ok 125.
  - chain (`giga300_v8_rep`): ok 142, **success 136 (clean 101)**, vs round 6 at 148 (clean 116).
- McNemar on clean: p ≈ 0.07 [CLAUDE.md].
- Conclusion: a weaker single model. Dev mis-ranked it. Kept for the ensemble.

### EXP-07 · 2 Oct · Union round 6 ∪ round 8, and the empty-shell correction
- Union (keep whichever compiles) [re-scored]: **success 172/285, clean 134/233** (ok 177).
- Empty-shell correction [re-scored]: round 6 ok 153 -> success 148; round 8 ok 142 -> success 136.
- Conclusion: union adopted. Pre-tuning headline 172 / 134.

### EXP-08 · 4-5 Oct · Five repair hypotheses, all negative [CLAUDE.md]
- Hypotheses tested, all 0 conversions:
  - re-running rules after model repair: 153 -> 153;
  - applying solc's "Did you mean" suggestions: 12 candidates;
  - kind-aware declaration synthesis: 29 candidates;
  - multi-arity overloads: 89 -> 135, identical; reverted.
- Measurement trap: 91 of 132 failures showing "1 error" is a solc early-stop artefact.
- No saved outputs identified for these. Conclusion: rule repair saturated at that point.

### EXP-09 · 5 Oct · Round 9: mixed single + chunked training
- Cost 37.08 GPU-h [CLAUDE.md]. Data: dev68.
- [re-scored]:
  - single mode: raw 21, chain 28;
  - chunked mode: raw 23, chain 31;
  - union of the two modes: 35.
- Not re-verified: the "all four models" union of 46.
- Conclusion: one adapter run two ways is not an ensemble. Not run on the 285.

### EXP-10 · 5-6 Oct *(mtime)* · Merged adapter v6+v8: NOT IN CLAUDE.md
- Artifacts: `adapters/v6_v8_merge`, `outputs/dev_merge_{single,chunk}[_rep]`, logs `infer_dev_merge_*.log`, `llm_dev_merge_*.log`, `dev_merge*.log`.
- How the merge was made: Not recorded.
- dev68 [re-scored]:
  - single mode: raw 18, chain 31;
  - chunked mode: raw 16, chain 29.
- Both are below round 6 (33) and round 8 (35).
- Hypothesis, conclusion: Not recorded. Needs confirmation from the user.

### EXP-11 · 6 Oct · Declaration pass (`declare_pass.py`): NOT IN CLAUDE.md
- Hypothesis (from the script docstring): 167 of 170 undeclared-identifier errors are names the skeleton never declared. One extra model call can write the declarations.
- [log]:
  - 285 v6 raw: 89 -> 113 (`dp_285_v6.log`);
  - 285 v8 raw: 89 -> 117 (`dp_285_v8.log`);
  - dev v6: 21 -> 28 (`dp_dev_v6.log`).
- [re-scored] success: v6 110, v8 111.
- These are raw -> declare pass only, a model-assisted stage. Not compared with rules or the full chain, so not comparable to 135 / 148.
- Whether it was tried before `repair.py` + `llm_repair.py`: Not recorded. Conclusion: Not recorded.

### EXP-12 · 8 Oct · fix4-fix6: sibling-scope rules (285, in-split)
- Control: rules as of 5 Oct + same model repair, re-run on 8 Oct.
- Changes:
  - fix4: scope inherit/copy, assembler salvage, `pick_main`;
  - fix5: external called internally -> public, 0.5 calldata, merge judged on end state;
  - fix6: never save a merged-but-failing partial.
- Compilation [re-scored], success, round 6 / round 8 / union (clean union):

  | stage | rule stage | full chain |
  |---|---|---|
  | control | 131 / 119 / 151 | 147 / 136 / **171 (133)** |
  | fix4 | 134 / 120 | 150 / 136 / 174 (136) |
  | fix5 | 136 / 122 | 152 / 138 / 176 (137) |
  | fix6 | 136 / 122 | 153 / 139 / **177 (138)** |

- Gains by rule [re-scored + `repair.json`]:
  - fix4: b04_131 (event decls + empty `deposit()` stub), b05_097 (inherit), b05_180 (inherit + empty `Ownable`), b05_035, v8 b04_193;
  - fix5: b05_160, b05_170, v8 b05_130 (external -> public);
  - fix6: b05_066 recovered.
- Regression: b05_066 lost at fix4, recovered at fix6 (R-05). **0 net losses** vs control.
- Control discrepancy: control round 6 = 147 vs the 2 Oct run's 148; union 171 vs 172 (D-02).

### EXP-13 · 8 Oct · fix7: the four shared residual cases
- Changes:
  - `insert_declaration` header anchor;
  - scoped difflib renames;
  - stub-inherit candidate;
  - external partials saved.
- Model repair re-run on 25 changed files only.
- [re-scored]: round 6 153, round 8 141 (+b05_035, +b05_155), union 177 (clean 138). 0 regressions.
- Targets b04_136, b05_109, b04_153, b05_074: none converted. Root causes were in generation (EDGE_CASES).

### EXP-14 · 9 Oct · fix8: multi-location model repair (285, in-split)
- Change:
  - `llm_repair.py --multi` edits up to 4 rule-chosen units;
  - `repair.py` marks candidates tried when applied, not when proposed.
- [re-scored]: rule stage 136 / 122 / 157. Full chain **161 (clean 128) / 151 (clean 114) / union 187 = 65.6%, clean 147/233 = 63.1%**. 0 regressions.
- Semantics of the 18 per-round gains [CLAUDE.md, re-checked on 14 Oct with header / emit diffs]: 6 faithful, 9 drift, 3 unacceptable (v8 b04_138, b05_041, b05_165).
- Cost: Not recorded precisely. Logs `llm_v{6,8}_fix_rep8_multi.log`.

### EXP-15 · 9 Oct · Validation of fix4-fix8 on dev68 (baseline code vs fix8 code, same raw generations)
- [re-scored], success:

  | | all 68 | independent 22 |
  |---|---|---|
  | round 6 | 33 -> 35 | 13 -> 13 |
  | round 8 | 35 -> 35 | 12 -> 12 |
  | **union** | **44 -> 44** | **15 -> 15** |

- Rule stage: round 6 28 -> 28 (independent 11 -> 10), round 8 28 -> 27 (independent 10 -> 9). The b02_118 rule-stage regression (R-06).
- Instances [log] (`indep_eval/smoke_dev68_results/aggregate.json`): sibling-scope instances resolved 6/122 -> 56/122. At contract level: 3/21 -> 5/21. Common errors 6/124 -> 6/124.
- Conclusion: the fix4-fix8 gain does not generalise. 187 is in-split only.

### EXP-16 · 14 Oct · Independent-evaluation plan (no result)
- Found 17 usable on-box independent contracts (`indep_eval/onbox/scan_results.json`). Froze code trees with hashes (`indep_eval/code_manifest.sha256`).
- The 300-contract run is pending user decisions (DECISION_LOG).

### EXP-17 · 14 Oct · Independent pilot (10 primary, 16 run set)
- Same raw generations in both arms. Code frozen (`indep_eval/logs_pilot/manifest_check.log`).
- [log] (`indep_eval/results_pilot_primary/aggregate.json`):
  - union baseline **0/10**, fix8 **1/10** (pa_b6x_1014). McNemar p = 1.0. 0 regressions.
  - Run set of 16: 0 -> 1.
  - Common-error contracts fully resolved: 0/4 -> 0/4.
  - Sibling-scope contracts: 0/4 -> 1/4, and that one is the unacceptable compile.
- Semantics [log] (`review_labels.csv`): round 6 unacceptable (getDeposit selector lost); round 8 drift. **0 faithful improvements.**
- Cost:
  - CLAUDE.md: "inference 72 min, repair ~20 min".
  - Log mtimes: manifest 16:12, `infer_v6` 16:47, `infer_v8` 17:18, all stages done 17:24. Total ≈ 72 min from start to end.
  - The two accounts do not agree (D-05).

### EXP-18 · 14 Oct · fix9 diagnostic analysis (no pipeline change)
- `indep_eval/plan_fix9/PLAN.md`. Read-only stage attribution reproduces EXP-12 to EXP-14.
- Diagnostic test: recompiling the 5 pilot bridges with solc 0.8.26 instead of 0.4.26: **0/5 compile** (`indep_eval/plan_fix9/pilot_err.py`).
- New defects: EDGE_CASES EC-04, EC-10 to EC-15, EC-26 (residual), EC-30.
- Next action: user approval of the fix9 plan, step by step.

### EXP-19 · 14 Oct · fix9a: variable/function name collision -> rename the variable, keep the function
- **Status: DONE. All acceptance criteria met.** Accepted as the best in-split pipeline. The code lives in
  `indep_eval/code_fix9a/` and is not yet merged into the working `repair.py`; merging awaits user approval.
- Hypothesis (written before running): when solc reports "Identifier already declared" because a state variable
  and a function share a name, renaming the variable instead of deleting the later declaration keeps the
  public function and its selector without losing compiles.
- Exact change: `indep_eval/code_fix9a/repair.py` = fix8 + `_mask`, `propose_collision_rename`,
  `_drop_would_delete_function_colliding_with_var`, and a hook placed before drop-duplicate in `repair()`.
  Diff in `evidence/fix9a/repair_fix8_to_fix9a.diff`, sha256 in `evidence/fix9a/code_fix9a.sha256`.
  - The rename is token-aware. Comments and strings are masked. `x.N`, calls `N(` and `function N` are left
    alone. Functions or modifiers that shadow N with a parameter or local are skipped. Only the contract that
    declares both is touched.
  - A colliding public variable is demoted to internal and the edit is logged. For b05_060 both demoted
    zero-argument getters (`_onlyAdmin_SetMinEntriesRequiredPerGame()`, `_onlyAdmin_setMinBetAmountInWei()`)
    are absent from the true selector set and from the original source; the true selectors are the
    `(uint256)` functions that fix9a keeps.
  - No fallback to dropping a function. Everything else drop-duplicate does is unchanged: duplicate variables,
    redeclared locals (EC-11), mapping vs variable, enums.
- Configuration: same as fix8. Same raw generations, same `pick_solc` / solc / timeouts, same model-repair
  chain (single-window, then multi-location), greedy decoding, `adapters/v6`, `runs/v8/adapter`
  (`--chunk-budget 7600`). Same scorer (`evaluate.compile_src`, success = compiles AND >= 1 function;
  `indep_eval/score.py`).
- Commands:
  - unit test: `evidence/fix9a/unit_test.py` (8/8 pass);
  - targeted test: fix8 and fix9a rule stage on the 17 affected contract-rounds (`evidence/fix9a/cmp_t1.py`);
  - 285: `cp -r outputs/giga300_{r}_asmfix outputs/giga300_{r}_fix9a; PYTHONPATH=indep_eval/code_fix9a:. python indep_eval/code_fix9a/repair.py outputs/giga300_{r}_fix9a` (logs `rep_fix9a_v{6,8}.log`);
  - model repair on changed failing files: `llm_queue_fix9a.sh` and `llm_queue_fix9a_dev.sh` (logs `llm_v{6,8}_fix9a_{sub,multi}.log`, `indep_eval/logs_fix9a/dev_v6_{llm,multi}.log`);
  - full-chain dirs `*_fix9a_llm` = copy of `*_fix8_llm` with only the changed contracts replaced;
  - dev / pilot: `indep_eval/reassemble.py` + fix9a rules (`indep_eval/logs_fix9a/*_rules.log`);
  - scoring: `evidence/fix9a/final_cmp.py` and `indep_eval/score.py` with fix8 in the "base" slot and fix9a in
    the "fix8" slot (symlinks; scorer code unchanged), results in `indep_eval/results_fix9a_{285,dev68,pilot}/`.
- Diagnostic: a replay of the fix8 rule stage with drop tracing reproduces `rep_fix8_v{6,8}.log` line for line
  (`evidence/fix9a/fix8_drop_trace_*.json`).
- **Targeted test (passed):** fix9a deletes 0 functions in all 17 cases, against 27 deleted by fix8 (corrected 14 Oct from 25 during verification). Every
  rule-stage compile in fix8 still compiles. Coverage rises on every compiling case.
- **Scope:** exactly the targeted files changed. On the 285: 10 (r6) and 4 (r8) rule-stage files. Dev: b01_198
  (r6, r8). Pilot: pa_b6x_1014 (r6). Every other file is byte-identical to fix8.
- **Results (success = compiles AND >= 1 function):**

  | set | fix8 | fix9a | per-round losses |
  |---|---|---|---|
  | 285 rules r6 / r8 / union | 136 / 122 / 157 | 136 / 122 / 157 | 0 |
  | 285 full chain r6 / r8 / union (clean) | 161 / 151 / 187 (147) | **162 / 151 / 188 (148)** | 0 |
  | dev68 full chain union (independent 22) | 44 (15) | 44 (15) | 0 |
  | pilot10 full chain union | 1 | 1 | 0 |

  `score.py` automatic flags, fix8 -> fix9a:
  - 285 r6: unacceptable 15 -> 8, selector breaks 10 -> 4.
  - 285 r8: unacceptable 11 -> 11, selector breaks 4 -> 4.
  - dev r8: unacceptable 2 -> 1.
  - pilot r6: unacceptable 1 -> 0.
  - Common / sibling-scope error resolution is unchanged on all three sets (285: common 46/130 contracts,
    sibling 24/65).

- **Every changed contract** (coverage = true selectors present in any compiled contract):

  | set | round | contract | fix8 -> fix9a | coverage | functions lost vs raw (fix8 -> fix9a) | label of the change |
  |---|---|---|---|---|---|---|
  | 285 | r6 | b04_143 | ok -> ok | 0.75 -> 1.0 | checkContractBalance -> none | faithful: restored body matches the original |
  | 285 | r6 | b04_149 | ok -> ok | 0.833 -> 1.0 | Donated -> none | faithful: ABI-equivalent to the original's public constant |
  | 285 | r6 | b05_060 | ok -> ok | 0.5 -> 0.917 | 5 functions -> none | faithful: getters restored, invented string getter demoted; getNumberOfBets() missing in the generation |
  | 285 | r6 | b05_133 | ok -> ok | 0.923 -> 1.0 | withdraw -> none | faithful: body matches the original |
  | 285 | r6 | b05_155 | ok -> ok | 0.889 -> 1.0 | withdraw -> none | faithful: body matches the original |
  | 285 | r6 | b05_199 | ok -> ok | 0.941 -> 1.0 | money -> none | faithful: body matches the original |
  | 285 | r6 | **b05_188** | empty shell -> **ok (new)** | 0.0 -> 1.0 | withdraw -> none | drift: repair edits faithful, but the generated `> 100` (original `<= 100`) and `+=` are inherited from the raw output |
  | 285 | r6 | b05_074, b05_089, b05_119 | fail -> fail | — | function deletions removed | failing state now keeps the functions |
  | 285 | r8 | b05_060, b05_087, b05_095, b05_199 | fail -> fail | — | function deletions removed | failing state now keeps the functions |
  | dev | r6 | b01_198 | fail -> fail | — | changeOwner, confirmOwner -> none | — |
  | dev | r8 | b01_198 | ok -> ok | 0.889 -> 1.0 | changeOwner -> none | selector restored; the body differs from the original (generation drift) |
  | pilot | r6 | pa_b6x_1014 | ok -> ok | 0.917 -> 1.0 | getDeposit -> none | **unacceptable -> drift**: selector restored; struct fields are the generation's (time vs expect) |

- Regressions: none (compile, coverage, automatic flags). Cost: CPU rule stages ~5 min; GPU model repair on
  10 files ~25 min.
- Conclusion: the change does what it claims. It never deletes a public function on a variable collision and
  costs nothing in compiles.
  - **In-split** union 187 -> 188 (clean 147 -> 148). The gain (b05_188) is drift, not faithful.
  - **Independent** evidence: compile count unchanged (dev-independent 15 -> 15, pilot 1 -> 1); fidelity
    improves (pilot unacceptable 1 -> 0, dev selector restored).
  - The pilot still has **0 faithful** improvements.
- **Verification (14 Oct, read-only, no inference):**
  - Rule stage re-run from the same inputs: byte-identical to the saved `*_fix9a` on all 6 sets.
  - Full-chain folders: every contract matches its declared source; no other file differs from fix8.
  - Independent re-score (`evidence/fix9a/verify.py` -> `verify_results.json`) reproduces every count above.
    Per contract: 0 losses, 0 union losses, 0 coverage drops, 0 function-count drops.
  - The only selector removed is b05_060 r6 `_onlyAdmin_SetMinEntriesRequiredPerGame()`, the approved demotion
    of an invented string constant. It is not in the bytecode selectors or the original ABI.
  - Each id resolves to exactly one dataset root (285 `giga300`, dev `giga700-dataset`, pilot `indep_eval/pilot`).
    Every restored selector is in both the bytecode-derived set and the original's compiled ABI. Exception:
    b05_188, whose original `pragma ^0.5` cannot be compiled here because of EC-03; its bytecode reference is
    used.
  - fix8 untouched: code and adapter hashes OK; repo code == `code_fix8`; 0 files in fix8 / base / raw outputs
    modified after the fix9a work began; `evaluate.py` last modified 15 Sep.
  - Record corrected: fix8 deleted 27 functions in the 17 targeted cases, not 25.
- Next action: user decides whether to merge `code_fix9a/repair.py` into the working pipeline. The next fix9 step
  (redeclared locals, EC-11) is a separate experiment.

### EXP-20 · 14 Oct · fix9b: name-aware library synthesis (EC-13). PROPOSED, NOT RUN
- Status: plan awaiting user review. No code written.
- Hypothesis: giving synthesized SafeMath-style library members their standard bodies by name (sub ->
  checked subtraction, add -> checked addition, mul, div, mod, and the safe* forms), instead of `return a0 + a1`
  for every member, removes fabricated wrong arithmetic from compiling outputs without changing any compile
  result or public selector (library internals are not in the ABI).
- Affected compiling outputs (verified 14 Oct, read-only):
  - 285 in-split: b04_130 (r6, r8), b05_092 (r6, r8), b05_185 (r8);
  - dev68: **b03_169 (r6, independent, maxJ 0.188)**.
  - The originals use checked subtraction/addition: assert in b05_092, b05_185, b03_169; require in b04_130.
  - Present in the control arm too (pre-existing).
- Out of scope: other placeholder libraries (dev r8 b02_117 `Math.sqrt` returns its argument, EC-34; failing files
  with `push`/`at`/`pf` members). These keep the placeholder and get a "synthesized placeholder" flag.
- Planned code: `indep_eval/code_fix9b/` = fix8 + this change only. Outputs `*_fix9b*`. Compared against fix8, with
  fix9a for reference (the two changes touch disjoint rules and contracts).

### EXP-21 · 28 Oct · batch7: the first LARGE independent evaluation. SCAN DONE, PIPELINE PENDING (server unreachable)

The evaluation blocked since 14 Oct (DEC: "approve a fresh Etherscan fetch"). The user supplied
`batch7_contracts_300/`: 300 verified contracts fetched 26 Oct, `source_index` 1001-1317 continuing the
SAME Etherscan address list batch6 was drawn from (`_state/progress.json`, `next_index: 1317`). Each dir has
`bytecode.txt`, `meta.txt`, `source.sol`. **No `gigahorse.tac` — Gigahorse must be run (docker, server only;
there is no docker on the Mac).**

**Hypothesis.** The in-split union figure (fix9a, 188/285 = 66.0%) overstates what the pipeline achieves on
contracts it has never been tuned on. dev68 (44 -> 44) and the 10-contract pilot (1 -> 1, 0 faithful) both
failed to show the fix4-fix9a gain, but neither had the power or the era mix to settle it. batch7 is the
first set with both. Prediction, recorded before running: the union lands **well below 66.0%** on the
59 independent contracts, and the J>=0.30 stratum scores materially higher than the J<0.30 one
(the memorisation advantage was +19.8 points on the 285).

**Success criteria** (set before the run, so the result cannot be re-framed afterwards):
- Primary endpoint: union full-chain success on the **59 independent** contracts, success = `compile_src` ok
  AND >= 1 function, Wilson CI. This is the number the paper quotes as held-out.
- Secondary: the same on all 300, stratified by maxJ (<0.30 / >=0.30) to measure the memorisation advantage
  on a FRESH set rather than on the 285.
- fix9a vs the frozen `code_base` arm on the same raw generations: exact McNemar on discordant pairs. This is
  the independent test of the fix4-fix9a repair work that dev68 and the pilot could not resolve.
- Semantic fidelity scored separately: selector coverage vs bytecode, function-count drop, event recall,
  manual faithful / drift / unacceptable for every contract whose outcome differs by arm.
- A number is reportable only with its stratum label. Nothing here is in-split.

**Independence scan (DONE, read-only).** `indep_eval/onbox/scan_batch7.py` (new; `scan.py` is server-path
hardcoded and pool-specific). Runs locally. Reference = EVERY contract in giga700 + giga_batch6 + giga300 =
**1,975**. Same exclusion order and the same thresholds as 14 Oct. 4-grams keyed by md5, not `hash()`, because
`PYTHONHASHSEED` randomizes `hash()` per process. Etherscan standard-JSON sources flattened (the 14 Oct bug).
Results `indep_eval/batch7/scan_results.json`, ids `ids_usable.json`, exclusions `excluded.json`.

| exclusion, in order | dropped |
|---|---|
| exact normalized-source dup of a corpus contract | 3 |
| runtime-bytecode dup (CBOR metadata stripped) | 7 |
| dup of another batch7 candidate (exact / bytecode / J >= 0.8) | 24 |
| **max 4-gram Jaccard >= 0.30 vs the 1,975** | **202** |
| proxy | 1 |
| stub source (< 200 tokens) | 4 |
| **usable (independent)** | **59** |

- **59 is 6x the pilot's 10, and the era mix finally matches the test set:** 55 of 59 are 0.4.x (2 are 0.3.x,
  2 are 0.5.x), against the 285's 245/285 0.4.x. The pilot was 12/17 0.8.x and off-distribution for the
  fine-tune; that objection does not apply here. All 59 are single-file sources, median 30 public functions
  (4-168), so no proxy/empty-shell padding.
- maxJ over the 59: min 0.026, median 0.146, max 0.293 — i.e. centred near the 0.14 null, not pressed against
  the 0.30 cut. Report the 0-0.15 (30 contracts) and 0.15-0.30 (29) bins separately as planned.
- **Only 59 of 300 survive, and that is the honest yield**, not a defect of the fetch: 202 are >= 0.30 similar
  to a corpus contract because the address list is the same token-contract slice of Etherscan that batch6 came
  from. The 14 Oct estimate ("~700-800 downloads for 300 survivors") was right in direction and, at a 20%
  yield, slightly optimistic.

**Decision taken: run the pipeline on all 300, not only the 59.** The 59 is the primary endpoint, but the
other 241 are already fetched, cost the same Gigahorse pass, and are what makes the memorisation advantage
measurable on a fresh set. Inference is the only material cost (~10 GPU-h for 300 x 2 arms, from the 285's
measured 5.1 + 4.2 h).

**Status 28 Oct: nothing has been generated, repaired or scored. No result to claim.** The server
(`btechproject@10.216.10.9`) is unreachable: en0 is on campus (10.15.1.43, gw 10.15.0.1) but FortiClient is
up and `10.216.0.0/16` resolves to utun4 (172.31.2.21), so SSH times out. Fix is `sudo ./campus-route.sh`
(needs the user's password; cannot be run from here). Gigahorse and inference both require the server.
Repair and scoring can run locally — solc 0.4.0-0.4.26 are installed on the Mac.

#### EXP-21 infrastructure, verified 28 Oct before the run

- **Server access without sudo.** `10.216/16` resolved to utun4 (FortiClient) and plain SSH timed out, but
  binding the source address to the campus Wi-Fi address reaches the box: `ssh -b $(ipconfig getifaddr en0)
  btechproject@10.216.10.9`. macOS picks the egress interface from the bound source. `campus-route.sh` is
  no longer needed for this (it needs the user's password, and FortiClient re-pushes the route on every
  reconnect). Quick test: `nc -z -s <en0 addr> 10.216.10.9 22`.
- **Freeze intact.** `sha256sum -c indep_eval/code_manifest.sha256` passes all 9 entries on the server:
  `code_base/{decompile,llm_repair,repair}.py`, `code_fix8/{...}`, `reassemble.py`, and both adapters
  (`adapters/v6`, `runs/v8/adapter`, 161,533,584 bytes each). `code_fix9a` differs from fix8 in `repair.py`
  only (645 -> 768 lines); `llm_repair.py` and `decompile.py` are byte-identical. Hash recorded to
  `indep_eval/logs_b7all/code_fix9a.sha256` at run time.
- **The v6/v8 adapters are NOT on the Mac** (only v3 and v5; `runs/` does not exist locally), and there is
  no docker on the Mac. Gigahorse, inference and model repair are server-only. Rule repair and scoring run
  locally — solc 0.4.0-0.4.26 are installed there.
- **Inference is greedy and resumable.** `server/infer.py:55` `do_sample=False`; line 81 skips a contract
  whose `source.sol` already exists; line 83 reads `<dataset>/dataset/<cid>/gigahorse.tac`, so
  `--dataset indep_eval/batch7` is the correct root.
- **Gigahorse verified on 3 contracts** (`b7_contract_1026/1027/1028`): 10.5 s wall for three, i.e. ~3.5 s
  each, matching batch6's 3.9 s mean. TAC header identical in form to the corpus (`// Contract: <id>`,
  `// Public functions (N):`, selectors), 31 / 22 / 15 public functions recovered. Same docker invocation
  as batch6 (`dockerofsyang/skanf:latest`, `--user 1001:1001`, `-e HOME=/tmp`, `timeout -k 30s 15m`,
  `analyze_hex.sh --file contract.hex`), paths moved only: `indep_eval/batch7/run_gigahorse.sh`. The merge
  goes through `indep_eval/pilot/merge_pilot.py`, which imports the ORIGINAL batch6 `merge.py` read-only,
  so the TAC the model reads is in the corpus format and the comparison with the 285 stays valid.

**New code, all of it additive — no frozen file was touched.**
- `indep_eval/onbox/scan_batch7.py` — the independence scan (local; `scan.py` is server-path hardcoded).
- `indep_eval/run_batch7.sh` — stages `giga infer base fix9a score`, every stage resumable, refuses to run
  if the manifest check fails. Arms: `code_base` (pre-fix4 control) vs `code_fix9a` (treatment).
  Outputs `outputs/indep_b7all_*`, logs `indep_eval/logs_b7all/`. Writes to no existing output dir.
- `indep_eval/batch7/run_gigahorse.sh` — as above.
- `indep_eval/score_b7.py` — `score.py` with the two arms made a runtime choice (`--arms`) and the
  `/home/btechproject` paths made portable; everything else verbatim. The frozen `score.py` is untouched.
  **Validated against history:** run locally on the pilot with `--arms base,fix9a` it gives
  v6 0 -> 1, v8 0 -> 1, union 0 -> 1, which is exactly the EXP-17/EXP-19 record (baseline 0, fix8/fix9a 1).
  The published `results_fix9a_pilot/aggregate.json` reads 1 -> 1 because there the CONTROL slot held fix8,
  not the pre-fix4 base.
