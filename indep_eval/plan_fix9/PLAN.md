# fix9: regression-aware improvement plan (14 Oct). PENDING APPROVAL, nothing implemented

Analysis only. No pipeline code or existing output was changed. Every number below was re-measured
read-only from the outputs already on disk (`score_stages.py` -> `stages.json`, `pilot_err.py`),
except where marked *predicted*. Success = `evaluate.compile_src` ok AND >= 1 function.

## 1. Where we stand (re-measured, matches CLAUDE.md)

| | rule stage v6 / v8 / union | full chain v6 / v8 / union (clean 233) |
|---|---|---|
| 285 control (rules of 5 Oct) | 131 / 119 / 151 | 147 / 136 / 171 (133) |
| 285 fix8 (**in-split**) | 136 / 122 / 157 | **161 / 151 / 187 (147)** |
| dev68 all, base -> fix8 | | union 44 -> 44 |
| dev68 independent 22 | | union **15 -> 15** |
| pilot 10 independent | | union **0 -> 1** (unacceptable in v6, drift in v8) |

Per-stage attribution on the 285 (full chain, gains vs the previous stage; 0 net losses):

| stage | v6 | v8 | rule responsible |
|---|---|---|---|
| fix4 | +b04_131 +b05_035 +b05_097 +b05_180, -b05_066 | +b04_193, -b05_066 | b04_131 `declare event x2 + declare function deposit() internal { }` (empty stub); b05_097 `inherit ERC20Interface`; b05_180 `inherit Crowdsale` + `declare contract Ownable { }`; b05_066 lost to merge |
| fix5 | +b05_160 +b05_170 | +b05_130 +b05_170 | external called internally -> public (all 4) |
| fix6 | +b05_066 back | +b05_066 back | never save merged-but-failing partial |
| fix7 | 0 | +b05_035 +b05_155 | stub-inherit / ext partials saved |
| fix8 | +8 | +10 | multi-location model repair |

Semantics of the 18 fix8 multi gains (header/emit/call diff vs fix7): faithful 6, drift 9,
**unacceptable 3** (v8 b04_138 `party()`->`party(uint256)`, v8 b05_041 `acceptOwnership()`->
`acceptOwnership(address)`, v8 b05_165 `withdraw()` call replaced by `emit Withdraw`).

## 2. New findings from this analysis

1. **drop-duplicate deletes public functions (pre-existing, in BOTH arms).** The model names a state
   variable after a getter (`address constant Donated` + `function Donated()`); solc reports the
   function as "already declared"; the rule deletes it. The contract compiles, the selector is gone.
   Compiling 285 contracts affected (v6): b04_143 `checkContractBalance()`, b04_149 `Donated()`,
   b05_060 (5 selectors), b05_133 `withdraw()`, b05_155 `withdraw()`, b05_199 `money()`; dev b01_198
   `changeOwner(address)`; pilot pa_b6x_1014 `getDeposit(uint256)`. The rule also drops REDECLARED
   LOCALS together with their initializer: b04_174 / b04_184 `uint win_amount = jackpot*50/100;` is
   deleted, so that branch pays out 0. All compile today and all are silently wrong.
2. **Rule progress is discarded when the error count does not fall.** A syntax fix or event declaration
   clears the original error and unmasks the next (solc stops early, so 1 -> 1). Partials are saved only
   on a strict decrease, so model repair restarts from the RAW syntax error the rule had already fixed.
   Still-failing contracts with discarded progress: 285 v6 18, v8 28; **dev independent 3**
   (b01_015, b02_058, b02_100); **pilot 2** (pc_b6_0122 v6, pc_b6_0148 v8). This is the only defect
   found with clear INDEPENDENT occurrences.
3. **`^0.8` compiles as 0.4.26, and repair then applies 0.4 rules to 0.8 code.** On two bridges the
   rules applied "drop calldata (not valid in solc 0.4)" to 0.8 source (discarded only by luck). Bare-minor
   pragmas: 0 of 285, 0 of dev68, 5/16 (v6) and 8/16 (v8) pilot outputs. **Tested:** recompiling every
   pilot file with 0.8.26 converts **0 of 5** bridges: each has a real error underneath
   (undeclared IARM, missing `abstract`, wrong `override`).
4. **Errors without an `Error:` prefix are invisible to repair and to the error-instance scorer:**
   `Compiler error: Stack too deep` (v6 b04_144, v8 b05_083, b05_177) and Yul `call(gas, ...)` in >= 0.5
   (v6 b05_013 at 0.6.12; pilot 0xe9c6 v6 at 0.8.26, "Builtin function gas must be called").
5. **Library synthesis writes `safeSub` as `return a0 + a1`** (every member body is the sum of its args):
   b04_130, b05_092 (both rounds, both arms), b05_185 (v8, a fix4-era rule gain). Compiles, wrong arithmetic.
6. **Scorer artifact:** "main ABI" = the contract with the most selectors. On b05_098 fix4 moved
   `sweep`/`tokenFallback` into the right contract and cov_main fell 1.0 -> 0.0. `score.py`'s
   selectors_broken / unacceptable flag uses all contracts, so it is NOT affected; cov_main is.
7. Public state variable called as a function (`getProfit(msg.sender)` on a public mapping) is the first
   error in 6 failing 285 files (v6 b05_129, b05_177; v8 b04_110, b05_133, b05_195, b05_197). Not seen in
   the independent residue.

## 3. Error taxonomy (pilot + dev-independent residue, and the edge cases)

| category | items |
|---|---|
| **model generation** | pa_b6x_1014 v8 invented 5-field Deposit struct + `msg.referrer`; b05_109 invented factory; b04_153 type errors; 0.6+ calldata slices `msg.data[36:68]` in 0.4 code (285 v8 b04_154, b05_139, b05_181; dev v8 b02_062); bridges: missing `abstract`, bad `override`, undeclared IARM; state var named after its getter (cause of 1 and 7) |
| **repair rule** | drop-duplicate deletes functions / initializers (1); partial-save gate discards certain progress (2); 0.4 rules applied to 0.8 code (3); `a0 + a1` library bodies (5); empty-body stubs `function deposit() internal { }` (b04_131); fix8 multi edits changing public headers / deleting calls (3 unacceptable); b02_118 `pick_main` in merge path (dev rule-stage regression); event rename to a lookalike function after `emit` (b05_017 replay: `onBuyToken -> BuyToken`) |
| **evaluator** | `pick_solc('^0.8')` -> 0.4.26 (3); prefix-less errors unparsed (4); cov_main picks the largest ABI (6); empty shells correctly excluded (7 v6 / 9 v8 on the 285) |

## 4. Proposed changes, in priority order

Each lands as its own step (fix9a, fix9b, ...) with a backup, is measured alone, and only then is the next
one added. Model repair is greedy, so after a rule change only files whose saved state changed are re-run.

### A. Evaluator correctness (E1-E3), do first. Does not change compile counts on the 285 or dev68
- **E1** `pick_solc`: a bare `^0.X` / `>=0.X` maps to the era's latest compiler (0.8 -> 0.8.26).
  Benefit: correct errors for 0.8 contracts; stops 0.4 rules corrupting 0.8 code; prerequisite for C1.
  *Tested now:* +0 compiles on the pilot. Risk: none on the 285 / dev68 (no such pragma, verified by grep).
  It is a methodology change: re-score BOTH arms with it and report it as such.
- **E2** parse prefix-less errors (`Compiler error:`, messages followed by `--> <stdin>:L:C`).
  Benefit: repair and instance scoring see 4 more residual errors. Risk: repair now edits these files; check for regressions.
- **E3** add `cov_true_best` (the contract with the largest overlap with the true selectors) next to
  cov_main; keep the old column. Reporting only.

Tests: re-score fix8 outputs; counts on the 285 and dev68 must be identical to section 1; pilot bridges compile under 0.8.26.

### B. Semantic repairs that should not cost compiles (S1, S3)
- **S1 drop-duplicate**: (a) a function colliding with a non-public state variable -> rename the variable
  (`X` -> `X_`) at its declaration and every non-call use (`X[`, `X.`, `X;`, `== X`), keep the function;
  (b) a redeclared local with an initializer -> turn it into an assignment (`uint x = e;` -> `x = e;`);
  (c) never drop a public/external function; if (a) fails at END state, fall back to the old drop but flag `selector_loss`.
  Expected: selectors restored in 6 compiling 285 files, dev b01_198, pilot pa_b6x_1014 v6 (*predicted*: then a
  FAITHFUL compile, turning the pilot's only gain acceptable); behaviour restored in b04_174 / b04_184 / b05_011.
  Compile: neutral expected. Risk: the rename collides or misses a use and a compile is lost; the fallback bounds it.
- **S3 library bodies by name**: add/sub/mul/div/mod and their safe* forms get the standard SafeMath bodies;
  unknown names keep the placeholder and are flagged `synthesized_body`. Fixes b04_130, b05_092, b05_185. Compile: neutral (same signature).

Tests: rule stage + full chain on the 285, dev68, pilot. Accept only if compiles >= fix8 per contract
(0 losses), selectors_broken falls on the listed files and rises nowhere, cov_any non-decreasing everywhere.

### C. Save certain progress (C1): the compile lever with independent support
Extend the fix7 partial-save condition (repair.py line 626: inherit/copy/external) to syntax-rule edits
and `declare event`, keyed on (message, token), never for merged files (fix6 rule stays).
Candidates: 285 v6 18 / v8 28, dev-independent 3, pilot 2 (after E1; the 2 bridge entries vanish).
Expected (*predicted*): fix7's comparable change converted 2 of 25 files, so roughly +2..4 on the 285 and
0..1 independent. Risk: a bad partial poisons model repair (b05_066 precedent): restricting to certain
edits and excluding merges limits it; 0 losses is the gate. Cost: model repair on ~50 files, ~1 GPU-h.

### D. Fidelity gates on the multi stage (G1, G3), accept a deliberate small compile loss
- **G1** reject a multi edit that removes or changes the header (name, param types, visibility, payable)
  of any public/external function. **G3** reject an edit that removes a call to a function defined in the file.
- **G2** (emit lost or renamed): flag only, do not reject (b04_136, b05_138 are drift, not breakage).
  Retroactive effect on the 285 (upper bound on loss): v8 loses b04_138, b05_041, b05_165; the union
  loses only b05_041 because v6 compiles the other two: **187 -> 186, unacceptable 3 -> 0**. Rejected edits
  may be replaced by a different accepted edit, so re-run multi on those contracts (~15 min GPU).

### E. Smaller items (S2, S4, P7)
- **S2** public state variable called as a function in its own contract: `X()` -> `X`, `M(k)` -> `M[k]`
  (only when X is not also a function). 6 first-error cases on the 285, none independent: in-split value only.
- **S4** never rename a token after `emit` (or a bare pre-0.5 event statement) to a non-event; prefer `declare event`.
- **P7** b02_118: build the merged variant both with and without `pick_main`; keep the better END state.
  Restores the one dev rule-stage regression (the full chain already recovers it).

### Not proposed (generation, out of reach of rules)
Deposit struct invention, b05_109 factory, b04_153 types, calldata slices in 0.4 code, 0.8 abstract/override
errors, Stack too deep. Documented in section 5; reachable only by generation changes.

## 5. Acceptance criteria (every step)
1. Compilation: per contract, no file that compiles under fix8 may stop compiling (rule stage AND full
   chain, both rounds, 285 / dev68 / pilot), except the losses named in D, listed one by one.
2. Target errors: the targeted instances move to `resolved` (score.py), not `removed`, `masked` or `changed`.
3. Semantics: selectors_broken and `unacceptable` never rise; cov_any never falls; every contract whose
   outcome changes gets a manual faithful / drift / unacceptable label.
4. Reporting: 285 is in-split; only dev-independent 22 and pilot 10 count as independent evidence.
   No claim is made for a change until its tests have run.
5. Stop rule: a step that adds 0 compiles AND 0 semantic repairs is reverted, as on 5 Oct.

## 6. Edge-case register

| id | round | category | root cause | expected | actual (fix8) | fixed |
|---|---|---|---|---|---|---|
| pa_b6x_1014 | v6 | repair rule | state var `getDeposit` collides with function; drop-dup deletes the function | rename var, keep getDeposit(uint256) | compiles without getDeposit (unacceptable) | no (S1) |
| pa_b6x_1014 | v8 | generation (+ multi drift) | invented Deposit struct (5 fields vs 3) + `msg.referrer`; multi substitutes msg.sender | not compile, or flagged drift | compiles, referrer = msg.sender | no (not rule-fixable; label drift) |
| pilot bridges x5 | both | evaluator + generation | `^0.8` -> 0.4.26; real 0.8 errors underneath | 0.8.26 used | wrong compiler; with 0.8.26 still 0/5 | no (E1, tested) |
| pd_ccip 0x768a, 0xABF5 | v8 | repair rule (via evaluator) | 0.4 rule "drop calldata" applied to 0.8 code | no era rules on wrong era | edit applied, discarded by luck | no (E1) |
| pd_ccip 0xe9c6 | v6 | evaluator | Yul `gas` bare + unprefixed error unparsed | error visible to repair | repair sees nothing | no (E2) |
| b04_144, b05_083, b05_177 | v6/v8/v8 | evaluator / generation | `Compiler error: Stack too deep` unparsed | classified | invisible | no (E2 classifies only) |
| b05_013 | v6 | evaluator | `call(gas,...)` at 0.6.12, unprefixed parser error | visible | invisible | no (E2) |
| b04_143, b04_149, b05_060, b05_133, b05_155, b05_199 | v6 (both arms) | repair rule | drop-dup deletes getter colliding with state var | selectors kept | compile, selectors lost | no (S1) |
| b01_198 (dev) | v8 | repair rule | same | changeOwner(address) kept | lost | no (S1) |
| b04_174, b04_184, b05_011 | v6/v8 | repair rule | drop-dup deletes redeclared local and its initializer | assignment kept | branch value lost | no (S1b) |
| b04_130, b05_092, b05_185 | both / v8 | repair rule | library synthesis body `a0 + a1` for safeSub | subtraction | addition | no (S3) |
| b04_131 | v6 | repair rule | synthesized empty `deposit()` stub | flagged | counted as plain success | no (flag) |
| b05_098 | v8 | evaluator | cov_main = largest ABI | 1.0 | 0.0 (fix4 is MORE faithful) | no (E3) |
| b04_138 | v8 | repair (multi) | `party()` -> `party(uint256)` | reject | accepted | no (G1) |
| b05_041 | v8 | repair (multi) | `acceptOwnership()` gains a param | reject | accepted | no (G1) |
| b05_165 | v8 | repair (multi) | `withdraw()` call -> `emit Withdraw`; `payable` dropped | reject | accepted | no (G3) |
| b04_136 | v6 | repair (multi) | `emit Approval` dropped | flag drift | accepted | no (G2 flag) |
| b02_118 (dev) | both | repair rule | fix4 `pick_main` in merge path | rule stage compiles | fails at rule stage; model repair recovers | no (P7) |
| b04_127, b05_049, b05_125 ... (46 on 285) | both | repair rule | certain progress not saved (1 -> 1) | partial saved | raw restored | no (C1) |
| b01_015, b02_058, b02_100 (dev indep) | v6 | repair rule | same | partial saved | raw restored | no (C1) |
| pc_b6_0122 / pc_b6_0148 | v6 / v8 | repair rule | same | partial saved | raw restored | no (C1) |
| b05_017 | v6 | repair rule | rename emitted event to a lookalike function | declare event | rename attempted | no (S4) |
| b05_109, b04_153 | both | generation | invented factory; type errors | - | fail | no (out of scope) |
| b04_154, b05_139, b05_181; dev b02_062 | v8 | generation | 0.6+ calldata slice in 0.4 code | - | fail | no (out of scope) |

## 7. Cost
CPU: rule stage + scoring per split ~10-20 min. GPU: model repair only on changed files: C1 ~1 h, S1/S3 a
few files, G1/G3 ~15 min. Total under 2 GPU-h; no new inference; the 300-contract run is not needed for any step.
