# Edge-case register

Origin: **G** = model generation, **R** = repair logic, **E** = evaluation / measurement.

Status values:
- **open**: known, no fix.
- **under investigation**: a fix is proposed in `indep_eval/plan_fix9/PLAN.md` but not implemented.
- **fixed**: code changed.
- **verified**: fixed AND re-measured with 0 regressions on the relevant set.

Facts are tagged by source; *Hypothesis* marks an unconfirmed cause; *Proposed* marks an untested fix.

Paths are relative to `~/Decompiler`. `S` = `/tmp/claude-1001/.../scratchpad`. It is session scratch and may
not persist; copies of the key evidence are in `experiment_records/evidence/`.

---

### EC-01 · pa_b6x_1014 (pilot) · round 6 · `getDeposit` function deleted · R (triggered by G)
- Root cause (verified):
  - The generation declares `Deposit[] private getDeposit;` AND `function getDeposit(uint)`.
  - solc reports "Identifier already declared".
  - The pre-existing drop-duplicate rule (present in both arms) deletes the function.
  - fix8's correct external -> public edit on `getDepositsCount` then makes the damaged file compile.
- Expected: keep `getDeposit(uint256)` and rename the private variable. Actual: compiles with 9 functions, selector `getDeposit(uint256)` missing.
- Effect: +1 compile, labelled **unacceptable**.
- Evidence:
  - `outputs/indep_pilot_v6_raw/pa_b6x_1014/source.sol` vs `outputs/indep_pilot_v6_fix8_llm/...`;
  - `outputs/indep_pilot_v6_fix8/repair.json`;
  - `indep_eval/results_pilot_primary/review_labels.csv`.
- *Proposed* (S1): rename the colliding non-public variable; never drop a public function; fall back with a `selector_loss` flag.
- Test: pilot v6 compiles with all true selectors. 285 / dev / pilot: 0 compile losses, `selectors_broken` never rises.
- **Result (EXP-19, fix9a):** compiles with getDeposit(uint256) kept, coverage 0.917 -> 1.0, unacceptable -> drift.
  The remaining drift is the generated struct. 0 regressions on 285 / dev / pilot.
- Status: **verified in fix9a** (`indep_eval/code_fix9a`); not yet merged into the working `repair.py`.

### EC-02 · pa_b6x_1014 (pilot) · round 8 · incorrect `Deposit` struct reconstruction · G (+ R drift)
- Root cause (verified against the true source):
  - The original has `struct Deposit { address depositor; uint128 deposit; uint128 expect; }`.
  - The generation invented 5 fields (`depositer, referrer, depositAmount, multiplier, date`) and used the non-existent `msg.referrer`.
  - The fix8 multi stage replaced `msg.referrer` with `msg.sender` and added the comment `// Corrected here`.
- Expected: no compile, or a compile flagged as drift. Actual: compiles, 8/8 selectors, behaviour differs.
- Effect: +1 compile, labelled **drift**.
- Evidence:
  - `indep_eval/pilot/dataset/pa_b6x_1014/source.sol:84`;
  - `outputs/indep_pilot_v8_raw/pa_b6x_1014/source.sol:12`;
  - `diff` vs `outputs/indep_pilot_v8_fix8_llm/...` (line 92).
- Correction: none by rules (generation). *Proposed*: label substitutions of environment members (`msg.*`, `tx.*`) as drift.
- Test: manual label. Status: **open**.

### EC-03 · pilot bridges (5 primary) · Solidity 0.8 compiler selection · E
- Root cause (verified):
  - `evaluate.pick_solc` regex `(\d+\.\d+)\.(\d+)` cannot parse `^0.8`, so it falls back to 0.4.26.
  - Bare-minor pragmas: 0/285, 0/dev68, 5/16 pilot outputs for round 6 and 8/16 for round 8.
  - The same evaluator is used in both arms.
- Expected: 0.8.26. Actual: 0.4.26 and a misleading error.
- Effect on compilation: **none**. Tested 14 Oct: recompiling with 0.8.26 gives 0/5.
- Also affects `^0.5` (found during EXP-19 verification): the ORIGINAL source of b05_188 (`pragma solidity ^0.5;`)
  is compiled with 0.4.26 and fails, so its reference selectors come from the bytecode only. Model outputs with
  `^0.5.12`-style pragmas are unaffected.
- Evidence: `evaluate.py:26-45`; `indep_eval/plan_fix9/pilot_err.py`.
- *Proposed* (E1): map a bare `^0.X` to the era's latest compiler. Re-score both arms; report as a methodology change.
- Test: the 285 and dev68 counts stay identical; the pilot uses 0.8.26.
- Status: **under investigation**.

### EC-04 · pd_ccip_apechain_mainnet_0x768a1a3B, 0xABF58691 · round 8 · 0.4 rule applied to 0.8 code · R (via EC-03)
- Root cause (verified): under the wrong compiler, `repair.py` applied "drop calldata (not valid in solc 0.4)" to 0.8 source.
- Expected: no era rule on the wrong era. Actual: edit applied, then discarded only because the error count did not fall.
- Effect: none on the current outputs; it would corrupt outputs if EC-12 were fixed first.
- Evidence: `outputs/indep_pilot_v8_fix8/repair.json`.
- Correction: fix EC-03 before EC-12. Test: no "solc 0.4" edits on files with 0.8 pragmas.
- Status: **under investigation**.

### EC-05 · 5 pilot bridges · real Solidity 0.8 errors · G
- Errors (verified with 0.8.26):
  - undeclared `IARM`;
  - `IUniswapV2Router02` should be marked abstract;
  - `override` without a base;
  - "Identifier not found";
  - Yul `gas` used without `()`.
- Effect: 0/5 in both arms. Evidence: `indep_eval/plan_fix9/pilot_err.py` output.
- Correction: Unknown (off-distribution era for the fine-tune). Status: **open**.

### EC-06 · b04_136 · round 6 fixed, round 8 open · R / G
- Root cause [CLAUDE.md 8–9 Oct]:
  - Round 6: helper `_allowance(owner, spender)` uses `value` without having it as a parameter. The fix needs the signature and the caller edited together.
  - The 8 Oct claim "one error away" was wrong (EC-23).
- fix8 multi compiles round 6, 37 -> 37 functions, but drops `emit Approval` from `_burnFrom` (drift).
- Round 8: 3 -> 1 errors, not written.
- Evidence: `llm_v6_fix_rep8_multi.log`; `outputs/giga300_v6_fix_rep8_llm/b04_contract_136`.
- Status: round 6 **verified** (compile, 0 regressions) with semantic drift; round 8 **open**.

### EC-07 · b05_109 · invented token-factory body · G
- `createToken` assigns to members of another contract instance and uses `new` on an abstract contract [CLAUDE.md].
- Round 6 1 -> 1 errors, round 8 3 -> 3. Status: **open** (out of reach of rules).

### EC-08 · b04_153 · type errors / lookalike names · G
- Round 8: `1 wei / 1e18` as uint, int*uint, wrong event argument types, a contract-level constant no unit can edit.
- Round 6: 9 lookalike-name errors [CLAUDE.md]. Status: **open**.

### EC-09 · b05_074 · round 8 fixed, round 6 open · R / G
- Round 8 uses a 2-tuple return as one uint; fixed by fix8 multi (faithful).
- Round 6: needs an interface member, then hit the tried-on-propose bug (EC-22). Now fails on the getter `kyberNetworkProxy` used without `()`.
- Status: round 8 **verified**; round 6 **open**.

### EC-10 · b04_143, b04_149, b05_060, b05_133, b05_155, b05_199 (285, round 6, both arms); dev b01_198 (round 8) · drop-duplicate deletes public getters · R (triggered by G)
- Root cause (verified 14 Oct): the same pattern as EC-01. A state variable is named after its getter (`address constant Donated` + `function Donated()`).
- Selectors lost while the file compiles:
  - b04_143 `checkContractBalance()`;
  - b04_149 `Donated()`;
  - b05_060 5 selectors;
  - b05_133 `withdraw()`;
  - b05_155 `withdraw()`;
  - b05_199 `money()`;
  - dev b01_198 `changeOwner(address)`.
- Effect: counted as successes, semantically damaged.
- Evidence: `outputs/giga300_v6_fix_rep8/repair.json` ("drop duplicate declaration"); raw files `outputs/giga300_v6_asmfix/<id>/source.sol`.
- Proposed / test: as EC-01.
- **Result (EXP-19, fix9a):** 0 functions deleted (fix8: 27 across 17 contract-rounds; first recorded as 25, corrected during verification). Coverage:
  - b04_149 0.833 -> 1.0;
  - b05_060 0.5 -> 0.917;
  - b05_133 0.923 -> 1.0;
  - b05_155 0.889 -> 1.0;
  - b05_199 0.941 -> 1.0;
  - b04_143 0.75 -> 1.0;
  - dev b01_198 0.889 -> 1.0.

  Also kept in still-failing files: b05_074, b05_089, b05_119, b05_188 (now compiles), r8 b05_060, b05_087,
  b05_095, b05_199.
- Status: **verified in fix9a**; not yet merged.

### EC-11 · b04_174, b04_184 (round 6, both arms), b05_011 (round 8) · drop-duplicate deletes redeclared locals with their initializer · R
- Root cause (verified for b04_174): the second `uint win_amount = jackpot * 50 / 100;` is deleted, so in that branch `win_amount` is 0 and the payout is wrong.
- Effect: compiles, behaviour wrong.
- Evidence: `outputs/giga300_v6_asmfix/b04_contract_174/source.sol:61,75`.
- *Proposed* (S1b): turn the redeclaration into an assignment. Test: the files still compile and the assignment is present.
- Status: **under investigation**.

### EC-12 · 46 failing 285 files (round 6 18, round 8 28), dev-independent b01_015 / b02_058 / b02_100 (round 6), pilot pc_b6_0122 (round 6) / pc_b6_0148 (round 8) · certain rule progress discarded · R
- Root cause (verified by replay on b04_127, b05_125, b05_067):
  - A syntax fix or event declaration clears the original error and unmasks the next one (1 -> 1).
  - Partials are saved only on a strict decrease.
  - Model repair therefore restarts from the raw syntax error.
- Effect: Unknown until model repair is re-run. *Hypothesis*: +2–4 on the 285, 0–1 independent.
- Evidence: `repair.json` in `outputs/giga300_v{6,8}_fix_rep8`, `outputs/val_dev_v6_fix8`, `outputs/indep_pilot_v{6,8}_fix8`; `indep_eval/plan_fix9/syntax_discard.json`.
- *Proposed* (C1): save partials after certain edits (syntax, `declare event`), never after merges. Test: 0 per-contract losses; converted contracts labelled.
- Status: **under investigation**.

### EC-13 · b04_130, b05_092 (both rounds, both arms), b05_185 (round 8, fix4 rule gain) · library synthesis body `return a0 + a1` · R
- `safeSub` is synthesized as addition (`repair.py:294-296`). Compiles; arithmetic wrong.
- Also in **dev r6 b03_169** (independent, maxJ 0.188; compiles; original `sub` = `assert(b <= a); return a - b;`). Found 14 Oct.
- *Proposed* (S3, now EXP-20 fix9b): bodies chosen by name using the standard SafeMath forms; flag unknown names.
- Test: the files still compile; no `a0 + a1` in a non-add member. Status: **under investigation**.

### EC-14 · v6 b04_144, v8 b05_083, v8 b05_177 (Stack too deep); v6 b05_013 and pilot 0xe9c69452 v6 (Yul `gas`) · errors without an `Error:` prefix · E / R
- `Compiler error: Stack too deep` and the newer-solc Yul messages do not match `repair._ERR` or `_ERR_NEW`.
- Effect: repair and instance scoring see no error, so repair does nothing on these files.
- Evidence: solc stderr captured 14 Oct (`indep_eval/plan_fix9/PLAN.md` §2.4).
- *Proposed* (E2): parse them. Stack-too-deep itself stays unfixed.
- Status: **under investigation**.

### EC-15 · b05_098 (round 8) · coverage "main ABI" artefact · E
- The scorer picks the contract with the most selectors as main. fix4 moved `sweep` / `tokenFallback` into the correct contract, so `cov_main` fell from 1.0 to 0.0 although the output became more faithful.
- `score.py` `selectors_broken` uses all contracts and is unaffected.
- *Proposed* (E3): add a true-overlap column; keep the old one. Status: **under investigation**.

### EC-16 · round 8 b04_138, b05_041 · multi stage changes public selectors · R
- `party()` -> `party(uint256)`; `acceptOwnership()` -> `acceptOwnership(address)`. Coverage 0.667 / 0.955 [CLAUDE.md].
- Labelled unacceptable.
- *Proposed* (G1): header-preservation gate. In-split effect: union 187 -> 186 (b05_041), predicted.
- Status: **under investigation**.

### EC-17 · round 8 b05_165 · multi stage replaces the `withdraw()` call with `emit Withdraw`; drops `payable` on private `invest()` · R
- Unacceptable (withdrawal deleted). *Proposed* (G3): reject removal of calls to functions defined in the file. Status: **under investigation**.

### EC-18 · dev b02_118 · rule-stage regression from fix4 `pick_main` in the merge path · R
- Compiled under the old rules via fragment merge. Under fix8 rules it fails (`Member "sendEther" not found`). Model repair recovers it [CLAUDE.md].
- Evidence: `outputs/val_dev_v6_base/repair.json` ("merged split contract fragments") vs `outputs/val_dev_v6_fix8/repair.json`.
- *Proposed* (P7): try both merge assemblies and keep the better end state. Status: **under investigation**.

### EC-19 · b05_066 · merged-but-failing partial poisons model repair · R
- The fix4 merge deleted `ERC20Token`, and synthesis re-declared it as an address. Lost at fix4.
- fix6 stops saving merged-but-failing partials; regained. Re-scored 14 Oct. Status: **verified**.

### EC-20 · insert_declaration matched a contract by substring (`ERC20` in `ERC20 public token;`) · R
- Fixed in fix7 (header regex). 0 regressions [re-scored]. Status: **verified**.

### EC-21 · difflib rename fallback drew from every function's parameters (`value -> _value`) · R
- Fixed in fix7 (`names_in_scope`). Status: **verified**.

### EC-22 · b05_074 round 6 · candidates marked tried when proposed, not applied · R
- Fixed in fix8. Rule stage unchanged (139 / 128 ok), 0 lost [CLAUDE.md]. Status: **verified**.

### EC-23 · "one error away" artefact · E (measurement)
- solc stops reporting after certain errors. 91 of 132 failures showed 1 error [CLAUDE.md 4 Oct]. The b04_136 claim was wrong because of this.
- Mitigation: never count near-misses; judge edits on end state. Status: **verified** (rule in CLAUDE.md).

### EC-24 · empty-shell compiles · E
- Files with 0 functions compile for free. 285 fix8 finals: 7 in round 6, 9 in round 8 (re-scored 14 Oct).
- Excluded by the `success` definition. Status: **verified**.

### EC-25 · `compile_src` returns `(ok, abi, err)` and never raises · E
- A scorer catching only exceptions reported 100% [CLAUDE.md 1 Oct]. Status: **verified** (scorers check `ok`).

### EC-26 · emitted event renamed to a lookalike function · R
- Main case fixed 30 Sep [CLAUDE.md].
- Residual: replaying `repair.py` on the final b05_017 (round 6) still proposes `onBuyToken -> BuyToken` (14 Oct).
- *Proposed* (S4). Status: **under investigation**.

### EC-27 · round 8 b04_154, b05_139, b05_181; dev round 8 b02_062 · 0.6+ calldata slices (`msg.data[36:68]`) in 0.4 code · G
- Status: **open** (no faithful 0.4 rewrite without assembly).

### EC-28 · bridge sources in Etherscan standard-JSON hid near-duplicates · E
- Fixed 14 Oct: `indep_eval/onbox/scan.py` flattens JSON. The pilot went 17 -> 10 primary. Status: **verified**.

### EC-29 · b04_131 (fix4 gain) · synthesized empty `function deposit() internal { }` · R
- Compiles; behaviour is a placeholder [`repair.json`]. Counted as a plain success.
- *Proposed*: flag synthesized stubs in the semantic metrics. Status: **open**.

### EC-30 · round 6 b05_129, b05_177; round 8 b04_110, b05_133, b05_195, b05_197 · public state variable called as a function · G (repair gap)
- Example: `getProfit(msg.sender)` on a public mapping. First error in 6 failing 285 files; not seen in the independent residue.
- *Proposed* (S2). Status: **under investigation**.

### EC-32 · b05_188 (285, round 6) · inverted withdrawal condition in the generation · G
- The new fix9a compile has `if ((block.number - withdraw_[msg.sender]) > 100)` and `+=`. The original has
  `if (blocksPast <= 100)` and `=`. Both come from the raw generation (`outputs/giga300_v6/b05_contract_188`).
- Effect: compiles with the right selector, but behaviour is inverted. Labelled drift. Status: **open**
  (generation).

### EC-33 · b04_193 (285, round 6) · drop-duplicate deletes the PUBLIC copy of a duplicated state variable · R
- `mapping(address => uint256) public balances;` and `mapping(address => uint256) balances;` both exist. solc flags
  the later (public) one and drop-duplicate deletes it, so the output compiles without selector `balances(address)`
  (coverage 0.95). Same rule family as EC-10 / EC-11; not covered by fix9a.
- *Proposed*: when duplicate state variables differ only in visibility, keep the public one. Status: **open** (planned with EC-11).

### EC-34 · dev b02_117 (round 8) · placeholder library body `Math.sqrt(a0) = a0` in a compiling output · R
- Library synthesis returns its argument for an unknown member, so price formulas use x where they need sqrt(x).
  dev maxJ 0.5 (not independent). Out of scope for fix9b (no standard body); fix9b will flag it.
- Status: **open**.

### EC-31 · 8 Oct control slightly contaminated · E
- The control used old rules, but `merged_variant` imported the edited `decompile.py`.
- Control rule stage: ok 134 / success 131. Clean baseline re-run (`S/sanity_v6`): ok 135 / success 132.
- Kept as a discrepancy (D-02). Status: **verified** (cause known; not re-run).
