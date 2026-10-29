**LLM-Based EVM Decompiler**

Recovering recompilable Solidity from deployed Ethereum bytecode

Project report · 26 September 2026 · living document

# Executive summary

We fine-tuned a 7-billion-parameter code model to turn Gigahorse three-address code, lifted from deployed EVM bytecode, back into Solidity that the real compiler accepts. On 285 held-out contracts the system recompiles **129 of them (45.3%)**, and **41.3%** of the 172 contracts that have no near-match in the training data. Three production decompilers measured on the same 285 contracts, with the same scoring script, recompile **none of them**.

Of the 15.1 percentage points the system gains above raw model output, every one comes from post-generation repair rather than from additional training. Training saturated after the third of five rounds. The binding constraint is the size and diversity of the training corpus, not model capacity.

| Measure | Result | Note |
|---|---|---|
| Contracts recompiled | 129 / 285  (45.3%) | solc, at the version each contract’s own bytecode specifies |
| Novel contracts only | 41.3%  ±7.4 | The figure to quote; aggregate is inflated by near-duplicates |
| Per-function compile rate | 57.3% | Each function compiled inside its own contract shell |
| Correct public interface | 114 / 129  (88.4%) | Every function selector the bytecode dispatches on, recovered |
| Best decompiler baseline | 0 / 285  (0.0%) | Panoramix, heimdall, heimdall + signature registry |

# 1. Objective and approach

Deployed EVM bytecode carries no names, no types and no structure. Existing decompilers recover control flow and emit readable pseudocode, but nothing a compiler will accept. The question this project asks is whether a language model can close that final gap.

The input is not raw bytecode. The pipeline has eight stages:

- **1. Bytecode** — deployed hex. Its metadata tail also records the solc version.
- **2. Gigahorse** — a static analyser that lifts bytecode to three-address code, recovering function boundaries, storage layout and access guards.
- **3. Compress** — strip program counters and constant double-notation. Median 87 KB, which then fits a context window.
- **4. Skeleton call** — the model writes the pragma, contract headers, state variables and events.
- **5. Function calls** — one call per public function, carrying its TAC, its internal callees and the units it references.
- **6. Assemble** — hoist units, order by inheritance, deduplicate, drop implausible fragments.
- **7. Repair** — rule-based, then model-based. Each edit is kept only if recompiling improves.
- **8. Evaluate** — compile rate, signature coverage, semantic equivalence, novelty buckets.
A contract is decompiled in roughly **11 independent model calls**. That decomposition is what makes the problem fit on a single mid-range GPU, and it is also the source of the central difficulty: eleven separate generations have to agree with each other about names.

**Why success is measured by compilation.  **We feed the generated file to the real Solidity compiler at the version the bytecode’s metadata specifies. Similarity to the original source is reported too, but compilation is the one metric that cannot be gamed.

# 2. Data collection

699 contracts were collected with both verified Solidity source and deployed bytecode. 685 proved usable after filtering. Each contract directory holds three files: the Gigahorse TAC, the deployed bytecode hex, and the original source (used only for scoring and for building training targets).

## 2.1 Training pair construction

A training example pairs a prompt built from the TAC with a completion taken from the original source. The prompt header is enriched with the compiler version extracted from the bytecode metadata tail. Records that exceed the token cap are dropped, never truncated, because a clipped target teaches the model to stop early.

| Dataset | Token cap | Train | Val | Built for |
|---|---|---|---|---|
| data_fn | 8192 | 7,237 | 758 | v1 targets: one function each |
| data_fn_v2 | 6144 | 6,543 | 696 | v2 targets: + internal callees and referenced units |
| data_chunk | 6144 | 3,799 | 417 | Several functions per call (1.85 average) |
| data_fn_v3 | 8192 | 7,178 | 755 | v2 rebuilt without the Kaggle-era cap |
| giga300 | — | — | 285 | Held-out TEST set, generated after training closed |

All four training sets share the same 68 development contracts. The split is random.Random(42).shuffle() applied to the contract list before any token filtering, so rebuilding at a different cap cannot move it.

## 2.2 The held-out test set

giga300 arrived after training was closed: 297 contracts with TAC, minus 12 proxy stubs, leaving 285. Each was bucketed by 8-gram shingle Jaccard similarity against the training corpus, so that memorisation could be separated from genuine generalisation:

| Bucket | Count | Meaning |
|---|---|---|
| novel | 172 | No close match in training — the honest test |
| similar | 77 | Partial overlap |
| near-duplicate | 36 | Effectively seen before |

## 2.3 Compiler-era composition

This distribution turned out to matter, and is measured here because it explains a later limitation:

| Solidity era | Training corpus (699) | Test set (285) | Share of training |
|---|---|---|---|
| 0.4 | 571 | 245 | 81.7% |
| 0.5 | 105 | 29 | 15.0% |
| 0.6 | 5 | 2 | 0.7% |
| unknown | 18 | 9 | 2.6% |

**Consequence.  **Because 81.7% of training data is 0.4-era, the model never learned to distinguish compiler eras. See section 8.3 — it never once correctly identified a 0.5-era contract on its own.

# 3. The oracle test, and the redesign it forced

Because the pipeline reconstructs a contract from about eleven separate answers, the gluing can fail independently of answer quality. The oracle test separates the two: it replaces the model with a lookup of the real answer from the original source, and runs every other stage unchanged. Those runs score a similarity of 1.0 to ground truth by construction, confirming the substitution.

| Design | Oracle ceiling | Meaning |
|---|---|---|
| v1: one function per call | 17.6% | Even perfect answers mostly failed |
| v2: function + callees + referenced units | 76.5% | Headroom the model can actually reach |

This was the single most important measurement in the project. Under the v1 design no amount of training could ever have passed 17.6%, because an isolated function references helpers, interfaces and libraries that the assembled file never contained. Changing what each training example contained — the function plus its closure — moved the ceiling to 76.5%. That one change to the shape of the data was worth more than all five training rounds combined.

**Caveat on the ceiling.  **The 76.5% was measured on the 68-contract development set, so its 95% interval is roughly ±10 points, and it has never been re-measured on the 285-contract test set. Quote it as “roughly 75%”, not as a precise figure.

# 4. Model selection and fine-tuning setup

| Choice | Rationale |
|---|---|
| Qwen2.5-Coder-7B-Instruct | Code-specialised pretraining with meaningful Solidity exposure; 7B is the largest size that fits a 24 GB card under QLoRA; permissive licence |
| unsloth/…-bnb-4bit | Prequantized 4-bit checkpoint, 5.55 GB, avoids quantizing at load time |
| QLoRA, rank 32, alpha 64 | About 81M trainable parameters — already generous against 7,178 examples |
| Completion-only loss | Loss is computed on the Solidity answer, never on the TAC prompt |
| liger-kernel | Fused linear + cross-entropy. Qwen’s 152k vocabulary makes the fp32 logits tensor about 4.4 GB, which is what caused OOM at sequence length 8192 |
| Greedy decoding | Runs are reproducible; no sampling variance between evaluations |

# 5. Training rounds

## 5.1 Rounds 1–4 on Kaggle

The first four rounds ran on free Kaggle T4 GPUs. Every one of them was cut short by the platform’s 12-hour session limit, so none completed a planned schedule.

## 5.2 Round 5 on the university server

Training moved to a university RTX A5000 (24 GB, shared). Round 5 is the only complete run in the project: 898 steps, 14.23 hours, two full epochs, uninterrupted. It moved nothing. Round 3 remains the model of record.

| Round | Data | Progress | Eval loss | Compiles (dev) | Change |
|---|---|---|---|---|---|
| 1 | data_fn | 150/420 steps | 0.318 | 14.7% | at v1 ceiling |
| 2 | data_fn_v2 | 300/409 steps | 0.271 | 26.5% | +11.8 |
| 3 | v2, continued | ~1.34 epochs | 0.264 | 32.4% | +5.9 |
| 4 | data_chunk | 0.84 epoch | 0.236 | 32.4% | no change |
| 5 | data_fn_v3 | 2.0 epochs | 0.263 | 32.4% | no change |

**Methodological warning — validation loss did not predict quality, twice.  **Round 3’s loss was effectively flat against round 2 (0.271 → 0.264) while the compile rate rose 5.9 points. Round 4 reached the best loss in the project (0.236) and scored no better, then lost ground after repair. Compile rate is the stopping signal here; loss is not.

Round 5 also produced better Solidity without producing more compiling contracts: mean similarity rose from 0.665 to 0.731 while the compile count did not move. Its train loss (0.167) sat far below its eval loss (0.263). Rank 64 was considered and rejected — more capacity addresses a constraint the evidence says is not binding.

# 6. Migration from Kaggle to the university server

- **Hardware** — from Kaggle T4 (16 GB, 12-hour cap) to an RTX A5000 (24 GB, no time cap).
- **Shared account and shared card** — the box is used by other students. Disk reached 100% during setup and was recovered by clearing our own pip and torch caches only; no other user’s files were touched.
- **VPN resilience** — the connection drops without warning, so every long job runs detached under nohup … </dev/null &. All stages are resumable: contracts already written are skipped on a re-run.
- **Contention is the real limit** — on 25 September, thirteen other student processes held the GPU at 100% utilisation while using only about 4 GB. Memory was free; compute was not. This capped local LLM serving at roughly 4 replies per minute and directly determined the scope of the SmartHalo baseline.

# 7. Results

285 contracts the model has never seen, each scored by solc at the version its own bytecode metadata specifies. Intervals are 95%.

| Stage | Compiles | Overall | Novel (172) | Similar (77) | Near-dup (36) |
|---|---|---|---|---|---|
| Raw model output | 86/285 | 30.2% ±5.3 | 26.7% ±6.6 | 32.5% | 41.7% |
| + rule-based repair | 115/285 | 40.4% ±5.7 | 36.6% ±7.2 | 41.6% | 55.6% |
| + model-based repair | 129/285 | 45.3% ±5.8 | 41.3% ±7.4 | 46.8% | 61.1% |
| Oracle ceiling (n=68) | — | ~76.5% | ~78.3% | — | — |

## 7.1 Supporting measures

| Measure | Value | Note |
|---|---|---|
| Per-function compile rate | 57.3% | Function placed alone in its own shell |
| Signature coverage when a file compiles | 97.0% | Public API against what the bytecode really has |
| Mean similarity to original source | 0.731 | Token-level, function against function |
| Compiler-era prediction | 94.4% | See 8.3 — this figure is not a capability |

## 7.2 Where the gains came from

Rule-based repair is worth +10.2 points on the test set and +9.9 on novel contracts — more than double what it achieved on 68 contracts. Its five mechanical syntax rules gained zero contracts on the small development set; they were not wrong, they were starved of instances. Model-based repair adds a further +4.9. Against that, five training rounds moved the development figure by 17.7 points in total and nothing at all after round 3.

## 7.3 There is a memorisation advantage, and it is significant

Earlier rounds, measured on 68 development contracts with only ten near-duplicates, reported no memorisation advantage. That conclusion was badly underpowered and has been reversed. With 36 near-duplicates the gradient holds at every stage of the pipeline: the final gap is +19.8 points between near-duplicates and novel contracts, with a 95% interval of ±17.6 — significant, though only just. Ethereum is full of copy-pasted token contracts. Any aggregate figure for this system borrows credit from that boilerplate, which is why the novel-only row is the one to quote.

# 8. Does the output mean the same thing?

Compiling is not behaving. These checks are made against the deployed bytecode, never against the original source, so none of them can be satisfied by copying the answer.

| Check | Compiling (129) | Novel (71) | Near-dup (22) |
|---|---|---|---|
| Selector recall — entry points recovered | 0.970 | 0.949 | 1.000 |
| Selector precision — of ours, how much is real | 0.969 | — | — |
| Perfect selector recall (every entry point) | 114 / 129 | — | — |
| State variables recovered | 0.761 | 0.670 | 0.902 |
| Bytecode similarity (opcode 4-gram Jaccard) | 0.430 | 0.385 | 0.634 |
| …the same metric on UNRELATED pairs (null) | 0.140 | — | — |

Read the last two rows together. 0.43 against a null of 0.14 is a separation of +0.29: the recompiled program resembles its original far more than two arbitrary contracts resemble each other, but it is nowhere near the 1.0 that equivalence would require. The strongest claim this evidence supports is that **88.4% of compiling outputs expose exactly the right public interface**. Behavioural equivalence is neither claimed nor tested.

## 8.1 A metric that had to be discarded

Bytecode similarity was first measured as cosine over opcode histograms and scored 0.978, which looked like near-equivalence. Unrelated contract pairs score 0.932 on that same metric, and 41% of them exceed 0.95 — it could not tell two programs apart, so the 0.978 meant nothing. Four-grams of the opcode sequence separate properly (null 0.14, matched 0.43), so that is what is reported. Every run now computes its own null from mismatched pairs and prints it beside the result.

## 8.2 Degenerate successes are excluded

A file with no functions compiles for free. Both of heimdall’s two "compiling" outputs were empty shells with zero functions, so its true rate is 0/285 rather than 0.7%. The same check was applied to our own system: all 129 of its compiling outputs contain real functions. Every rate in this report excludes degenerate outputs.

## 8.3 Compiler version is recovered, not predicted

The 94.4% compiler-era figure is not a model capability, and should not be presented as one. The version is extracted from the bytecode metadata and placed in the prompt. For 94% of the test set that metadata is ambiguous — it reports only "solc 0.4.7–0.5.8", a range spanning exactly the decision to be made.

| What the metadata said | Count | Era correct | Of those NOT 0.4 |
|---|---|---|---|
| Exact version | 17 | 94.1% | 16 of 16 |
| Ambiguous range | 268 | 94.4% | 0 of 15 |

When told the exact version the model reproduces it perfectly. When not told, it answered "0.4" for all 268 contracts and was right 253 times purely because the corpus is dominated by 0.4-era code. 253/268 is exactly the "always guess the majority" baseline. The model never once correctly identified a 0.5-era contract unaided. This is a direct consequence of the corpus composition in section 2.3.

# 9. Repairs and bug fixes

## 9.1 Pipeline and repair improvements

- **Assembler inheritance ordering** — the main contract was emitted before the units inheriting from it, so solc rejected the file with "definition of base has to precede definition of derived contract". Dependants are now emitted after the main contract. Worth +2 contracts, but only at the end of the repair chain: it changed nothing in the raw or rule-repaired counts and looked worthless in isolation. An assembler fix must be judged after repair, not before it.
- **solc ≥0.6 error parsing** — the newer compilers report diagnostics in a different format, so the repair pass silently saw no errors to fix on those contracts.
- **Five mechanical syntax rules** — an event declared as a function, indexed on a function parameter, C-style (void)x;, calldata and address payable under a 0.4 pragma, and Gwei as a unit.
- **Inverted guard for parse fixes** — the hill-climb kept an edit only if the error count fell. That is backwards for a syntax fix, which unmasks errors that were hidden behind the parse failure. Syntax fixes are now exempt from the count test.
- **Model-based repair (new)** — a second pass for the residue rules cannot reach: missing members, wrong argument counts, invalid implicit conversions. It uses the un-adapted base code model, which follows "fix this compiler error" better than an adapter specialised to emit Solidity from TAC. Each edit is kept only if recompiling improves. Worth +4.9 points, and reported as a separate system row because it is a second model.

## 9.2 Infrastructure and correctness bugs

- **transformers 5.x silently corrupted length filtering** — apply_chat_template(tokenize=True) began returning a BatchEncoding, so len() returned 2 instead of the token count. Every record therefore "fitted" and was truncated. Fixed with a version-proof token count and by pinning transformers<5.
- **Prequantized checkpoints crashed on load** — passing quantization_config=None overwrites the checkpoint’s own configuration and breaks repr(config). The argument must be omitted entirely.
- **A data cap invalidated a whole round** — data_fn_v2 had been built with a 6144-token cap, so round 5’s premise that sequence length 8192 would recover long samples was void. Rebuilt as data_fn_v3. The lesson: check the data’s build-time cap, not just the trainer’s.
- **OOM at sequence length 8192** — expandable segments narrowed the shortfall but did not close it; liger-kernel did, taking memory from 0.4 GB short to 8 GB spare.
- **Adapter tokenizer mismatch** — an adapter saved by an older stack filed 13 special tokens under extra_special_tokens as a list, which current transformers rejects. The correct fix was moving them to additional_special_tokens, preserving their special status.
- **A retracted claim** — an early reading suggested 78% of failures sat one or two errors from compiling. solc stops at the first syntax error, so that count is meaningless when one is present: fixing a single parse error in one contract revealed 88 further errors. Counting only contracts whose errors are purely semantic, the honest figure is 65%.

# 10. Baseline comparison

Every row below is the same 285 contracts scored by the same script, with each system’s output compiled inside its own furniture rather than another’s. Gigahorse is deliberately absent: it is this project’s input, not a competitor, and its only public printer emits three-address code. Listing it would be comparing the system against its own front end.

| Metric | Panoramix | heimdall | heimdall + registry | Ours |
|---|---|---|---|---|
| Whole contract compiles | 0.0% | 0.0% | 0.0% | 45.3% |
| Functions that compile | n/a | 3.0% | 3.3% | 57.3% |
| Selectors discovered | 93.2% | 57.0% | 97.4% | 93.3% |
| Signatures named exactly | 93.2% | 0.0% | 93.8% | 88.8% |
| ABI-compatible selectors | 0.0% | 0.0% | 0.7% | 43.9% |
| State variables recovered | 53.4% | 0.0% | 46.6% | 67.6% |
| Novel contracts only | 0.0% | 0.0% | 0.0% | 41.3% |

## 10.1 What the baselines show

- **Panoramix** is the decompiler behind Etherscan’s "Decompile Bytecode" button. Its output is Python-shaped pseudocode, not Solidity — all 284 failures are the same error, "Expected pragma, import directive or contract/interface/library definition". It is not attempting compilable source. Its per-function column is marked n/a rather than 0 because it declares no Solidity functions to extract; reporting 0 would imply it tried.
- **heimdall-rs 0.9.2** was run twice, with and without signature resolution. Without it, names carry no information. With it, an online registry supplies real names. Both configurations compile 0 of 285, and the dominant failure on 117 contracts is "Expected identifier but got ‘{’" — the output is not syntactically valid Solidity at all.
**Stated against our own interest.  **Two baselines name functions better than we do — 93.2% and 93.8% against our 88.8% — because they query a signature registry. Name recovery is therefore not this project’s contribution; it is a solved lookup problem, and the report should say so. Our 88.8% is reached with no registry and no network, from learned priors alone. The contribution is that the output recompiles, which no baseline achieves at all. Had only the offline heimdall run been reported, that row would have read 0.0% against 88.8% and quietly overclaimed.

## 10.2 SmartHalo, the closest prior work

SmartHalo applies an LLM to decompiler output to restore names and meaning — the same problem, the same approach, a published artifact. It does not accept bytecode, so it is fed our heimdall run. It was evaluated on a stratified random sample of the same 285 contracts, seeded and matched to the full set’s novelty mix, because GPU contention made the whole corpus a roughly 32-hour job.

The denominator is 73 contracts: the 49 where every function received a reply, plus the 24 where SmartHalo’s first stage produced no compilable function at all, which is its own failure and is counted as such. Seven contracts disrupted by our serving token limit are excluded rather than counted against it.

Every system below is scored on the SAME 73 contracts by the SAME script. Our own figure is lower here than the 45.3% in section 7 because this sample is harder — which is precisely why the comparison must be made within one slice rather than across two.

| Metric (same 73 contracts) | Panoramix | heimdall + registry | SmartHalo | Ours |
|---|---|---|---|---|
| Whole contract compiles | 0.0% | 0.0% | 17.8% | 37.0% |
| Functions that compile | n/a | 2.7% | 46.0% | 50.7% |
| Signatures named exactly | 92.6% | 93.9% | 5.9% | 89.1% |
| ABI-compatible selectors | 0.0% | 1.4% | 1.4% | 35.3% |
| State variables recovered | 45.4% | 43.5% | 10.6% | 62.9% |
| Novel contracts only (n=44) | 0.0% | 0.0% | 20.5% | 31.8% |
| Compiling contracts | 0/73 | 0/73 | 13/73 ±8.8 | 27/73 ±11.1 |

**The finding that matters most.  **SmartHalo is the only baseline that compiles anything, and 17.8% is a real result — it lands close to the 16.8% an earlier independent audit measured on a different corpus with gpt-4o-mini, which is good evidence both measurements are sound. But its naming **destroys ABI compatibility**: 5.9% of signatures match what the bytecode dispatches on, against our 89.1%. Renaming Unresolved_095ea7b3 into something meaningful is the entire purpose of the tool, and it makes the contract readable and uncallable at the same time. Recovering the real name is what keeps our output callable, and that tension is the clearest separation between the two approaches.

Three allowances were made in SmartHalo’s favour before measuring it. Its artifact ships no pass to reconcile names across functions — it optimises one function per call and never emits a contract — so we implemented that reconciliation for it, taking the union of every declaration its replies produced. We fixed a defect in its own code: it issues a follow-up call carrying chain-of-thought notes and saves that reply, so a function with no type dependencies (routine for a simple getter) received a bare "Note:" and the model answered by asking what the notes were, overwriting the good answer from the first call. And replies truncated by our serving limit were discarded rather than scored. 17.8% is its result under favourable assembly.

The model was held constant: SmartHalo was prompted against the same Qwen2.5-Coder-7B our system fine-tunes, so the comparison isolates the pipeline rather than the language model. Its method is explicitly to prompt an off-the-shelf model, so using the base checkpoint is faithful to it.

For context only, and not comparable: the earlier audit on 75 bridge contracts using gpt-4o-mini measured heimdall at 9.0% and SmartHalo at 16.8% per-function compilability. Different corpus, different protocol; those figures must not be placed in the tables above.

# 11. Limitations

- **Compilation is not equivalence.** 88.4% of compiling outputs expose the right public interface, but opcode similarity is 0.43 against a null of 0.14 — far above chance, far below identity. No output has been shown to behave like its original. Differential execution against the deployed contract is the test that would settle it, and it has not been run.
- **Name recovery is not our contribution.** Two baselines do it better using a signature registry.
- **The SmartHalo comparison rests on 73 contracts, not 285.** GPU contention made the full corpus impractical. The sample is stratified and seeded, but its interval is ±8.8 points and it must be quoted with that.
- **The ceiling is the pipeline, not the model.** Ground truth through this design reaches only about 75%. Closing the gap from 41.3% means better assembly and repair, not a better generator.
- **The corpus was small until round 6.** Five rounds exhausted 685 contracts and the last three moved nothing. Round 6 is the first to add substantial new data (1,474 contracts, 17,600 records); whether that lifts the result is the open question this report does not yet answer.
- **Compiler-era coverage is very uneven.** 81.7% of training data is 0.4-era, and behaviour on 0.8-era contracts is essentially unevidenced.
- **The oracle ceiling has only been measured on 68 contracts** (±~10 points), so the "gap to ceiling" framing mixes two different sets.

# 12. Current status and next steps

| Item | Status |
|---|---|
| Training (5 rounds) | Closed. Round 3 is the model of record |
| 285-contract held-out evaluation | Complete — 45.3% overall, 41.3% novel |
| Semantic equivalence against bytecode | Complete |
| Panoramix and heimdall baselines | Complete — 0/285 each |
| SmartHalo baseline | Complete — 17.8% on 73 contracts |
| New 1,000-contract corpus | Audited and merged — 912 usable |
| Round 6 training | Running — 1 epoch on 17,600 records |

## 12.1 Round 6: the first real data increase since round 2

A second corpus of 1,000 contracts was received and audited. 912 are usable: 21 failed Gigahorse, 67 are proxies, and none has a truncated TAC. A further 42 were excluded from training — 9 that duplicate the existing corpus outright, and 35 that resemble a development contract closely enough to contaminate the mid-training signal.

| Corpus | Training records | Share |
|---|---|---|
| giga_batch6 (new) | 10,422 | 59% |
| giga700 (existing) | 7,178 | 41% |
| Total | 17,600 | from 1,474 contracts |

That is a 145% increase on the 7,178 records of round 5, and the new data forms the majority of every batch. 1,717 function records were dropped for exceeding the 8,192-token cap — about 9%, and systematically the largest functions. Those records are deferred rather than abandoned: measurement shows the prompt is 92% of an over-length record while the answer is only 289 tokens at the median, so trimming supplementary context recovers roughly 60–79% of them. That is round 7, kept separate so this round isolates the effect of more data.

The configuration is deliberately unchanged from the best previous run, so the result is attributable: continuing adapters/v3, rank 32, alpha 64, learning rate 1e-4 on a cosine schedule, sequence length 8,192. The development split is pinned to the same 68 contracts every earlier round used — that split is a seeded shuffle of the contract list, so adding 900 contracts would otherwise have silently produced a different dev set and broken comparability with all five previous rounds.

One epoch, not two. Round 5 ran two full epochs and moved nothing, and round 3, still the model of record, was about 1.34 epochs; the gain here is data volume rather than more passes. The schedule was restarted at one epoch rather than stopped halfway through a two-epoch run, so the cosine learning rate anneals to zero at the true final step instead of leaving the checkpoint at half of peak. On the shared GPU this takes roughly 30 hours at 95–99 seconds per step, against 57 seconds when the card is quiet.

**The risk being watched.  **Continuing from adapters/v3 means the older contracts reach about 2.3 epochs of cumulative exposure against 1 for the new ones. If that skew causes overfitting it will show directly as a **widening** of the +19.8-point memorisation gap, with the novel-only compile rate stalling while the near-duplicate rate climbs. That is a quantitative readout rather than a judgement call, and if it widens then round 7 starts fresh from the base model.

## 12.2 Planned work

- Audit the new 1,000-contract corpus: confirm TAC is not truncated, drop proxies, and measure its compiler-era distribution before any training. If it skews to 0.4 again it will lift the compile rate without fixing the era-inference failure in section 8.3.
- Check novelty overlap between the new corpus and the existing 285-contract test set, so the held-out set stays genuinely held out.
- Retrain on the combined corpus. This is the first round since round 2 with a real prospect of moving the number, because it is the first to add substantial new data rather than more epochs.
- Complete the SmartHalo row and, if a paid API key becomes available, repeat it with gpt-4o-mini to match the earlier audit configuration.
- Re-measure the oracle ceiling on the 285-contract test set so the headroom claim rests on one corpus.

# 13. Reporting rules for this project

- **Quote the novel-only figure with its interval.** The memorisation advantage is +19.8 points; an aggregate figure borrows credit from Etherscan boilerplate.
- **Keep the fine-tuned model and the repair passes as separate rows.** The 45.3% system is two models — one generating, one repairing.
- **Never report a similarity without its null.** A score with no null is not a measurement.
- **Exclude degenerate successes.** A metric that can be satisfied trivially will be.
- **Do not present compiler-era accuracy as a capability.** It is metadata extraction plus a majority guess.

# 14. What happened after this report was first written

Everything above describes the project as it stood on 26 September: 45.3% overall, 41.6% on the uncontaminated subset. The days that followed changed both the result and the explanation for it. This section records that sequence as it actually went, including what failed and the mistakes that had to be undone, because the wrong turns carry most of the lesson.

## 14.1 The result now

| System | All 285 | Uncontaminated 233 |
|---|---|---|
| Round 3 + original rules + model repair | 45.3% | 41.6% |
| Round 3 + improved rules + model repair | 48.1% | 45.1% |
| Round 6 + improved rules + model repair | 50.9% | 48.9% ±6.4 |

A gain of 7.3 points on the uncontaminated subset, and the first time the system has passed 50% overall. The three decompiler baselines on the same contracts still compile none of them.

## 14.2 Round 6: more data, and a result that first looked like failure

A second corpus of 1,000 contracts arrived; 912 were usable. Merged with the original 699 it produced 17,600 training records against 7,178 — an increase of 145%. Training continued from the round 3 adapter for one epoch, at a cost of 29.2 GPU-hours.

It reached the best validation loss of the project, 0.207 against 0.264, and then scored worse than round 3 on held-out contracts: 27.0% against 27.5% on the uncontaminated subset. That was the third time validation loss failed to predict end-to-end quality, and the clearest instance — the largest loss improvement produced the plainest non-result.

**The contamination split earned its keep here.  **Round 6 looked slightly better across all 285 contracts, 31.2% against 30.2%. Split by contamination, **every point of that gain came from the 52 contracts resembling the new training data** — 42.3% to 50.0% there, while the clean 233 went nowhere. Reported as one number it would have read as a modest win from more data. It was leakage.

## 14.3 Round 7: a negative result worth keeping

Nine percent of training records were being discarded for exceeding the 8,192-token cap, systematically the largest functions. Measurement showed why: in an over-length record the prompt is 92% of the length while the answer is only 289 tokens at the median. The answers already fitted; the input overflowed. Round 7 therefore trimmed the prompt instead of dropping the record, cutting the private-helpers block and then the tail of the TAC. Recovery was 98% — records dropped fell from 1,717 to 31.

The result was 20.6% on the development set against round 3’s 32.4%: twelve points worse, and worse on every secondary measure too. Per-function compilation fell from 0.659 to 0.536 and signature coverage from 1.00 to 0.93. That was 25.4 GPU-hours for a clear regression.

**Why it failed, and the principle behind it.  **A trimmed record asks the model to write a complete function from an input that no longer contains enough to write it. It cannot do that honestly, so it learns to **invent what it cannot see**, and that habit does not stay confined to those examples. The project already refused to truncate TARGETS, because a clipped answer teaches a model to stop early. Round 7 established that the same principle governs INPUTS: data that cannot be represented honestly is better dropped than kept in a corrupted form.

## 14.4 Where the gains actually came from

With three training rounds exhausted, attention moved to the repair passes, which cost no GPU at all. Of the 332 undeclared-identifier errors surviving the full pipeline, 69% of all remaining failures proved to be name-agreement errors: a function referencing something no other call had declared. Four categories had no rule at all.

| Gap found | Fix |
|---|---|
| Events emitted without the emit keyword | Pre-0.5 Solidity omits it and 86% of the corpus is 0.4-era, so the existing event rule had been missing most of the events it was written for |
| Modifiers never declared | Synthesize modifier X() { _; } — a bare placeholder keeps the body running without inventing an access rule the bytecode may not have |
| Libraries never declared | SafeMath.sub(a, b) gets a library containing exactly that member |
| A modifier body ending in a bare underscore | The placeholder statement needs a semicolon: the commonest single parse error in the corpus, and a one-character fix |
| Partial repairs discarded | repair.py wrote its output only when a contract compiled in full, so a contract needing one more fix than the rules could find was saved back entirely unrepaired — and that discarded state was what the model-repair stage then started from |

Rule repair alone moved round 6 from 111 to 126 of 285. The last item deserves a caveat: it removed 153 errors before the model-repair stage but did not change the final count, because model repair was already handling those cases. It is kept because it makes the intermediate state honest, not because it delivered a measurable gain.

## 14.5 Two bugs introduced while fixing bugs

Broadening the event rule to catch a misdeclared event also made it match every valid emit statement, rewriting working emissions into malformed declarations. It cost 10 contracts against the 5 that the sound rules gained, and was found by diffing two repaired outputs rather than by re-reading the pattern. Separately, the function-to-event conversion left visibility keywords in place, producing an event declaration carrying "external" — still invalid, and it would have looked as though the rule simply never applied.

Neither was visible except end to end. A syntax fix deliberately bypasses the hill-climb guard, because fixing a parse error unmasks the errors hidden behind it and so raises the error count even when the fix is correct. That exemption is right, and it means an over-eager syntax rule is accepted unconditionally and can only be caught by re-running the whole corpus.

## 14.6 The conclusion this changes

Round 6 was written off as a failure on 29 September. Once the repair rules were corrected it overtook round 3 by 3.8 points. Those 29 GPU-hours were not wasted: they produced a better generator whose improvement was invisible until repair was good enough to expose it.

**The accurate statement, narrower than it first appeared.  **It is not that training buys nothing. It is that **training gains do not reach the compile rate until the repair stage can convert them**. Round 6 wrote better Solidity than round 3 throughout — higher similarity, 0.716 against 0.700, and better signature coverage, 0.998 against 0.986 — while producing more structural errors, which repair then cleared. Any evaluation of the generator here is in truth an evaluation of the generator and the repair chain together.

## 14.7 GPU and memory cost

| Work | GPU hours | Gain on the clean 233 |
|---|---|---|
| Round 6 training | 29.2 | −0.4 raw, +3.8 after repair |
| Round 7 training | 25.4 | −12 on dev; abandoned |
| Inference, all runs | 13.3 | — |
| Model repair, four runs | 7.2 | +4.3 |
| Improved repair rules | 0 | +4.8 |
| Total on the shared A5000 | ~89 | — |

Rounds 1 to 4 ran earlier on free Kaggle T4s, each session cut off by a 12-hour cap, so 48 hours is an upper bound on different and slower hardware and should not be added to the figure above.

| Job | Peak VRAM | Share of the 24 GB card |
|---|---|---|
| Training, sequence length 8192 | 14.5 GB | 59% |
| Inference over 285 contracts | 5.9 GB | 24% |
| Model repair | ~6 GB | 24% |
| Local model server (SmartHalo baseline) | 8.4 GB | 34% |

The whole project fits a single 24 GB card. Training at sequence length 8192 does not fit without liger-kernel: Qwen2.5’s 152k vocabulary makes the fp32 logits tensor about 4.4 GB, which left the run roughly 0.4 GB short until the fused linear and cross-entropy kernel was installed. Only 4-bit weights are loaded, with a rank-32 adapter of some 81M trainable parameters on top. The card is shared, and that dominates wall-clock: round 6 ran at 96 seconds per step while round 7 ran the same configuration at 77, purely from other users’ load.

## 14.8 What is still open

The oracle ceiling of roughly 76% was measured on 68 contracts with an interval near ±10 points and has never been re-measured on the 285. With repair this much stronger it may be understating the headroom that remains.

Ninety-four of the 136 remaining failures are name-agreement errors, where a function references a name no other call declared. This is the constraint the swap-in diagnostic identified at the very start of the project, and it is still unaddressed.

No further training round is planned. The next experiment capable of moving the number is architectural rather than statistical: fewer and larger model calls, so that functions written together cannot contradict one another. The driver already accepts a chunk budget, so this can be tested without retraining.

# 15. Rounds 7 and 8 quantified, and the ensemble result

This section was added on 2 October 2026. It closes out round 7 with the measurements it was abandoned without, reports round 8 on the held-out test set, and records the result that came out of round 8 failing: an ensemble of two adapters that is the best the project has produced.

## 15.1 Round 7, now measured rather than described

Section 14.3 recorded round 7 as a negative result but gave only its compile rate. Round 7 was abandoned at the development stage and never run on the 285-contract test set, so these figures are on the 68 pinned development contracts at the raw generation stage, against round 6 measured the same way.

| Metric (68 dev contracts, raw) | Round 6 | Round 7 | Reading |
|---|---|---|---|
| Compile rate | 30.9% | 20.6% | 10.3 points worse |
| Per-function compile rate | 65.9% | 53.6% | 12.3 points worse |
| Signature coverage | 100% | 92.9% | Functions going missing |
| Compiler-era match | 95.6% | 95.6% | Unchanged, as expected |
| Similarity to original source | 0.718 | 0.719 | Identical |

The two numbers that explain the failure are the last two. **Similarity held constant while signature coverage fell from 100% to 92.9%.** That is the signature of a model inventing what it cannot see: the output still reads like the original contract, in the same style and idiom, but it has begun leaving functions out. Round 7 shortened the prompts of over-length training records so they would fit the 8,192-token cap, while still asking for the complete function as the answer. The model was therefore trained on examples whose answers contain information their questions do not, and it learned to close that gap by guessing. A plausible guess is still wrong code.

This is also the clearest case in the project for why similarity must never be reported alone. A model can hold similarity flat while becoming materially worse.

## 15.2 Round 8: chunked training

Round 8 addressed the error class that section 14.8 identified as dominant. Because a contract is decompiled in roughly eleven independent model calls, no call knows what the others named things, so the same storage slot acquires two different names and the file does not compile. Chunking packs several functions into one generation, where they cannot contradict each other.

**Choosing the chunk budget was the substance of the work.** A first build at a 5,000-token budget barely chunked at all: 10,114 of 13,552 records still held a single function, because the median single-function record is already 3,358 tokens and the shared header and skeleton cost about 1,900 more, so a second function rarely fit. Training on it would have been close to a no-op. Rebuilding at 7,600 tokens, just under the cap, moved functions-alone-in-a-record from 55% to 27% and produced 9,175 training and 380 validation records at 49.6M tokens, against round 6’s 63.1M. Total tokens fall 21% because the header and skeleton are written once per chunk instead of once per function.

The round cost 17.36 GPU-hours over 574 steps, the cheapest full round in the project, against round 6’s 29.2 and round 7’s 25.4. Peak VRAM was 15.5 GB of the 24 GB card. Validation loss fell monotonically from 0.2562 to 0.2384 with no overfitting turn. That loss is not comparable to earlier rounds, because the validation records are chunked too and therefore measure something different.

Chunking worked as a mechanism. Generations per contract fell from about twelve to 5.4, and the reduction landed where it should: on the function-rich contracts, where calls dropped from 32 to 7, 36 to 12 and 41 to 22. Contracts whose individual functions each exceed half the budget did not shrink, as expected.

## 15.3 Round 8 on the held-out 285: a regression

| Stage | Round 6 | Round 8 |
|---|---|---|
| Raw generation | 89 / 285, clean 27.0% | 89 / 285, clean 25.8% |
| After rule repair | 135 / 285 | 125 / 285, clean 39.5% |
| After model repair | 153 / 285 = 53.7%, clean 51.9% | 142 / 285 = 49.8%, clean 45.9% |

**Round 8 lost by eleven contracts overall and fourteen on the uncontaminated subset.** A paired McNemar test on the clean 233 gives 89 contracts compiling under both models, 32 under round 6 only and 18 under round 8 only, for a corrected chi-square of 3.38 and p of roughly 0.07: a real regression, short of significance at the 5% level.

**The gap opened at the rule-repair stage, not the model stage.** Rules gained round 6 forty-six contracts and round 8 only thirty-six, while model repair then contributed eighteen and seventeen respectively. The repair rules were developed against round 6’s single-function output, and chunked output presents error shapes they reach less well. This is a hypothesis consistent with the numbers rather than a verified cause.

**The development set misled the project for the fourth time.** Dev reported round 8 ahead by two contracts, 51.5% against 48.5%. The held-out set reported it fourteen behind on the clean subset. At 68 contracts the interval is ±11.9 points, which cannot resolve a difference of a few points. Dev is a go/no-go gate and never the result.

## 15.4 The quality metrics show round 8 is genuinely weaker

Round 6’s history gave reason to suspect a repair-stage artifact: it too looked worse than its predecessor on the raw compile rate, while its similarity and signature coverage were higher, and fixing the repair rules duly rescued it. Round 8 shows no such hidden quality.

| Metric (285 contracts) | Round 6 | Round 8 | Reading |
|---|---|---|---|
| Compile rate | 0.537 | 0.498 | Worse |
| Per-function compile rate | 0.586 | 0.455 | Much worse |
| Signature coverage when compiling | 0.979 | 0.978 | Level |
| Compiler-era match | 0.951 | 0.951 | Level |
| Similarity to original source | 0.752 | 0.711 | Worse |

Round 8 is worse on compile rate, worse per function, worse on similarity and level on coverage. It is not a stronger generator held back by a weak repair chain; it is a weaker generator. Its value lies entirely in being wrong about different contracts.

One caveat on the sharpest figure. The per-function test compiles each function inside its own contract shell, which may penalise chunk-trained output that leans on sibling functions declared in the same generation. The 0.586 to 0.455 drop should be verified before it is quoted on its own; the other four metrics do not have this exposure.

## 15.5 The ensemble is the best result the project has produced

Eighteen clean contracts compile under round 8 that do not compile under round 6, none of them empty shells, with function counts from one to twenty-eight. The two models fail on different contracts. Because compilation is checkable without ground truth, running both and keeping whichever output the compiler accepts is a legitimate decompiler rather than an oracle measurement: the selection uses only the objective the system is already optimising.

| System (empty shells excluded) | All 285 | Uncontaminated 233 |
|---|---|---|
| Round 6 alone | 148 = 51.9% | 116 = 49.8% ±6.4 |
| Round 8 alone | 136 = 47.7% | 101 = 43.3% ±6.4 |
| Either output compiles | 172 = 60.4% | 134 = 57.5% ±6.3 |
| Oracle ceiling (ground truth through the pipeline) | 83.2% | 82.4% |

**This is 7.7 points on the uncontaminated subset above the best single model,** for twice the inference cost, and it closes roughly a quarter of the headroom remaining to the oracle ceiling. A round that failed on its own terms produced the largest single gain since the repair work of 30 September. The round 8 adapter must be retained.

The finding also redirects the next experiment. Diversity between models converted into compiling contracts where a single better model did not, which argues for deliberately training a complementary adapter rather than continuing to scale one.

## 15.6 Two corrections to figures reported earlier

**Degenerate successes had never been excluded from our own compile rates.** Section 8.2 states the rule, and section 10 applied it to the baselines, where both of heimdall’s compiling outputs proved to be empty shells. It was never applied to our own numbers. Round 6’s 153 of 285 contains five files that compile with zero functions, and round 8’s 142 contains six. The honest figures are 148 of 285 and 116 of 233, or 49.8%, which is about two points below what was previously reported. Every compile rate quoted before 2 October carries these free passes.

**A stale evaluation file nearly produced an eighteen-point error.** Copying a run directory to apply repair to it also copies its eval.json, which then describes the pre-repair state. One such file reported 30.9% for a directory that scores 48.5% after repair. Scores must be recomputed after every repair stage, never read from a file that travelled with the copy.

## 15.7 Updated compute and memory cost

| Round | GPU-hours | Peak VRAM | Outcome |
|---|---|---|---|
| Round 6 (more data) | 29.2 | 14.5 GB | Best single model |
| Round 7 (prompt trimming) | 25.4 | 14.5 GB | Abandoned, 10 points worse |
| Round 8 (chunked training) | 17.36 | 15.5 GB | Regression, but ensembles well |
| Cumulative on the shared A5000 | ~106 | — | — |

Round 8 is the cheapest full round despite the longest sequences, because packing the shared header and skeleton once per chunk removes 21% of the training tokens. Inference over the 285 contracts took 253 minutes at 5.9 GB. The ensemble doubles inference, not training. The whole project continues to fit a single 24 GB card, and the card was shared with other jobs throughout, so wall-clock figures are upper bounds.

## 15.8 What is still open

The oracle ceiling is now measured on all 285 contracts at 83.2%, and 82.4% on the uncontaminated subset, replacing the 76% figure from 68 contracts that section 14.8 flagged as unreliable. Against the ensemble’s 57.5% that leaves roughly 25 points of headroom.

Rule repair appears to have reached its limit. Three consecutive repair fixes have cleared compiler errors without converting any additional contract, including the scope-aware declaration insertion of 1 October, which cleared 172 errors across 39 contracts with zero regressions and moved the headline not at all.

The next experiments follow from section 15.5 rather than from more data: train a second adapter chosen to be complementary rather than uniformly better, and measure whether the ensemble margin grows. Chunking itself should not be retried without first retuning the repair rules against chunked output, since that is where round 8 lost its advantage.

# 16. Round 9: training on both data formats at once

Added 2 October 2026, while the round is running. Round 9 tests whether the two formats that produced rounds 6 and 8 work better combined into a single model than as two separate ones.

## 16.1 Why combine the two formats

Section 15 left the project with two adapters that fail on different contracts, and an ensemble that reaches 57.5% by running both. It also showed exactly what each format is good at. Round 6 was trained on single-function records and writes individual functions well, scoring 0.586 on per-function compilation. Round 8 was trained on chunked records, which generate several functions together so they cannot give the same storage slot two different names, and it cut generations per contract from twelve to 5.4. But round 8’s per-function quality fell to 0.455.

That trade has a plausible cause. Chunked training has 9,175 records against 17,600, and each record’s loss is spread across several functions, so any individual function contributes less training signal. Round 9 keeps every single-function record for per-function quality and adds every chunked record for cross-function consistency, in the expectation that one model can hold both.

## 16.2 The mixed dataset

| Dataset | Train records | Train tokens | Format |
|---|---|---|---|
| data_v6 (round 6) | 17,600 | 63.1M | One function per record |
| data_v8b_chunk (round 8) | 9,175 | 49.6M | Up to six functions per record |
| data_v9_mixed (round 9) | 26,775 | 113.4M | Both, interleaved |

The two sets share the same 68 pinned development contracts, so concatenating them introduces no validation contamination; this was verified before building. The combined set is shuffled with a fixed seed so the two formats interleave. Without shuffling the model would see every single-function record before any chunked one, and the learning-rate schedule would decay to zero while training on chunked data alone, which would reproduce round 8 rather than test anything new.

Only four records of 26,775 exceeded the 8,192-token cap, because both source sets were already built within it.

## 16.3 Cost and configuration

Round 9 continues from adapters/v6, the model of record, with the same hyperparameters as rounds 6 and 8 — rank 32, alpha 64, learning rate 1e-4, one epoch, sequence length 8192, liger-kernel — so the data format is the only variable. Peak VRAM is 15.7 GB of the 24 GB card.

| Round | Train tokens | GPU-hours | Note |
|---|---|---|---|
| Round 6 | 63.1M | 29.2 | Best single model |
| Round 8 | 49.6M | 17.36 | Cheapest; regression |
| Round 9 | 113.4M | ~50 (estimated) | 1.8x round 6 |

**At roughly fifty GPU-hours, about two days, round 9 is the most expensive round the project has run.** The cost follows directly from the design: every function appears twice in the training set, once alone and once inside a chunk, which is the point of the experiment but also doubles the work. The run checkpoints every 100 steps, so it can be stopped at any point and still yield a usable adapter.

The risk is bounded by construction. Round 9 writes to a new adapter directory and changes nothing else, so adapters/v6 and the round 8 adapter both remain intact and the 57.5% ensemble result stands regardless of how round 9 turns out.

## 16.4 What round 9 would allow if it works

A model trained on both formats can be run in both modes at inference: once generating one function per call, once generating them in chunks, keeping whichever output the compiler accepts. That would reproduce the benefit of the section 15 ensemble from a single adapter rather than two, which is a simpler system to describe and to maintain.

Round 9 will be judged the way round 8 was: on the compile rate at the end of the full repair chain, on the 68 development contracts first as a gate, then on the held-out 285. Its validation loss will not be comparable to any earlier round, because its validation set mixes both record formats and therefore measures something different.

One question remains open and will be answered separately once the GPU is free. The two adapters combined in section 15 are not independent: round 8 was trained starting from round 6, and their effective weight updates have a cosine similarity of 0.92. The ensemble gain may therefore come partly from taking two samples rather than from two genuinely different models. Running round 6 twice with different sampling will separate the two explanations, and the answer affects how the 57.5% should be described.
