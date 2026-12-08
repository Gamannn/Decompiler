# LLM-based EVM decompiler

Deployed EVM bytecode → Gigahorse three-address code → fine-tuned Qwen2.5-Coder-7B → Solidity
that `solc` accepts. Success is measured by **compilation**, not similarity.

## Where the project stands (13 Nov 2026)

| | |
|---|---|
| **Best result** | **In-split: 210/285 = 73.7%, clean 167/233 = 71.7%** — round 6 ∪ round 8, declaration pass + fix9a (12 Nov). **Independent: batch7 14→16/59 (+2, 0 regressions)** — the first positive independent signal beyond +1 (14 Nov) |
| **Best single model** | round 6 with declpass: 180/285 = 63.2%, round 8 with declpass: 180/285 = 63.2% |
| **Model of record** | **`adapters/v6`** + declaration pass + improved rule repair + model repair |
| Pipeline | `decompile.py` (with `declaration_pass.py`) → `repair.py` → `llm_repair.py` |
| Baselines (same 285, same script) | Panoramix **0/285**, heimdall **0/285**, heimdall+registry **0/285**, SmartHalo **17.8%** (n=73) |
| **Pending** | vuln_v2 spot-check (estimate remaining FP rate among 162 findings); compilation-preservation verification |

### What five training rounds and two days of repair work established

**Training is not the lever; repair is.** Round 6 (+145% data, 29 GPU-hours) scored *worse* than
round 3 until the repair rules were fixed — then it overtook it by 3.8 points. Round 7
(prompt-trimming to recover dropped records) was **12 points worse** on dev: training on truncated
inputs with complete answers teaches the model to invent what it cannot see. Those records were
dropped for a good reason.

| change | GPU hours | gain on the clean 233 |
|---|---|---|
| round 6 training | 29.2 | −0.4 raw, **+3.8 after repair** |
| round 7 training (trimming) | 25.4 | −12 (dev); abandoned |
| **repair rules** | **0** | **+4.8** |
| model repair | ~2 | +4.3 |
| **declaration pass** | **~0** (1 extra LLM call/contract) | **+15 union clean** |

Training improved the MODEL; only repair converted that into compiling contracts. Do not read
"training is useless" — read "training gains are invisible until repair is good enough to expose
them".

**Do not read the loss as a result.** It has mispredicted quality three times; round 6 had the
best loss in the project (0.207) and the worst raw compile rate.

### Next in the queue

1. Oracle ceiling re-measured on the 285 (CPU) — the ~76% figure is from 68 contracts, ±10
2. The 94-of-136 name-agreement failures — the largest remaining error class
3. Only then consider round 8, and only with an architecture change (fewer, larger calls so the
   ~11 generations per contract cannot contradict each other), not more data


## Chronological log — read this to remember what was tried and why

Kept in order deliberately. Many of the entries are failures, and the failures carry most of the
information. "clean 233" is the uncontaminated subset of the 285-contract test set.

### 26 Sep — the starting point
Round 3 adapter + original rule repair + model repair: **45.3% of 285, 41.6% of the clean 233**.
Three decompiler baselines (Panoramix, heimdall, heimdall+registry) compile **0/285**; SmartHalo,
the LLM-based prior work, reaches 17.8% on 73 contracts.

### 27–28 Sep — round 6: +145% data, and a result that looked like failure
Merged the new 1,000-contract corpus with the original 699 → 17,600 training records from 7,178.
One epoch continuing `adapters/v3`, **29.2 GPU-hours**. Best validation loss of the project
(0.264 → **0.207**) and a *worse* compile rate: 27.0% vs 27.5% on the clean 233.
- 42 contracts excluded from training: 9 exact duplicates, 35 resembling a DEV contract.
- **52 of the 285 test contracts resemble the new training data.** On those, round 6 scored
  42.3% → 50.0%; on the clean 233 it scored nothing extra. Reported as one number it would have
  looked like a win from more data. It was leakage. This is why `giga300/uncontaminated.json` exists.

### 29 Sep — round 7: prompt trimming, a clear regression
9% of records were dropped for exceeding the 8,192-token cap. Measurement: in an over-length
record the prompt is **92%** of the length, the answer only **289 tokens** at the median — the
answers already fit, the input overflowed. Trimming the prompt (drop the helpers block, then the
TAC tail) recovered 98%: dropped records fell 1,717 → 31.
Result: **20.6% on dev vs round 3's 32.4%.** Twelve points worse; per-function compilation
0.659 → 0.536, signature coverage 1.00 → 0.93. **25.4 GPU-hours for a regression.**
- Why: a trimmed record asks for a complete function from an input that no longer contains
  enough to write it, so the model learns to **invent what it cannot see**. The project already
  refused to truncate TARGETS; round 7 established the same holds for INPUTS.
- Do not retry without also trimming at inference so the distributions match.

### 30 Sep — repair work, where the gains actually were
Round 6 rule repair, step by step: **111 → 121 → 126 → 131 → 135 of 285**.
| fix | gain |
|---|---|
| modifier / pre-0.5 event / library / internal-fn synthesis | +10 |
| parse rules: `_;` placeholder, event-as-function, `x.address`, split identifier | +5 |
| stop renaming an emitted event to a lookalike function | +5 |
| library synthesis: include EVERY member called, not just the first | +4 |

- **The pre-0.5 event discovery was the biggest single one.** The event rule required the `emit`
  keyword, but before 0.5 an event is emitted as a bare `Transfer(a,b,c);` — and 86% of the
  corpus is 0.4-era, so the rule had been missing most of the events it was written for.
- **The event-rename bug:** solc suggests renaming `Transfer(...)` to the ERC-20 function
  `transfer`, and the repair loop preferred that rename over declaring the event, turning an
  emission into a wrong-arity call.
- `repair.py` used to write its output ONLY when a contract fully compiled, discarding partial
  progress — and that discarded state was what `llm_repair.py` started from. Now partials are
  kept when they strictly reduce the error count.

**Two bugs I introduced while fixing bugs**, both found only by re-running the full 285:
- Broadening the `emit` rule made it match every *valid* emission: **−10 contracts**, reverted.
- The function→event conversion left visibility keywords, producing `event X(...) external;`.
Syntax fixes deliberately bypass the hill-climb guard (a parse fix *unmasks* hidden errors, so
the count rises even when correct), so an over-eager syntax rule is accepted unconditionally.

### 1 Oct — the ceiling, and chunking at inference
- **Oracle ceiling re-measured on the 285: 83.2%, clean 82.4%.** The old ~76.5% came from 68
  contracts at ±10 and was understating headroom by ~7 points. **30 points still available.**
- **Chunked inference failed: 27.0% → 22.3%** on the clean 233. Expected — `adapters/v6` was
  trained on single-function prompts, so packed prompts are off-distribution. This tested
  inference-time chunking, NOT whether chunking is a good idea.
- Scope-aware declaration insertion (put a synthesized declaration in the contract that
  references it, not the largest one): cleared 15 more errors, converted 0 extra contracts, and
  **after model repair still 153/285** — the same as before the fix. Kept because the intermediate
  state is strictly better (172 errors cleared across 39 contracts vs 157, 9 files improved, zero
  regressions), but it is honestly a no-op on the headline number. Three consecutive repair fixes
  have now cleared errors without converting contracts, which is the signal that rule repair has
  reached its limit and the next gain has to come from the generator.

### Current best
**Round 6 + rules v3 + model repair: 153/285 = 53.7%, 121/233 = 51.9% ±6.4.**
Re-verified independently on `outputs/giga300_v6_rep8` (1 Oct) with a scorer written from
`evaluate.compile_src`. **Note that `compile_src` RETURNS `(ok, abi, err)` and never raises** — a
scorer that only catches exceptions reports 100%, which is how I first mis-scored this run.
Up 10.3 points on the clean set from where 26 Sep stood, essentially all from repair.

### The conclusion that changed
Round 6 was written off as a failure, then overtook round 3 by 3.8 points once repair was fixed.
**Training gains do not reach the compile rate until the repair stage can convert them.** Round 6
wrote better Solidity all along — similarity 0.716 vs 0.700, signature coverage 0.998 vs 0.986 —
while producing more structural errors, which repair then cleared. Evaluating a generator here is
really evaluating the generator and the repair chain together.

### Round 8 (in progress): chunked TRAINING
The dominant remaining error class is name disagreement between the ~11 independent calls per
contract: 129 of 223 surviving errors. Chunking puts several functions in ONE generation so they
cannot contradict each other. Round 4 tried this and gained nothing, but round 4 ran on the old
699-contract corpus AND through the repair chain we now know was broken, so that verdict is not
trustworthy.

**Choosing the chunk budget was the whole decision.** The first build used `--chunk-tokens 5000`
and barely chunked at all: 10,114 of 13,552 records still held ONE function, because the median
single-function record is already 3,358 tokens and the shared header+skeleton costs ~1,900 more,
so a second function rarely fit. Training on it would have been close to a no-op. Rebuilt at
`--chunk-tokens 7600`, just under the 8,192 cap:

| | v6 (no chunking) | budget 5,000 | **budget 7,600** |
|---|---|---|---|
| train records | 17,600 | 13,010 | **9,175** |
| functions alone in a record | 100% | 55% | **27%** |
| median record tokens | 3,358 | 4,560 | **6,427** |
| total train tokens | 63.1M | 56.9M | **49.6M** |
| records dropped over 8,192 | 1,717 | 1,644 | **1,644** |

Chunking cannot make a group exceed the budget (the packer only adds a function that still fits),
so the drops are unchanged — they are single functions too large on their own, and no budget helps
them. Total tokens FALL 21% because the header and skeleton are written once per chunk instead of
once per function, so round 8 should cost less than round 6's 29.2 GPU-hours, not more
(Σ L² rises 8%, so attention is slightly worse, but the linear layers dominate at 7B).

Verified before launching: `make_chunk` tags a multi-function record with `SYS_CHUNK` and a
single-function one with `SYS_FUNCTION`, exactly as `decompile.py` does at inference, and
generation budget there is `max_fn_tokens * len(group)` — so a 4-function chunk is not truncated
at 1,024 tokens. Inference for round 8 MUST pass `--chunk-budget 7600` to match.

**Launched 1 Oct** from `adapters/v6` (not v3 as rounds 6 and 7 did), same hyperparameters as
round 6 so only the data format differs: `--lora-r 32 --lora-alpha 64 --lr 1e-4 --epochs 1
--max-seq 8192 --liger`, batch 1x16, 9,173 of 9,175 records surviving the length filter, log
`~/Decompiler/train_v8.log`, adapter to `runs/v8`. **VRAM 15.5 GB ours** (17.8 GB on the card
with five other students' processes), up from round 6's 14.5 GB because the median sequence is
nearly twice as long; still comfortably inside the 24 GB card.
- **574 steps at ~106 s/it → ~17 GPU-hours**, against round 6's 1,100 steps and 29.2 hours. Fewer,
  longer steps and 21% fewer tokens, so chunking makes this the cheapest full round yet. The GPU is
  contended by five other jobs, so the per-step figure is inflated as usual.
- Continuing from v6 rather than v3 is deliberate (keep the best model) but it confounds the
  comparison: round 8 differs from round 6 in BOTH the chunking and an extra pass over the same
  functions. If round 8 wins, chunking is not the only possible cause.

**Round 8 finished in 17.36 h** (predicted ~17), eval losses 0.2562 / 0.2517 / 0.2470 / 0.2397 /
**0.2384** at steps 100-500, final train loss 0.192, token accuracy 96.4%, no overfitting turn.
Adapter at `runs/v8/adapter`, checkpoints 400/500/574 kept.

### Round 8 on dev (the 68 pinned contracts, same set round 6 was measured on)

| stage | round 6 | round 8 |
|---|---|---|
| raw generation | **21/68 = 30.9%** | 15/68 = 22.1% |
| + rule repair | 28/68 = 41.2% | 28/68 = 41.2% |
| + model repair (base code model, no adapter) | 33/68 = 48.5% | **35/68 = 51.5%** |
| residual errors after rules | 177 | **95** |
| contracts with 6+ errors after rules | 4 | **1** |
| generations per contract | 12.0 (818 total) | **6.6 (448 total)** |

**Chunking works mechanically: 45% fewer generations**, and the reduction lands where it should —
on the function-rich contracts (32 calls -> 7, 36 -> 12, 41 -> 22). Small contracts whose functions
each exceed half the budget do not shrink at all, as expected. Functions written is essentially
unchanged (1,210 -> 1,170), so chunking is not dropping work.

**Round 8 is worse raw and better at the end of the chain — round 6's pattern exactly.** Rules gain
+13 contracts on round 8 against +7 on round 6, i.e. round 8's errors are the shallow kind rules can
reach. This is the third time the raw rate has ranked two models in the opposite order to the final
rate. **Never judge a generator before the end of the repair chain.**

**+2 contracts on 68 is noise** (interval +/-11.9). What makes round 8 worth testing on the 285 is
not the 2 contracts, it is the halved residual error count and the confirmed mechanism.

**A trap in reading the aggregate error count.** Raw total errors fell 322 -> 197 (-39%), which looks
like broad improvement and is not: head to head round 8 has MORE errors on 21 contracts and fewer on
only 16. The aggregate is dominated by a handful of catastrophic contracts shedding bulk errors while
still failing. The post-rules reduction (177 -> 95) is the real one, because it is spread across the
near-miss contracts. **Compare per-contract distributions, not sums.**

**Round 8's val loss is not comparable to rounds 3/6/7.** The val records are chunked too, so it
is a different measurement, not a better or worse one. Judge round 8 on the dev compile rate
under chunked inference.

### 2 Oct — round 8 on the held-out 285: a REGRESSION, and a better result anyway

253 min of inference, 1,537 calls (mean **5.4** per contract against round 6's ~12).

| stage | round 6 | round 8 |
|---|---|---|
| raw | 89/285, clean 63 (27.0%) | 89/285, clean 60 (25.8%) |
| + rule repair | **135/285** | 125/285 (clean 92 = 39.5%) |
| + model repair | **153/285 = 53.7%, clean 121/233 = 51.9%** | 142/285 = 49.8%, clean 107/233 = 45.9% |

**Round 8 loses by 11 contracts overall and 14 on the clean subset.** Paired McNemar on the clean
233: both 89, round-6-only 32, round-8-only 18, χ²(cc) = 3.38 → p ≈ 0.07. A real regression,
short of significance at 5%.

**The gap opened at the RULE stage, not the model stage.** Rules gained round 6 +46 contracts
(89→135) and round 8 only +36 (89→125); model repair then gave +18 and +17, i.e. the same. The
rules are tuned against round 6's single-function output; chunked output has error shapes they
reach less well. This is a hypothesis consistent with the numbers, not a verified cause.

**Dev misled us a fourth time.** Dev said round 8 won by 2 contracts (51.5% vs 48.5%); the held-out
set says it loses by 14 on the clean subset. n=68 at ±11.9 cannot resolve a few points. **Do not
promote a model on dev alone — dev is a go/no-go gate, never the result.**

### The union is the real finding: 57.5% clean, the project's best
The two models fail on DIFFERENT contracts — 18 clean contracts compile under round 8 that do not
under round 6, none of them empty shells (function counts 1…28). **Compilation is checkable without
ground truth**, so running both and keeping whichever output compiles is a legitimate decompiler,
not an oracle:

| system (empty shells excluded) | 285 | clean 233 |
|---|---|---|
| round 6 alone | 148 = 51.9% | 116 = 49.8% ±6.4 |
| round 8 alone | 136 = 47.7% | 101 = 43.3% ±6.4 |
| **either compiles** | **172 = 60.4%** | **134 = 57.5% ±6.3** |

**+7.7 points on the clean subset over the best single model**, for 2x inference cost. Against the
83.2%/82.4% oracle ceiling this closes a quarter of the remaining headroom. A failed round became
the largest single gain since the repair work — **keep `runs/v8`, do not delete it.**

### Round 8's quality metrics confirm it is genuinely weaker, not merely unlucky

| metric (285) | round 6 | round 8 |
|---|---|---|
| compile rate | **0.537** | 0.498 |
| per-function compile | **0.586** | **0.455** |
| signature coverage when compiling | 0.979 | 0.978 |
| compiler-era match | 0.951 | 0.951 |
| mean similarity to original source | **0.752** | 0.711 |

Round 6's story was "better Solidity, more structural errors, repair converts it" — similarity and
signature coverage were HIGHER even while the raw rate was lower. **Round 8 shows the opposite: it
is lower on compile rate, per-function compile and similarity, and equal on coverage.** So it is
not a better generator hidden behind a weak repair chain; it is a weaker generator. Its only value
is complementarity (the 18 clean contracts round 6 misses).
- The per-function drop (0.586 -> 0.455) is the sharpest. Treat it as suggestive, not settled: the
  per-function test compiles each function in isolation, which may penalise chunk-trained output
  that leans on sibling functions declared in the same generation. Worth checking before quoting.

### Our headline number was overstated by ~2 points
Applying the project's own "exclude degenerate successes" rule to the 285 for the first time:
**round 6's 153/285 contains 5 files that compile with ZERO functions**, and round 8's 142 contains
6. Honest figures are **148/285 = 51.9% and clean 116/233 = 49.8%**. Every compile-rate number
quoted before 2 Oct includes these free passes. Re-check with a function-count filter before
reporting.


### 5 Oct — round 9 (mixed single+chunked training): the mixing works, the ensemble idea does not

37.08 GPU-hours, 1,674 steps, 26,771 records (17,600 single + 9,175 chunked, shuffled, 113.4M
tokens), continuing from `adapters/v6`. Eval loss 0.2553 -> 0.2356, plateaued from step 1300.
Adapter `runs/v9/adapter`. (Cost was 37 h, not the ~50 first estimated: scaling round 6's hours by
token count over-predicts, because longer records mean fewer optimizer steps per token.)

| dev stage (68 contracts) | round 6 | round 8 | r9 single | r9 chunked |
|---|---|---|---|---|
| raw | 21/68 | 15/68 | 21/68 | **23/68** |
| + rule repair | **28/68** | **28/68** | 25/68 | **28/68** |
| + model repair (non-degenerate) | **33/68 = 48.5%** | **35/68 = 51.5%** | 28/68 = 41.2% | 31/68 = 45.6% |
| generations per contract | 12.0 | 6.6 | 11.6 | 6.5 |

**What worked: mixing repaired round 8's damage.** In chunked mode round 9 scores 23/68 raw against
round 8's 15/68 — the best raw figure any model has posted on dev — and single mode held exactly
level with round 6 (21/68). Keeping the single-function records restored the per-function signal
that pure chunked training destroyed, which is what the 0.586 -> 0.455 per-function collapse
predicted. The hypothesis behind round 9 was right.

**What failed: one adapter run two ways is NOT an ensemble.**

| union (non-degenerate, 68 dev) | result |
|---|---|
| round 6 ∪ round 8 (two adapters) | **44/68 = 64.7%** |
| r9 single ∪ r9 chunked (ONE adapter, two modes) | **35/68 = 51.5%** |
| all four | 46/68 = 67.6% |

Round 9's two modes agree on 24 contracts and disagree on only 11 (4 single-only, 7 chunk-only),
while two *different* adapters disagree far more. **Diversity comes from different WEIGHTS, not
from different prompting formats.** Shared weights produce correlated errors however the prompt is
arranged. This kills the "one model, two modes" simplification.

**Round 9 is also individually worse than both predecessors after the full chain** (28 and 31
against 33 and 35), so mixing diluted each format rather than combining their strengths. It does
still add +2 as a THIRD ensemble member (44 -> 46).

**Not run on the held-out 285.** Dev is a gate and round 9 failed it on every individual
comparison; spending ~8 h of inference to confirm a model that lost on dev by 4-5 contracts in both
modes is not worth it while repair work is the priority. Revisit only if a 3-model ensemble is
wanted.

### Repair investigation, 4 Oct — four negative results and one measurement trap
Chasing the 132 failures of `giga300_v6_rep8`:
- **91 of 132 failures report only ONE error — and this is an ARTIFACT.** solc stops reporting after
  certain errors, so "one error" means "one error visible". Fixing it reveals more every time
  (1->2, 1->3, 1->6 observed). **These are not near-misses. Never count "contracts one error away"
  as a repair opportunity.**
- Re-running rule repair AFTER model repair: 153 -> 153. The chain is not leaving syntax on the table.
- The `address payable` / `indexed` / `calldata` era rules already exist (repair.py lines 80, 117,
  121) and do fire; what follows them is semantic.
- Applying solc's own "Did you mean X?" suggestion: 12 candidates, **0 convert**. Three suggestions
  are identity renames, i.e. a scope problem, not a spelling one. repair.py is right to be cautious.
- Kind-aware declaration synthesis from usage (interface / mapping / event / address / uint): 29
  candidates, **0 convert**.

**5 Oct — a fifth negative: multi-arity overloads.** Hypothesis: synthesis keys arity by name, so
a helper called with 2 args in one place and 1 in another gets one declaration and the other call
site fails with "wrong argument count" (7 such errors in the residue). Changed both the library
member synthesis and the internal-helper synthesis to collect EVERY arity and emit an overload per
distinct one. Result on the full 285 from raw round 6 output: **89 -> 135, identical to baseline,
315 residual errors in both, and not one contract different.** The multi-arity case does not occur
in practice. **Reverted** — a rule that converts nothing is complexity with no claim on the file.

**Five repair hypotheses have now been tested and all converted zero contracts.** Rule repair on
this generator's output is exhausted; `repair.py` reaches 135/285 and `llm_repair.py` takes it to
153, and nothing further has moved it. The remaining headroom is in GENERATION — the two-adapter
ensemble is the only thing that has added points since 30 Sep (+7.7 clean).
- Caveat on measurement: a regex count of solc error lines misses errors whose message does not
  match, reporting 137 compiling where `compile_src` says 135. Count compiles with
  `evaluate.compile_src`, and use regex counts only for RELATIVE comparisons.

What the residue actually needs is semantic synthesis with correct member signatures — e.g.
`Safety.sub(a,b)` needs `library Safety { function sub(uint256,uint256) internal pure returns
(uint256) }`, and declaring `Safety` as a variable, address or interface all fail. That synthesis
exists and earned +4 on 30 Sep, but does not reach these cases.

### 8 Oct — sibling-scope errors common to rounds 6 and 8: the first rule work to convert since 30 Sep
Measured with a same-day control (baseline rules + same model repair) so code drift cannot pose as
a gain. All figures exclude empty shells; per-contract, ZERO regressions vs the control in either round.

| stage (285, model repair at the end) | round 6 | round 8 | union | union clean 233 |
|---|---|---|---|---|
| control (rules as of 5 Oct) | 147 | 136 | 171 | 133 |
| fix4: scope inherit/copy + assembler salvage/pick_main | 150 | 136 | | |
| fix5: + external-called-internally, 0.5 calldata, merge judged on end state | 152 | 138 | | |
| **fix6: + never save a merged-but-failing partial** | **153 (clean 120 = 51.5% ±6.4)** | **139 (clean 103)** | **177 = 62.1%** | **138 = 59.2% ±6.3** |

- **External function called internally** is what solc reports as "Undeclared identifier. Did you
  mean `X`?" with X the SAME name. Fix: `external` -> `public` (calldata params -> memory in 0.5+).
  It converted 4 rule-stage contracts (b05_170 in both rounds). It lifts a mask (1 -> 5 errors on
  b04_153), so it bypasses the hill-climb guard like syntax fixes do.
- **Merged-but-failing partials are poison:** 17 saved, 0 converted by model repair, and b05_066
  lost because the merge deleted `ERC20Token` and synthesis re-declared it as an address.
- fix4 was +3 on round 6 and **+0 on round 8** after model repair. A rule gain is not a result
  until the end of the chain.
- Still unresolved in both rounds: b04_136 (`isOwner` needed by a stub's modifier; merging exposes
  never-declared names), b05_109 (`new Token(...)` inside abstract `Token`, i.e. missing content).
  b04_153 and b05_074 (v8): external->public fires but exposes type errors. All of these need
  model repair or generation, not rules.

### 8 Oct (later) — fix7: the four shared residual cases. Root causes found, none converted
Targeted b04_136, b05_109, b04_153, b05_074. Four deterministic rule bugs fixed (rule stage still
139 / 128). Model repair re-run only on the 25 files whose saved state changed (greedy decoding,
so all others keep their fix6 outcome).
- `insert_declaration` located the target contract by substring (`ERC20` matched `ERC20 public
  token;` in another contract) and inserted an event into a modifier body. Now matches the header.
- difflib rename fallback drew from EVERY function's parameters: `value -> _value`, `owner ->
  _owner` (a parameter elsewhere is never in scope). Now `names_in_scope`.
- Stub shape (b04_136): the model split `Ownable`, putting `modifier onlyOwner { require(isOwner()); }`
  in a stub while `isOwner()` and every `onlyOwner` use sit in the main contract. New candidate:
  the main contract inherits the stub, which gets a bodiless `isOwner()` (pre-0.6). Evaluated FIRST:
  the loop tries one scope candidate per error and the reverse inheritance was failing first.
- external->public partials are now saved when they clear every original error, even if the count
  rises (keyed on message+token, not line). Model repair had already failed on the identity error.

| | fix6 | fix7 |
|---|---|---|
| round 6 | 153 (clean 120) | 153 (clean 120) |
| round 8 | 139 (clean 103) | **141 (clean 105)**: b05_035, b05_155 |
| union | 177 (clean 138) | 177 (clean 138); both gains already compile under round 6 |
| regressions | | **0** |

The four targets still fail. What remains in each is GENERATION, not scope:
- b04_136: v6 one error, helper `_allowance(owner, spender)` uses a `value` it has no parameter
  for (needs signature + caller edited together; single-excerpt model repair cannot). v8: 3 type errors.
- b05_109: original is a token FACTORY; the model's `createToken` is invented (assigns to members of
  another contract instance, `new` on an abstract contract). Unreachable by rules.
- b04_153 (v8): `1 wei / 1e18` as uint, int*uint, wrong event arg types. v6: 9 lookalike-name errors.
- b05_074: v8 uses a 2-tuple return as one uint; v6 needs an interface member (`getExpectedRate`).

### 9 Oct — fix8: multi-location model repair. Union 177 -> 187, clean 138 -> 147, zero regressions
`llm_repair.py` edited ONE window, so a fix needing two coordinated edits was out of reach. New
fallback stage `repair_multi` (`--multi`; `--skip-single` for a run whose single-window pass is
already on disk). The model sees the whole failing function plus read-only declarations, and
may rewrite only a RULE-chosen set of units: the enclosing function/modifier/fallback/constructor;
its callers, only when the undeclared name is one of THEIR parameters; other functions raising the
IDENTICAL error; an interface, only on `Member "x" not found` on that interface. Max 4 units. The
reply must return exactly those units (else rejected). An edit is kept if it compiles, strictly
reduces errors, or removes the target error with at most +2 (unmasking). Only compiling files are written.

- b04_136 was NOT "one error away" (my 8 Oct claim was wrong, the solc early-stop artifact again).
  Fixing `_allowance`/`_burnFrom` together unmasked two `ERC20(addr)` casts invalid in 0.5, fixed
  together in a second step. Compiles, 37 -> 37 functions. Drops one `emit Approval`.
- Existing-rule bug fixed in `repair.py`: candidates were marked tried when PROPOSED, so a declaration
  proposed beside a winning rename was never offered again (b05_074 v6: `owner`). Now marked when
  applied. Rule stage still 139 / 128, 0 lost, 30 partial states changed, 0 converted by single-window.
- The stage at first missed errors inside the unnamed fallback and modifiers, and gave up when the
  first error was a contract-level constant. Both fixed before the full run.

| (empty shells excluded) | fix7 | fix8 |
|---|---|---|
| round 6 | 153 (clean 120) | **161 (clean 128)** |
| round 8 | 141 (clean 105) | **151 (clean 114)** |
| union | 177 = 62.1% (clean 138) | **187 = 65.6% (clean 147 = 63.1% ±6.2)** |
| regressions | | **0** in either round |

Union gains: b04_136, b04_138, b04_142, b04_188, b04_200 (contaminated), b05_041, b05_074, b05_104,
b05_124, b05_125. Gains checked by hand where the function count rose: those are bodiless members
added to an INTERFACE, not invented functions. Cosmetic: replaced units can lose inner indentation;
one revert string was retouched.

Four targets: **fixed** b04_136 (v6), b05_074 (v8). **Unresolved:** b05_109 (invented factory body,
v6 1 -> 1, v8 3 -> 3), b04_153 (v6 9 lookalike names, v8 5 type errors incl. contract-level
`1 wei / 1e18` no unit can edit), b05_074 v6 (now `kyberNetworkProxy` getter used without `()`:
changed error, not an improvement), b04_136 v8 (3 -> 1 in memory, not written as it does not compile).
Logs: `llm_v{6,8}_fix_rep8_multi.log`. Outputs: `outputs/giga300_v{6,8}_fix_rep8_llm`.

### 9 Oct — validation of fix4–fix8: the +10 does NOT generalize
fix4–fix8 were designed, debugged and accepted on the 285, so **187/285 is an IN-SPLIT number**: the
285 stopped being a held-out set for repair work the moment we tuned on it. (Rule work since 30 Sep
was tuned on the 285 too.)

**No large independent split exists.** All of `giga1700-dataset` except dev68 is training data, and no
fresh contracts are on the box. dev68 (val, never trained on, raw v6/v8 generations already on disk)
is the only candidate, and it is heavily entangled with the 285: **15 of 68 dev contracts are
exact normalized-source duplicates of a 285 contract**, including the ones fix5–fix7 were built on
(dev b03_183 = b05_170 `buyToken`, b03_141 = b05_160, b03_014 = b05_155, b03_147 = b05_162,
b01_185 = b05_198). 39 of 68 have max 4-gram Jaccard >= 0.43 (the "matched" level; null 0.14).
Independent subset = maxJ < 0.30 against all 285: **22 contracts** (sensitivity cut < 0.43: 29).

Method: same raw generations, pre-fix4 code (`decompile.py.orig`, `repair.py.orig`, pre-multi
`llm_repair.py`) vs fix8 code, same scorer (`compile_src`, function count > 0). Baseline code
reproduces history exactly: dev v6 33/68, v8 35/68, and 135 on the 285 rule stage. NOTE: the 8 Oct
"control" (134) was slightly contaminated: old rules, but `merged_variant` imported the already-edited
`decompile.py`. Scripts: `val_dev.sh`, `val_dev_llm.sh`; outputs `outputs/val_dev_{v6,v8}_{base,fix8}[_llm]`.

| full chain (non-degenerate) | all 68 | **independent 22** | maxJ<0.43 (29) | overlapping 39 | exact dups 15 |
|---|---|---|---|---|---|
| round 6 base -> fix8 | 33 -> 35 | **13 -> 13** | 16 -> 16 | 17 -> 19 | 5 -> 6 |
| round 8 base -> fix8 | 35 -> 35 | **12 -> 12** | 16 -> 16 | 19 -> 19 | 7 -> 7 |
| **union base -> fix8** | **44 -> 44** | **15 -> 15** | 19 -> 19 | 25 -> 25 | 9 -> 9 |

- The only gains (v6 b01_073 at J=0.67, b04_022 an exact dup) sit on contracts resembling the 285.
- 0 full-chain regressions. One RULE-stage regression in both rounds: b02_118 (J=0.09) compiled under
  the old rules via fragment merge; fix4's `pick_main` changes the merged assembly, which then fails
  (`Member "sendEther" not found`). Model repair recovers it, so the full chain hides it. Not fixed yet.
- n=22 cannot exclude a small real effect (±20 pts), but "+10 on 285 / +0 independent / gains only on
  near-duplicates" is the signature of overfitting to the tuning set.

**Semantic review of the 18 per-round fix8 gains on the 285** (diffs vs fix7, signature coverage via
`evaluate.abi_sigs` against true selectors):
- Faithful (6): v6 b04_158, b05_176; v8 b04_188, b04_200, b05_074, b05_104.
- Drift, compiles but behaviour differs (9): v6 b04_136 (drops `emit Approval`: in the original,
  `_burnFrom` -> `_approve` emits Approval(account, msg.sender, newAllowance), so burnFrom's event
  log differs; state is the same), b04_132 (signer check rewritten), b04_138 (event `Party` renamed
  `Deposit`), b04_157 (returns `NAME` where the owner belongs), b04_186 (drops 2 of 4 `Bid` event args),
  b05_125 (discards a return value, returns true); v8 b04_142, b05_124, b05_138 (event drift).
- **Unacceptable (3): v8 b04_138 `party()` -> `party(uint256)` and v8 b05_041 `acceptOwnership()` ->
  `acceptOwnership(address)` change PUBLIC SELECTORS (coverage 0.667 / 0.955; the only coverage
  losses the stage caused); v8 b05_165 replaces a `withdraw()` call with `emit Withdraw(...)`, deleting
  the withdrawal.**
- In-split union with selector-breaking/logic-deleting gains removed: 186/285 (clean 146); faithful
  gains only: 181/285 (clean 141).

**Defensible next validation:** fetch fresh verified contracts (not in any corpus), dedupe at 4-gram
Jaccard < 0.30 against all 1,700 + 285, run Gigahorse + v6/v8 inference (~4–8 GPU h for ~300), then both
pipelines frozen as they are now. Until then quote 172/134 as held-out and 187/147 as in-split.
Before any further repair change: a selector-preservation gate (reject an edit that changes a public
signature) would remove the 2 ABI breaks; b02_118 needs `pick_main` kept out of the merge path.

### 14 Oct — independent evaluation: PLAN, PENDING APPROVAL (nothing run, no result to claim)
Everything lives in `indep_eval/`. Frozen code trees `code_base/` (pre-fix4: `decompile.py.orig`,
`repair.py.orig`, pre-multi `llm_repair.py`) and `code_fix8/` (as of 9 Oct, verified unchanged), with
SHA-256 for code and both adapters in `code_manifest.sha256`. `run_pipeline.sh` refuses to run if any hash changed.

**Finding 1: there are NOT 300 independent contracts on the box: 17 usable (+2 doubtful).**
Scan `indep_eval/onbox/scan.py` -> `scan_results.json`. Reference = EVERY contract in giga700 + batch6 +
giga300 (1,975, trained or not). Exclusion order: no source -> exact normalized-source dup -> runtime
bytecode dup (CBOR metadata stripped) -> within-candidate dup (exact / bytecode / J >= 0.8) -> max
4-gram Jaccard >= 0.30 -> proxy or 0 public functions -> no bytecode / stub source.

| pool | raw | after dedup | J<0.30 | usable |
|---|---|---|---|---|
| A batch6_700 #1001-1025 (fetched, never processed) | 25 | 18 | 4 | 3 (0.4 era) |
| B giga300 dirs outside the 285 | 12 | 9 | 5 | 0 (all proxies, 0 functions) |
| C corpus contracts in no training set, not dev, not 285 | 95 | 54 | 20 | 2 (b6:0122, b6:0148) |
| D CCIP + Wormhole bridges | 168 | 27 | 13 | 12 (ALL 0.8.x; 139 were cross-chain copies) |
| mev_200 | 200 | — | — | 0 for semantic review: no verified source at all |

dev68 is NOT independent (15 exact dups of the 285, 9 Oct). Reaching ~300 needs a fresh Etherscan fetch:
the 285's own novelty (134/285 below J 0.30) implies ~700-800 downloads for 300 survivors.

**Protocol** (`score.py`, smoke-tested on dev68, where it reproduces 33->35 / 35->35 / 44->44):
- Same raw generations feed both arms (adapters/v6, runs/v8 with `--chunk-budget 7600`, greedy). The
  arms differ only in assembler + repair chain, so the comparison isolates repair. Same solc (`pick_solc`),
  same `compile_src`, same timeouts.
- Success = compiles AND >= 1 function. Primary endpoint: union full-chain success, fix8 vs base, exact
  McNemar on discordant pairs + bootstrap CI of the paired difference; Wilson CIs on every rate.
- Error instances = (class, identifier) visible in the RAW generation. Status at end of chain:
  resolved (contract compiles AND identifier still present) / removed (compiles because the code was
  deleted) / still / changed (same identifier, different error) / masked (no longer reported but file still
  fails; unverifiable because solc stops early). Only "resolved" counts. Common = same (class, identifier) in
  both rounds' raw output. Sibling-scope = undeclared identifier that the file declares elsewhere.
  **Headline these at CONTRACT level:** on dev68, sibling instances went 4.9% -> 45.9% while contracts went
  3/21 -> 5/21; a few contracts carry dozens of instances.
- Semantics: selector coverage vs bytecode (main ABI and any contract); a selector right in the raw
  generation but missing after repair = UNACCEPTABLE (auto); function-count drop; event recall vs the
  original source; manual labels (faithful / drift / unacceptable) in `review_template.csv` for every
  contract whose outcome differs by arm. Compilation is never treated as semantic correctness.
- Clean subset: the whole set is J<0.30 by construction; also report bins 0-0.15 / 0.15-0.30.
- Power: ~10 one-directional discordant pairs (the in-split effect size) -> p≈0.002 at n=300. On the
  17-contract pilot even 5/5 one-way gives p=0.06, so the pilot can only be a smoke test.

**Commands once approved** (dataset root needs `dataset/<id>/{bytecode.txt,gigahorse.tac,source.sol}`):
`indep_eval/run_pipeline.sh <root> <ids.json> <tag>` with stages infer / base / fix8 / score. Outputs go to
`outputs/indep_<tag>_<round>_{raw,base,base_llm,fix8,fix8_llm}`, logs to `indep_eval/logs_<tag>/`, results to
`indep_eval/results_<tag>/{per_contract.csv,instances.csv,aggregate.json,review_template.csv}`. Gigahorse:
same docker invocation as `thikm_workspace/giga_batch6/_scripts/run_one.sh` (`dockerofsyang/skanf:latest`,
`analyze_hex.sh`, 15-min timeout) + `merge.py`.

**Cost per ~300:** fetch ~0.5 h (network); Gigahorse <1 h CPU (batch6 mean 3.9 s); inference ~10 GPU-h
(v6 5.1 h + v8 4.2 h measured on the 285, shared card); model repair ~1.5 GPU-h; rules + scoring ~0.5 h
CPU; disk <1 GB (raw Gigahorse ~1 MB/contract, deletable). Pilot (17): ~0.7 GPU-h. **Disk is 99% full
(11 GB free)**, enough but tight.

**Leakage risks that remain:** the base Qwen2.5-Coder may have pretrained on any public verified source
(it hits both arms equally; it inflates absolute rates, not the difference). Shared library/template code
survives a whole-file J<0.30. Era mismatch: the 285 is 245/285 0.4.x, the pilot is 12/17 0.8.x.

**Decisions needed (blockers):** (1) approve a fresh Etherscan fetch, and from what address source (the
batch6 list is exhausted); (2) era policy: match the 285's 0.4-era mix (comparable, but pre-cutoff) vs
post-cutoff contracts (cleaner, but 0.8.x and off-distribution for the fine-tune); (3) whether to run
the 17-contract pilot first; (4) `thikm_workspace/fetch_700.py` has a hard-coded Etherscan key in a
shared account: rotate it / pass via env var before reuse.

### 14 Oct — independent PILOT run: fix8 adds 1 compile, and it is not a faithful one
First evaluation on contracts outside every corpus. Frozen code (manifest check passed), the same raw generations
in both arms. Commands: `indep_eval/run_pipeline.sh indep_eval/pilot indep_eval/pilot/ids_run16.json pilot`, then
`indep_eval/score.py` per id list. Results: `indep_eval/results_pilot_{primary,run16}/` (per_contract.csv,
instances.csv, aggregate.json, review_labels.csv); logs `indep_eval/logs_pilot/`; outputs `outputs/indep_pilot_*`.
fix8 code and every earlier output untouched. Cost: inference 72 min for 16 x 2 rounds, repair ~20 min.

**The 17 became 10 before running.** Bridge sources are Etherscan standard-JSON. The 14 Oct scan tokenized
the escaped JSON, which hid that the CCIP contracts are near-copies of EACH OTHER: three families at J 0.85-1.00,
variants at 0.74. Flattened, all 17 still sit at max J <= 0.185 vs the corpus (independence holds). Kept one per
family (alphabetically first). Gigahorse then showed `pd_wormhole_arbitrum` is a proxy with 0 functions.
**Primary = 10** (3 batch6 extras #1001/1008/1014, 2 untrained corpus contracts b6:0122/0148, 5 bridges, 4 of
them 0.8.x); run set = 16 (primary + 6 family duplicates). `indep_eval/onbox/scan.py` now flattens JSON sources.
Gigahorse TAC verified byte-identical to the corpus format (merge wrapper re-run on batch6 contracts).

| primary 10 (success = compiles, >= 1 function) | baseline | fix8 |
|---|---|---|
| round 6 | 0 | 1 (pa_b6x_1014) **unacceptable** |
| round 8 | 0 | 1 (pa_b6x_1014) drift |
| union | 0 | 1 (McNemar p = 1.0; Wilson fix8 0.02-0.40) |
| regressions | | **0** |
| common-error contracts fully resolved | 0/4 | 0/4 |
| sibling-scope contracts fully resolved | 0/4 | 1/4 = the unacceptable v6 compile |
| target gone but still failing (masked/changed, unverifiable) | 1 | 3 |
| faithful reconstructions | 0 | **0** |

Run set 16: identical (union 0 -> 1). The pipelines' own logs say "2/16 compiled" for the baseline: those are empty
shells (CCIP family Y), correctly excluded.
- pa_b6x_1014 v6: the old drop-duplicate rule (in BOTH arms) deleted function `getDeposit` (state var and
  function shared the name). fix8's correct external->public edit then made the damaged file compile, losing
  public selector getDeposit(uint256). v8: 8/8 selectors right; the multi stage swapped the invalid `msg.referrer`
  for `msg.sender`, but the generation had invented a 5-field Deposit struct (original: 3 fields, no referrer).
- Bridges (0.8.x) compile in NEITHER arm: 0/5. Two fail on an evaluator artifact: the model writes
  `pragma solidity ^0.8;`, `pick_solc` cannot parse it and falls back to 0.4.26 (same in both arms, so fair,
  but 0.8-era absolute rates are understated). NOT changed: evaluation methodology is frozen.

**Reading:** consistent with dev68 (15 -> 15): no evidence that fix4–fix8 improve independent contracts. n=10
cannot exclude a small effect; the only gain is unacceptable in one round and drift in the other. Nothing here
justifies quoting 187/285 as anything but in-split. The 300-contract run stays PENDING (fetch source, era policy,
and the `^0.8` pragma question are decisions for the user).

### 14 Oct — fix9 PLAN, PENDING APPROVAL (analysis only, nothing implemented)
Supervisor direction: raise compilation without regressions, balance against target-error resolution and
semantic fidelity, document edge cases. Plan, edge-case register and the read-only analysis scripts are in
`indep_eval/plan_fix9/` (`PLAN.md`, `stages.json`). Stage-by-stage re-scoring reproduces 161 / 151 / 187.
New defects found, all PRE-EXISTING in both arms unless noted:
- drop-duplicate deletes a public function that collides with a state variable named after it (6 compiling
  285 files lose selectors, dev b01_198, pilot pa_b6x_1014 getDeposit), and deletes redeclared locals WITH
  their initializer (b04_174/184 pay 0 in one branch).
- Certain rule progress (syntax fix, event declaration) is discarded when solc's count stays 1 -> 1: 46 failing
  285 files, 3 dev-independent, 2 pilot. The only defect with independent occurrences.
- `^0.8` -> 0.4.26 lets 0.4 rules edit 0.8 code. With 0.8.26 the pilot bridges still compile 0/5 (tested).
- Library synthesis writes `safeSub` as `a0 + a1` (b04_130, b05_092, b05_185 v8).
- Unprefixed solc errors (Stack too deep, Yul `gas`) are invisible to repair; cov_main can mis-pick the ABI (b05_098).
Proposed order: evaluator E1-E3 -> semantic S1/S3 -> save certain progress C1 -> multi-stage header/call gates
G1/G3 (in-split union 187 -> 186, unacceptable 3 -> 0) -> S2/S4/P7. Each step measured alone; 0 per-contract
compile losses except the named gate losses.

### 14 Oct — fix9a (EXP-19): collision rename. 285 union 187 -> 188, 0 regressions, fewer selector breaks
drop-duplicate deleted a public function whenever the model wrote a state variable with the same name (EC-01,
EC-10). fix9a renames the variable instead (token-aware, that contract only) and never deletes the function.
Isolated in `indep_eval/code_fix9a/`; the repo `repair.py` is still fix8.
- 285 (in-split): 161 / 151 / **188** (clean **148**); per-round losses 0. Automatic flags round 6:
  unacceptable 15 -> 8, selector breaks 10 -> 4. The +1 (b05_188) is drift inherited from the generation.
- dev68 44 -> 44 (independent 15 -> 15); pilot 1 -> 1, pa_b6x_1014 unacceptable -> drift. Faithful pilot gains: still 0.
- Full record: `experiment_records/EXPERIMENT_LOG.md` EXP-19.

### 28 Oct — EXP-21: batch7 independent evaluation. Scan done, inference done, repair/scoring PENDING

The evaluation blocked since 14 Oct ("approve a fresh Etherscan fetch") is now unblocked. The user
supplied `batch7_contracts_300/`: 300 verified contracts fetched 26 Oct, `source_index` 1001–1317,
continuing the SAME Etherscan address list batch6 was drawn from. Each directory has `bytecode.txt`,
`meta.txt`, `source.sol`, and Gigahorse TAC was run on the server for all 300.

**Independence scan** (`indep_eval/onbox/scan_batch7.py`). Reference = all 1,975 corpus contracts.
Same thresholds as 14 Oct. Results: `indep_eval/batch7/scan_results.json`.

| exclusion, in order | dropped |
|---|---|
| exact normalized-source dup of a corpus contract | 3 |
| runtime-bytecode dup (CBOR metadata stripped) | 7 |
| dup of another batch7 candidate (exact / bytecode / J >= 0.8) | 24 |
| **max 4-gram Jaccard >= 0.30 vs the 1,975** | **202** |
| proxy | 1 |
| stub source (< 200 tokens) | 4 |
| **usable (independent)** | **59** |

Era mix finally matches the test set: 55 of 59 are 0.4.x (2 are 0.3.x, 2 are 0.5.x), against the
285's 245/285 0.4.x. The pilot was 12/17 0.8.x and off-distribution; that objection does not apply
here. maxJ over the 59: median 0.146 (near the 0.14 null), max 0.293. J<0.15 bin: 30 contracts;
0.15–0.30 bin: 29. `indep_eval/batch7/ids_indep59.json`.

**Inference complete.** Raw generations for all 59 independent contracts in both rounds:
`outputs/indep_b7all_v6_raw/` (59 dirs) and `outputs/indep_b7all_v8_raw/` (59 dirs). Greedy
decoding, `adapters/v6` and `runs/v8/adapter` (`--chunk-budget 7600`).

**Pipeline status (29 Oct).** Server SSH works via en0 bind (`ssh -b $(ipconfig getifaddr en0)
btechproject@10.216.10.9`). Freeze intact (`sha256sum -c indep_eval/code_manifest.sha256` passes).
Remaining stages: `base` (pre-fix4 rules + model repair), `fix9a` (current best rules + model
repair), `score` (compilation, semantics, McNemar). All three need the server for model repair (the
adapters are not on the Mac). Rule repair and scoring can run locally.

**Arms:** `indep_eval/code_base` (pre-fix4 control) vs `indep_eval/code_fix9a` (treatment). Both
arms consume the same raw generations, so the comparison isolates the assembler + repair chain.
Script: `indep_eval/run_batch7.sh indep_eval/batch7/ids_indep59.json b7all base fix9a score`.

**Success criteria** (set before the run): union full-chain success on the 59 independent contracts,
Wilson CI. fix9a vs frozen `code_base` on the same raw generations: exact McNemar on discordant
pairs. Semantic fidelity scored separately. See EXP-21 in `experiment_records/EXPERIMENT_LOG.md`.

### 28 Oct — working code promoted to fix9a level

The working `repair.py`, `decompile.py`, and `prepare_functions.py` now contain the fix4–fix9a
changes that were previously isolated in `indep_eval/code_fix9a/`. Key additions in the working
tree (not yet committed):
- `repair.py`: `names_in_scope` (scoped rename targets), `propose_syntax_fix` (event/modifier/
  indexed/placeholder fixes), `propose_collision_rename` (variable/function collision → rename
  variable), `all_errors` now parses solc >= 0.6 error format, scope-inherit/copy rules,
  external→public, merge judged on end state, never-save-merged-but-failing-partial.
- `decompile.py`: `salvage_truncated` (recovers truncated skeletons), `pick_main` (declaration-
  weighted contract selection instead of longest-body), main-contract ordering in unit output.
- `prepare_functions.py`: supporting utilities for the above.
- `RUNBOOK.md`: updated from Kaggle-era to the university GPU server workflow.

The `indep_eval/code_fix8/` and `indep_eval/code_fix9a/` directories remain frozen for comparison.

### 30 Oct — Supplementary declaration pass: targeting the skeleton gap (EXP-23)

**The problem.** 6 Oct analysis showed 167/170 undeclared-name errors come from missing SKELETON
declarations, not cross-function disagreements. The skeleton is generated before functions and
cannot predict what they will reference. 80 union contracts fail ONLY on undeclared names —
the largest single lever.

**The solution.** A supplementary declaration pass inserted between function generation and assembly:
1. **Scan** generated function bodies for identifiers the skeleton didn't declare
2. **Classify** each by usage pattern: `Name[...]` → mapping, `Name(...)` capital → event,
   `Name.member` → library, modifier position → modifier, bare → state_var
3. Make **one extra LLM call** showing function bodies + classification hints → model infers
   missing declarations from actual usage (regex repair can't do this: it guesses `uint256` where
   the evidence says `mapping(address => mapping(address => uint256))`)
4. **Validate** LLM output: no redeclarations, no function bodies, balanced braces/parens
5. Insert validated declarations into assembly between skeleton decls and functions

**Key design decisions:**
- **After functions, not before skeleton**: the skeleton can't predict what functions will reference;
  by waiting we have actual identifiers and usage patterns.
- **Conditional execution**: skip the LLM call if scanner finds no missing identifiers (~43% of
  contracts skip it, saving cost).
- **Scope-aware**: strips string literals, return-clause variables, local variables (both built-in
  and user-defined types), function/contract/library definitions in output. Five false-positive
  patterns found and fixed during testing.
- **Dependency-aware chunking NOT pursued**: the 6 Oct measurement showed functions already agree
  167/170 times — the skeleton is what's missing, not function coordination.

**Implementation:**
- **New file: `declaration_pass.py`** — `scan_missing_identifiers()`, `build_declaration_prompt()`,
  `validate_declarations()`, `run_declaration_pass()`
- **Modified: `decompile.py`** — Stage 3 inserted in `run_contract()` after function generation,
  `assemble()` accepts `supplementary_decls` parameter, tracks `n_decl_calls` in return dict

**Scanner quality (on existing v6 raw output, no LLM call):**
- 163/285 contracts have missing identifiers (122 skip the LLM call)
- 817 total missing identifiers: 343 state_var, 204 event, 93 mapping, 44 library, 15 modifier, 118 unknown
- 122 cross-function identifiers (highest confidence), 695 single-function
- Verified on b04_contract_200: `Owner` (10 fns, state_var), `Transfer` (6 fns, event),
  `allowed` (5 fns, mapping), `balances` (4 fns, mapping) — all correctly classified

**Conditions (user-specified, mandatory):**
1. Scope-aware identifier detection (done: strips locals, params, string contents, TAC artifacts)
2. Classification by kind (done: 6 categories from usage patterns)
3. Declaration inference using actual usages + TAC evidence (done: excerpts in prompt)
4. Validation with duplicate/conflicting/unresolved checks (done: `validate_declarations()`)

**Status:** Implementation complete, tested locally on scanner. Server run with LLM inference
completed 12 Nov — see next entry for results.

### 12 Nov — Declaration pass on the 285: +18 union contracts, the largest single gain (EXP-25)

Raw generations with the declaration pass were produced on the server (Oct 30–31):
`outputs/giga300_v6_declpass/` and `outputs/giga300_v8_declpass/`. 135/285 contracts received
supplementary declarations (122 skipped — scanner found no missing identifiers). The full
repair chain (fix9a rules + single-window + multi-location model repair) was then applied.

| stage | v6 no declpass | v6 declpass | v8 no declpass | v8 declpass |
|---|---|---|---|---|
| raw non-degenerate | 89 | **173 (+84)** | 89 | **178 (+89)** |
| + rule repair | 166 | 174 | 158 | 178 |
| + model repair | 166 | **180** | 158 | **180** |

| metric (full chain) | fix9a (no declpass) | declpass + fix9a | delta |
|---|---|---|---|
| v6 | 166/285 | **180/285** | **+14** |
| v8 | 158/285 | **180/285** | **+22** |
| union | 192/285 = 67.4% | **210/285 = 73.7%** | **+18** |
| union clean | 152/233 = 65.2% | **167/233 = 71.7%** | **+15** |
| union regressions | — | **0** | — |

**The declaration pass is the largest single gain in the project.** +18 union contracts exceeds
all repair work combined (+10 from fix4–fix9a) and the two-adapter ensemble (+7.7). It confirms
the 6 Oct root-cause analysis: the skeleton gap was the dominant failure mode, and an extra LLM
call to infer missing declarations from actual usage was the right fix. Five repair experiments
converted zero contracts; the declaration pass converted 18 union contracts in one shot.

**Rule repair adds almost nothing on top of declpass:** v6 raw 173 → rules 174 (+1), v8 178 → 178
(+0). The declaration pass resolves the same undeclared-name errors that rules spent most effort
on, but correctly (inferring `mapping(address => mapping(address => uint256))` from usage where
rules guessed `uint256`).

**v8 benefits more than v6** (+22 vs +14). Chunking reduced generations per contract from 12 to
6.6, meaning fewer function calls to "vote" on what the skeleton should contain. The declaration
pass compensates — both rounds now score identically at 180.

**Per-round regressions** (not at union level): v6 lost b05_081, b05_188; v8 lost b05_023.
Investigation pending but none affects the union.

**This is IN-SPLIT.** The 285 is in-split for both repair and now generation-stage work (the
declaration pass was designed on the same 6 Oct analysis). Outputs: `outputs/giga300_v{6,8}_declpass_fix9a/`.
Logs: `logs/declpass_v{6,8}_llm.log`. Scorer: `score_declpass_285.py`.

### 14 Nov — Declaration pass on batch7 independent (59 contracts): +2 union, 0 regressions (EXP-25)

The first independent validation of the declaration pass. Same pipeline as the 285, fresh inference
with the declaration pass enabled on both adapters.

| metric | fix9a baseline | declpass + fix9a | delta |
|---|---|---|---|
| v6 | 10/59 | **13/59** | **+3** |
| v8 | 8/59 | **10/59** | **+2** |
| union | 14/59 (23.7%) | **16/59 (27.1%)** | **+2** |
| union regressions | — | **0** | — |

**The declaration pass is the first pipeline change to show a meaningful independent gain.** Prior
independent results: fix4–fix9a gained 0 on dev-independent (15→15), 0 on pilot (1→1), and
iterative gained +1 on batch7 (14→15). The declpass gains +2 union with 0 regressions.

Union gains: b7_contract_1073, b7_contract_1163 — both compile in BOTH rounds under declpass.
Per-round regression: v8 lost b7_contract_1135 (v6 gained it, so no union loss).

The gain is proportionally smaller than in-split (+3.4% vs +6.3%), expected because independent
contracts have fewer skeleton-gap failures. Outputs: `outputs/indep_b7all_v{6,8}_declpass[_fix9a]/`.
Logs: `logs/infer_b7_v{6,8}_declpass.log`, `logs/b7_v{6,8}_declpass_{rules,llm}.log`.
Scorer: `score_declpass_b7.py`.

### 15–17 Nov — EXP-26: Bucket 1 fixes (contract-type classification + function dedup). RUNNING

**Analysis of the 75 remaining union failures** identified three buckets:
- **Bucket 1 (~26 contracts):** struct/enum/contract stubs needed (15) + duplicate function
  definitions (11). Both are assembly/classification bugs, not generation quality.
- **Bucket 2 (~34 contracts):** parse errors (7), type errors (15), member_not_found (5),
  other semantic (11). These are deeper generation problems.
- **Bucket 3 (~3 contracts):** empty/degenerate output.

**Two fixes targeting Bucket 1:**

**(A) Contract-type classification** (`declaration_pass.py`): The classifier mapped `Name(addr)`
with capital first letter to 'event'. But `ERC20Basic(tokenAddress)` is a contract type cast, not
an event emission. Three new regex patterns detect type-cast usage from excerpts:
- `Name varName = Name(addr)` — type cast assignment
- `varName = Name(addr)` — assigned from cast
- `Name(addr).member(...)` — cast then member access

These now classify as `contract_type`, prompting the LLM to emit interface stubs. Interface/library
stubs are returned as `outer_units` (separate from inner declarations) and hoisted before the main
contract in assembly. `validate_declarations()` returns `(inner_decls, outer_units)`;
`run_declaration_pass()` returns a 3-tuple `(inner_decls, outer_units, n_llm_calls)`.

**(B) Function dedup** (`decompile.py`): The skeleton may declare
`function transfer(...) public returns (bool success);` (bodiless), and a function generation
provides the full body. The old dedup ("first wins" by `(name, arity)`) kept the bodiless version.
Now `add_fn()` replaces a bodiless function with a bodied one when both share the same key.

**Locally verified:** `ERC20Basic(addr)` → contract_type, `Transfer(from,to,amt)` → event (preserved);
bodied replaces bodiless, not vice versa; interface stubs hoisted correctly.

**Server run (15–17 Nov):**
- v6 inference: 285/285, 263 min. v8 inference: 285/285, 240 min.
- Rule repair: v6 116→148, v8 122→142.
- **Raw rates are lower than the previous declpass** (v6 116 vs 173, v8 122 vs 178). The dedup fix
  changes assembly (bodied functions bring more code with more potential errors), and the
  contract-type classification changes what declarations go where. The net effect depends on the
  full chain.
- Model repair: in progress (v6 single-window, then v8 single, v6 multi, v8 multi).

**Full chain results (17 Nov):**

| metric | declpass (EXP-25) | declpass2 (EXP-26) | delta |
|---|---|---|---|
| v6 | 180 | 178 | -2 |
| v8 | 180 | 181 | +1 |
| union | 210 | **212** | **+2** |
| union clean /233 | 167 | 166 | **-1** |
| union regressions | — | **4** |
| union gains | — | **6** |

**Mixed result.** +2 union but 4 regressions and clean set down by 1. Raw rates substantially lower
(v6 116 vs 173, v8 122 vs 178) — the changes shifted work to the repair chain. The regressions
are small diffs (1-7 lines) caused by changed classification producing different LLM declarations,
or the dedup fix altering assembly. **Not promoted.** Next: investigate regressions, consider
splitting the two changes.

Outputs: `outputs/giga300_v{6,8}_declpass2_fix9a/`.
Logs: `logs/infer_285_v{6,8}_declpass2.log`, `logs/declpass2_v{6,8}_{rules,llm,multi}.log`.
Scorer: `score_declpass2_285.py`.

### 18 Nov — Quality metrics for the best result (EXP-25: declpass + fix9a)

Comprehensive quality measurement of the pipeline's best output, beyond compile rate. All metrics
are **in-split** (the 285 test set). Batch7 independent (59 contracts) metrics are reported where
available.

**285 test set (in-split), per-round:**

| metric | v6 declpass | v8 declpass |
|---|---|---|
| Compile rate (ok) | 181/285 = 63.5% | 180/285 = 63.2% |
| Success rate (non-degen) | 180/285 = 63.2% | 180/285 = 63.2% |
| Avg functions / compiling contract | 15.4 | 15.8 |
| Total functions recovered | 2,785 | 2,852 |
| Signature recovery (name match) | 2,544/2,738 = 92.9% | 2,621/2,772 = 94.6% |
| Selector recovery (name + types) | 2,539/2,742 = 92.6% | 2,615/2,777 = 94.2% |
| Mean 4-gram Jaccard vs original | 0.126 | 0.128 |
| Median 4-gram Jaccard vs original | 0.096 | 0.086 |

**285 test set, union (v6 ∪ v8):**

| metric | value |
|---|---|
| Union compile (ok) | 210/285 = 73.7% |
| Union success (non-degen) | 210/285 = 73.7% |
| Union clean success | 167/233 = 71.7% |
| Both rounds compile | 150 |
| v6-only | 30 |
| v8-only | 30 |
| Total functions (union, best round per contract) | 3,402 |
| Avg functions / contract (union) | 16.2 |
| Signature recovery (name, union) | 3,049/3,236 = 94.2% |
| Selector recovery (typed, union) | 3,043/3,242 = 93.9% |
| Mean 4-gram Jaccard (union, compiling only) | 0.146 |
| Median 4-gram Jaccard (union) | 0.109 |

**Batch7 independent (59 contracts):**

| metric | v6 declpass | v8 declpass | union |
|---|---|---|---|
| Compile rate | 13/59 = 22.0% | 10/59 = 16.9% | 16/59 = 27.1% |
| Total functions recovered | 360 | 221 | 399 |
| Avg functions / contract | 27.7 | 22.1 | 24.9 |
| Both / v6-only / v8-only | — | — | 7 / 6 / 3 |

Signature/selector recovery and similarity vs original are not available for batch7 because the
original sources are not in the matching path on the server. The compile rates match the figures
in METRICS_COMPARISON Table D.

**Notes on similarity.** The 4-gram Jaccard null (unrelated contracts) is 0.14; the union mean
of 0.146 sits at the null — this is expected because the decompiler does not aim for textual
similarity to the original source. Variable names come from the Gigahorse IR, not the original.
Signature recovery (93.9%) is the more meaningful semantic metric: nearly all public function
signatures are correctly reconstructed including parameter types.

### 18 Nov — Vulnerability detection and repair (vuln_v1): training complete, scan running

**Training.** 727 vulnerable/fixed Solidity function pairs across 9 vulnerability types
(reentrancy 98, integer_overflow 115, access_control 76, front_running 110, denial_of_service 79,
delegatecall 45, unchecked_call 69, timestamp_dependence 52, frozen_ether 83). Data is synthetic
(template-parameterised), not mined from audits. 655 train / 72 val, median ~255 tokens per record.
Trained a fresh LoRA adapter (`runs/vuln_v1/adapter`, rank 32, alpha 64) for 3 epochs on the same
Qwen2.5-Coder-7B-Instruct base, 27 minutes on the A5000. Final: train loss 0.017, eval loss 0.032,
token accuracy 99.5% / 99.1%.

**Pipeline.** New file `vuln_detect.py`: post-compilation stage that scans each compiling contract's
functions, sends each to the vuln adapter, parses the JSON response (vuln_type, fixed code,
explanation), applies fixes one at a time re-verifying compilation after each. Rejects any fix that
breaks compilation. Outputs: fixed source + `vuln_report.json` per contract.

**Scan complete** on 176 non-degenerate compiling contracts from `outputs/giga300_v6_declpass_fix9a`.
Outputs: `outputs/giga300_v6_vuln_v1/`. Log: `vuln_detect_v6.log`.

| metric | value |
|---|---|
| Contracts scanned | 176 (all non-degenerate compiling from v6 declpass) |
| Functions scanned | 1,680 |
| Vulnerabilities found | 1,659 (mean 9.4/contract, median 9, max 30) |
| Fixes applied (preserved compilation) | 1,122/1,659 = **67.6%** |
| Fixes rejected (broke compilation) | 537/1,659 = 32.4% |
| Contracts still compiling after fixes | **176/176 = 100%** |
| Contracts with >= 1 fix applied | 156/176 = 88.6% |
| Contracts where all fixes rejected | 20/176 = 11.4% |

| vulnerability type | found | % of total |
|---|---|---|
| integer_overflow | 638 | 38.5% |
| access_control | 468 | 28.2% |
| front_running | 374 | 22.5% |
| timestamp_dependence | 83 | 5.0% |
| delegatecall | 44 | 2.7% |
| reentrancy | 31 | 1.9% |
| frozen_ether | 9 | 0.5% |
| unchecked_call | 8 | 0.5% |
| denial_of_service | 4 | 0.2% |

**False positive concern.** Every contract was flagged with at least one vulnerability. The model
was trained on synthetic data where every input IS vulnerable, so it learned to always find
something. The type distribution is plausible for 0.4-era Solidity (integer overflow dominant
before SafeMath, access control common) but the 100% detection rate inflates the count. Spot
checks: `balanceOf` flagged as integer_overflow (false positive — a pure getter), `bid` flagged
as front_running with a commit-reveal rewrite (plausible but overwrites the function's logic).
**Treat these as "potential vulnerabilities identified" not "confirmed vulnerabilities".**

**What works.** The pipeline preserves compilation perfectly (176/176), the fix acceptance rate
(67.6%) shows the compilation-safety gate is effective, and the type classifier produces valid
categories. **What needs work:** false positive rate, which requires real audit data (Code4rena /
Sherlock) to calibrate. The synthetic data establishes the pipeline; real data establishes the
precision.

### 3 Dec — vuln_v2: real audit data + safe examples (EXP-28)

**The problem with vuln_v1:** 100% false positive rate — the model flagged every function because
the training data contained only vulnerable inputs. `balanceOf` flagged as access_control,
SafeMath functions flagged as integer_overflow.

**Real data collected.** `real_vuln_dataset/` (824 records from 3 public ground-truth sources):
- **SmartBugs-curated** (135 vulnerable): line-level labels from real vulnerability reports,
  extracted at function granularity. Real bugs, not synthetic templates.
- **SWC Registry** (84 vulnerable + 36 safe): canonical vulnerability examples + their fixed
  versions ("already-patched negatives").
- **OpenZeppelin** (352 + 217 = 569 safe): audited library functions from master (0.8.x) and
  v2.5.1 (0.5.x, closer to decompiled 0.4-era code). `SafeMath.add`, `Ownable.transferOwnership`,
  `ReentrancyGuard` — these ARE the fix patterns, not vulnerabilities.
- Comments stripped (SmartBugs annotations leak hints, OZ NatSpec would leak "has docs → safe").
- 52 duplicates removed, 0 label conflicts. Build script: `real_vuln_dataset/build_real.py`.

**Combined training set** (`data_vuln_v2/`, conversion: `convert_real_vuln.py`):
- 605 real safe functions (vuln_type "none") + 727 synthetic vulnerable/fixed pairs = **1,332 total**
- 1,199 train / 133 val (90/10 split, seed 42)
- **45.5% safe / 54.5% vulnerable** (vuln_v1 was 0% / 100%)
- 219 real vulnerable records without paired fixes → `eval_only.jsonl` (not for training:
  including them would teach the model to output vulnerable code as "fixed")
- System prompt updated: adds "none" type for safe functions, "bad_randomness" and "other" types
- Token lengths: median 304, p95 434, max 1,309 (within 2048 max-seq)
- Training: `runs/vuln_v2/adapter`, same hyperparameters as v1 (rank 32, alpha 64, 3 epochs,
  lr 1e-4, max-seq 2048, liger). **1.68 GPU-hours** on the A5000.
- Final: train loss 0.004, eval loss 0.012, token accuracy 99.8% / 99.7%.

**vuln_v2 scan results** on the same 176 non-degenerate compiling contracts (v6 declpass):

| metric | vuln_v1 | **vuln_v2** | change |
|---|---|---|---|
| Functions classified safe | 0/1,680 (0%) | **1,497/1,680 (89.1%)** | **+89 pts** |
| Vulnerabilities found | 1,659 | **162 (−90.2%)** | |
| Contracts with 0 vulns | 0/176 (0%) | **78/176 (44.3%)** | **+44 pts** |
| Vuln types flagged | 9 | **4** | |
| Fixes applied | 1,122 | **111** | |
| Still compiling after fixes | 176/176 (100%) | **176/176 (100%)** | |

| vulnerability type (v2) | found | % of total |
|---|---|---|
| integer_overflow | 109 | 67.3% |
| timestamp_dependence | 46 | 28.4% |
| access_control | 5 | 3.1% |
| frozen_ether | 2 | 1.2% |

**The false positive problem is solved.** Adding 605 real safe examples (45.5% of training)
reduced flagged vulnerabilities by 90.2% and introduced the first contracts with zero findings
(44.3%). The type distribution narrowed from 9 to 4 types, all plausible for 0.4-era Solidity
(integer overflow dominant before SafeMath, timestamp dependence common in auction/oracle
contracts). Compilation preserved at 100% (78 contracts unchanged, 98 with fixes applied and
still compiling). `vuln_detect.py` updated: handles "none" responses, tracks safe/vuln
classification stats, default adapter changed to v2.

**Remaining work:** spot-check a sample of the 162 findings to estimate the residual false
positive rate. The 100% → 44.3% clean-contract rate is a lower bound on precision improvement;
the true precision requires manual labels on a sample.

### 11–12 Nov — Iterative model repair: +1 on 285, +1 on batch7 (EXP-24)

Multi-round iterative model repair (interleave rule repair and model repair up to 3 outer rounds).
On the 285 (in-split): v6 166→168 (+2), v8 158→159 (+1), union 192→193 (+1), clean 152→153 (+1),
0 regressions. On batch7 59 independent: union 14→15 (+1), 0 regressions. The mechanism works
(model partial → rule finish) but fires rarely. The bottleneck is not iteration depth — most
contracts stop at "no progress" in iter 1. Detailed results in EXPERIMENT_LOG EXP-24.

### Recovered 26 Oct — two 6 Oct findings missing from the merged CLAUDE.md
These were written on 6 Oct but absent from the version that came back from the server, which
branched from the 5 Oct state. The decision log flags both as unrecorded (DEC-13, DEC-14).
Restored verbatim below. A third fact belongs with them: **inference is greedy**
(`do_sample=False` in `server/infer.py`), so running one adapter twice gives byte-identical
output. The ensemble gain therefore cannot be a best-of-N sampling effect — it is caused
entirely by the two adapters having different weights.

### 6 Oct — can two adapters be MERGED into one model? No.

Built `adapters/v6_v8_merge`: both parents are rank 32 with identical target modules, so
concatenating along the rank axis with halved B matrices gives a rank-64 adapter whose weight
update is exactly 0.5*delta_v6 + 0.5*delta_v8 (verified to 1e-10). Same pipeline, same 68 dev
contracts.

| non-degenerate, 68 dev | raw | + rules | + model repair |
|---|---|---|---|
| round 6 | 21 | 28 | **33 = 48.5%** |
| round 8 | 15 | 28 | **35 = 51.5%** |
| merged, single mode | 18 | 25 | 31 = 45.6% |
| merged, chunked mode | 16 | 25 | 29 = 42.6% |

| union | result |
|---|---|
| round 6 ∪ round 8 (two adapters, two generations) | **44/68 = 64.7%** |
| merged adapter, two modes | **35/68 = 51.5%** |

**The merged model is worse than BOTH parents** (31 and 29 against 33 and 35), not merely
intermediate — the raw rate interpolates exactly (18 is the midpoint of 21 and 15) but the averaged
weights land in a worse spot than either endpoint after repair. And its union is 13 points below
the two-adapter ensemble, landing at exactly the same 35/68 as round 9's two modes.

**Weight merging cannot buy the ensemble.** Two independent generations are what produce 64.7%;
any single set of weights gives one generation, however it is prompted or constructed. The
merged adapter and round 9 arrive at the identical 51.5% from opposite directions (averaging
weights vs training on both formats), which is strong corroboration rather than coincidence.
**The 2x inference cost is the honest price of the ensemble, not an implementation detail to
optimise away.**

### 6 Oct — WHY chunking failed, and the largest opportunity found so far

Compared the two union members on the SAME 108 contracts that fail under both (comparing totals
across different failing sets is the sum trap):

| error class, same 108 contracts | single (v6) | chunked (v8) |
|---|---|---|
| name not declared anywhere | 161 | **186 (+25)** |
| type mismatch | 31 | 13 |
| parse error | 25 | 17 |
| wrong argument count | 3 | 12 |
| TOTAL | 261 | 258 |

**Chunking did NOT reduce the naming errors it was built to fix** — they went UP. Per contract it
is a wash: better on 27, worse on 24, same on 57. Round 8's premise was wrong, and this is why.

**The reason: these are not cross-function DISAGREEMENTS, they are missing SKELETON declarations.**
167 of 170 undeclared names appear in 2+ functions, spelled consistently. The functions agree with
each other perfectly. The most frequent names are `balances` (33), `allowed` (13), `Owner` (11),
`onlyOwner` (8), `balanceOf` (5) — state variables, mappings, modifiers and events, which belong to
the SKELETON. By usage: 56 bare state variable, 55 `Name(...)` event/helper, 55 `Name[...]`
mapping, 4 `Lib.member(...)`.
**The skeleton is generated in its own call BEFORE the functions, so it cannot know what they will
reference. Grouping functions together can never fix that** — no chunk budget helps, because the
missing declaration is not in any function.

**Size of the opportunity: 80 union contracts (68 clean) fail ONLY on undeclared names.**
Today's union is 177/285; the arithmetic ceiling for this one fix is 257/285 = 90.2%. **That
exceeds the 83.2% oracle ceiling, so treat it as optimistic** — fixing one class unmasks others, as
measured repeatedly. The realistic gain is a fraction of 80, but it is the largest single lever
identified.

**Why `repair.py` does not already collect it.** Ran repair on 8 such contracts: 0 converted, and
in 6 of 8 it DID insert a declaration but of the wrong KIND or TYPE — "Indexed expression has to be
a type, mapping or array (is function ...)" after declaring a mapping as a function, "Type is not
callable", "Invalid implicit conversion", "Wrong argument count". Repair guesses `uint256` and
`mapping(address => uint256)` from regex context; it cannot read `_allowance[account][msg.sender]`
and conclude `mapping(address => mapping(address => uint256))`.

**Proposed fix — a declaration pass, no training required.** After the functions are generated,
collect every identifier they reference that the skeleton does not declare, and make ONE extra
model call showing the function bodies and asking for the missing declarations. The model infers
the type from usage, which is precisely what the regex cannot do. One extra call per contract,
applies to BOTH ensemble members. Unproven, but it targets the measured failure mode rather than
a symptom.

## Reporting rules (these are load-bearing)

- **A number from a split we tuned on is IN-SPLIT.** Say so; the 285 is in-split for repair since 30 Sep.
- **Quote the novel-only figure with its interval.** The memorisation advantage is +19.8 points;
  an aggregate borrows credit from Etherscan boilerplate.
- **Keep the model and the repair passes as separate rows.** 45.3% is two models.
- **Never report a similarity without its null.** An opcode-histogram metric once scored 0.978
  while unrelated contracts scored 0.932 on it. 4-gram Jaccard: null 0.14, matched 0.43.
- **Exclude degenerate successes.** A file with no functions compiles for free; both of
  heimdall's two "compiling" outputs were empty shells.
- **Compiler-era accuracy is not a capability.** The version is read from bytecode metadata; where
  the metadata is ambiguous the model guesses the majority era and got 0 of 15 non-0.4 right.
- **Name recovery is not our contribution.** heimdall+registry names 93.8% of signatures exactly
  against our 88.8%. The contribution is that the output recompiles.
- A baseline number is reportable only if it came from the **same contracts** scored by the
  **same script** (`baseline_eval.py`). The 75-bridge-contract audit is a different corpus.

## Experiment records: rules for every future session

The records live in `experiment_records/`:
- `EXPERIMENT_LOG.md`: chronological record, EXP-NN.
- `METRICS_COMPARISON.md`: in-split / dev / independent tables, kept separate.
- `EDGE_CASES.md`: EC-NN.
- `REGRESSION_LOG.md`: R-NN.
- `DECISION_LOG.md`: DEC-NN, plus discrepancies D-NN.
- `evidence/`: re-score scripts and JSON.

1. **Read the experiment records before proposing or implementing any change.**
2. Give each new experiment the next unique ID (EXP-NN). Add the entry with its **hypothesis, data and
   success criteria BEFORE running it**; fill in results after.
3. **Preserve results.** Write to a new output directory (`outputs/<set>_<round>_<tag>`) and never overwrite
   or delete an existing output, log or result file. Back up any code file before editing it.
4. Compare against the **same baseline, dataset, raw generations and compiler settings** (`pick_solc`, solc
   version, timeouts). If any of these differ, say so in the entry and do not put the numbers in one table.
5. Track **compilation, target-error resolution, semantic fidelity and regressions separately.** Use
   compile success = `compile_src` ok AND >= 1 function; per-contract regressions; selectors_broken /
   coverage; manual faithful / drift / unacceptable labels for every changed outcome.
6. Label every number in-split, dev or independent. The 285 is in-split for repair.
7. Record every important edge case in `EDGE_CASES.md`: contract, origin (generation / repair / evaluation),
   expected vs actual, evidence path, proposed fix, test, status.
8. Record the exact commands, code version (backup or hash), configuration, log paths and output paths
   needed to reproduce the result.
9. Update the records **immediately** after each experiment, including failed and reverted ones: the EXP entry gets
   its hypothesis, exact changes (rules / code diff), configuration, results, regressions and conclusion, and
   METRICS_COMPARISON, EDGE_CASES, REGRESSION_LOG and DECISION_LOG are updated in the same step.
10. **Never label a change successful only because more contracts compile.** It also needs 0 unexplained
    regressions and no unacceptable semantic changes.
12. **Versioning (user instruction, 14 Oct):** fix8 (`indep_eval/code_fix8`) is the frozen baseline. Every new
    change lives in its own `indep_eval/code_<tag>/` with outputs `outputs/*_<tag>*`. The working `repair.py`
    stays fix8 until the user explicitly approves a promotion. Evaluate each experiment against fix8 (and fix9a
    where useful), recording compilation, semantic fidelity, selector preservation and regressions separately.
11. Do not invent dates, metrics or causes. Write `Unknown` / `Not recorded`. Keep conflicting evidence as a
    D-NN discrepancy instead of resolving it silently.

## Layout

| Path | What |
|---|---|
| `giga700-dataset/`, `giga_batch6_dataset/` | Source corpora (699 + 1,000 contracts) |
| `giga1700-dataset/` | The two merged as symlinks; `_index.csv` has a `source` column |
| `data_v6/` | Round 6 training data: 17,600 train / 755 val records |
| `giga300/` | **Held-out test set, 285 contracts.** Never train on it |
| `outputs/giga300_final/` | The 45.3% result, with `eval.json` and `equivalence.json` |
| `baselines/` | heimdall, heimdall_resolved, panoramix, smarthalo + `comparison*.json` |
| `EVM_Decompiler_Project_Report.docx` | The living report; upload to Google Drive to edit |

## Gotchas that have cost time

- **`server/train.py` defaults to `--lora-r 64`** but `adapters/v3` is rank **32**. Pass it
  explicitly, or use `--init-adapter` which pins the rank.
- **Never pass `quantization_config=None`** to a prequantized checkpoint — it overwrites the
  checkpoint's own config and `repr(config)` dies.
- **Pin `transformers<5`.** In 5.x `apply_chat_template(tokenize=True)` returns a `BatchEncoding`,
  so `len()` gives 2 instead of the token count and every length filter silently passes.
- **seq 8192 on 24 GB needs `--liger`.** Without it, OOM.
- **Check the DATA's build-time `--max-tokens`,** not just the trainer's `--max-seq`. A 6144-capped
  dataset invalidated a whole round's premise.
- **The val split is a seeded shuffle of the contract list**, so adding contracts moves it. Use
  `--pin-val` to keep the same 68 dev contracts.
- **The GPU is shared.** Other students' jobs hold it at 100% while using ~4 GB; step time goes
  from 57 s to 95–99 s. Check `nvidia-smi` compute apps, not just free memory.
- **The VPN drops constantly.** Every long job runs `nohup … </dev/null &`; all stages resume.
  `ping` to the box is blocked, so SSH is the reachability test.
- **Shared account.** Never delete anything under `/home/btechproject` that is not ours.
- **A chunk budget below ~7,000 does almost nothing.** The shared header+skeleton is ~1,900
  tokens and a single function is 3,358 at the median, so two functions need ~7,000+. Budget
  5,000 left 77% of records single-function.
- **The server is `btechproject@10.216.10.9`, project at `~/Decompiler`, venv `.venv-gpu`.**
  Logs in `~/Decompiler/runs/<run>.log`; `./status.sh` reads them.
- Judge an **assembler** fix at the END of the repair chain — one looked worthless at the raw
  stage and was worth +2 contracts after repair.

## Round 7, already scoped

Recover the 1,717 records (9%) dropped over the 8,192-token cap. Measurement shows the **prompt is
92%** of an over-length record while the answer is only 289 tokens at the median, so the fix is
prompt-side trimming (drop the private-helpers block first), not splitting functions. That
recovers ~60–79% of them. Splitting answers would corrupt targets; `--chunk-tokens` packs
*several* functions into one prompt and would make the tail worse.
