# Decision log

Accepted / rejected / pending decisions, with the evidence. Tags: [re-scored] 14 Oct, [log], [CLAUDE.md].

## Decisions

| ID | date | decision | type | evidence | preserves earlier gains? |
|---|---|---|---|---|---|
| DEC-01 | 26 Sep | Success is measured by compilation, scored with `evaluate.compile_src` | method | CLAUDE.md | — |
| DEC-02 | 28 Sep | Create `giga300/uncontaminated.json` (233); report the clean subset | method | 52 of the 285 resemble round-6 training data [CLAUDE.md] | — |
| DEC-03 | 29 Sep | **Reject** prompt trimming (round 7) | rejected | dev 14/68 vs 22/68 [re-scored] | — |
| DEC-04 | 30 Sep | **Accept** rule-repair fixes (event / library / modifier synthesis etc.) | accepted | rule stage 111 -> 135 [partly re-scored, D-01] | yes, after reverting R-01 |
| DEC-05 | 30 Sep | Save partial rule progress only when the error count strictly falls | accepted | CLAUDE.md 30 Sep | yes. Later found to discard certain progress (EC-12) |
| DEC-06 | 1 Oct | **Reject** chunked inference with `adapters/v6` | rejected | clean ok 63 -> 52 [re-scored] | — |
| DEC-07 | 1 Oct | **Keep** scope-aware declaration insertion despite 0 headline change | accepted | ok 153 -> 153; better intermediate state [CLAUDE.md] | yes |
| DEC-08 | 2 Oct | Exclude empty shells (`success`) | method | round 6 153 -> 148, round 8 142 -> 136 [re-scored] | — |
| DEC-09 | 2 Oct | **Adopt the union** of round 6 and round 8; keep `runs/v8` | accepted | success 172/285, clean 134 [re-scored] | yes |
| DEC-10 | 2 Oct | Dev68 is a go/no-go gate, never the result | method | dev ranked round 8 > round 6; the 285 ranked the reverse [re-scored] | — |
| DEC-11 | 4–5 Oct | **Reject** five repair hypotheses (multi-arity reverted) | rejected | 0 conversions each [CLAUDE.md] | yes |
| DEC-12 | 5 Oct | **Do not run round 9 on the 285** | rejected | dev single 28, chunked 31, both below rounds 6 / 8 [re-scored] | — |
| DEC-13 | 5–6 Oct | Merged v6+v8 adapter | **Not recorded** | dev chain 31 / 29 [re-scored] | — |
| DEC-14 | 6 Oct | Declaration pass (`declare_pass.py`) | **Not recorded** | raw -> dp: v6 89 -> 113, v8 89 -> 117 [log]; not part of the fix chain | — |
| DEC-15 | 8 Oct | **Accept** fix4 / fix5 / fix6 | accepted | union 171 -> 177, 0 net regressions vs the same-day control [re-scored] | yes (b05_066 lost at fix4 and recovered at fix6) |
| DEC-16 | 8 Oct | **Never save a merged-but-failing partial** (fix6) | accepted | 17 such partials converted 0 and cost b05_066 [CLAUDE.md] | yes |
| DEC-17 | 8 Oct | **Accept** fix7 although union is unchanged | accepted | round 8 +2, 0 regressions, 4 deterministic bugs fixed [re-scored] | yes |
| DEC-18 | 9 Oct | **Accept** fix8 multi-location model repair | accepted | union 177 -> 187, 0 regressions [re-scored]; 3 unacceptable gains logged | compile yes; semantics partially (R-08) |
| DEC-19 | 9 Oct | Label 187/285 as IN-SPLIT; quote 172/134 as the pre-tuning figure | method | dev-independent 15 -> 15 [re-scored] | — |
| DEC-20 | 14 Oct | Pilot primary = one contract per near-duplicate family (17 -> 10) | method | flattened bridge JSON showed J 0.85–1.00 within families [log] | — |
| DEC-21 | 14 Oct | **Do not change** evaluation methodology mid-pilot (the `^0.8` issue left as is) | method | same evaluator in both arms keeps the comparison fair [CLAUDE.md] | — |
| DEC-23 | 14 Oct | **Accept fix9a** (variable/function collision: rename the variable, never delete the function) as the best in-split pipeline; merge into the working `repair.py` pending user approval. b05_060's two public string getters may be demoted (not in the true set; absent from the original) | accepted | EXP-19: 285 union 187 -> 188, 0 regressions, unacceptable flags r6 15 -> 8, pilot 1 -> 0 | yes |
| DEC-22 | 14 Oct | fix9 plan: evaluator first, then semantic fixes, then save certain progress, then fidelity gates | **pending approval** | `indep_eval/plan_fix9/PLAN.md` | the plan requires 0 per-contract losses except named gate losses |

## Pending user decisions (blockers)
1. Approve a fresh Etherscan fetch for the ~300-contract independent evaluation, and choose the address source.
2. Era policy: match the 285's 0.4-era mix, or use post-cutoff (0.8.x) contracts.
3. Whether to adopt the `pick_solc` correction (E1) as a disclosed methodology change.
4. Rotate the hard-coded Etherscan key in `thikm_workspace/fetch_700.py` (shared account) before reuse.
5. Approve fix9 steps individually. fix9a done and verified; **user decision 14 Oct: do not merge yet. Keep fix8 frozen,
   fix9a isolated, and run all further work in versioned directories. Promote a version only on explicit approval.**
6. Approve EXP-20 (fix9b, SafeMath bodies) as the next experiment.

## Discrepancies flagged for review (not silently resolved)

| ID | discrepancy | sources | status |
|---|---|---|---|
| D-01 | 30 Sep rule-stage sequence 111 -> 121 -> 126 -> 131 -> 135: only 111 (`giga300_v6_rep`), 121 (`giga300_v6_repv2`) and 135 (9 Oct `sanity_v6` re-run) match a saved directory. `giga300_v6_rep3..rep7` hold 116 / 145 / 145 / 151 / 153 ok, a mix of rule-only and model-repaired states | CLAUDE.md vs `all_scores.json` | open: mapping of 126 / 131 not recorded |
| D-02 | Baseline 171 (8 Oct control) vs 172 (2 Oct union); round 6 147 vs 148; rule stage 134 vs 135 | `*_base_rep*` vs `giga300_v6_rep8`, `sanity_v6` | cause recorded (control imported the edited `decompile.py`); both kept |
| D-03 | `baselines/comparison.json` lists ours as `compiling_nonempty` 129; the function-count re-score gives 126 | comparison.json vs `giga300_final` re-score | open: two definitions of "non-empty" |
| D-04 | `outputs/model_v3_repaired` holds 149 dirs (duplicate `"<id> 4"` copies, `eval 4.json`, `repair 2.json`) | directory listing | open: which copy produced the reported number is unknown |
| D-05 | Pilot cost: CLAUDE.md says "inference 72 min + repair ~20 min"; log mtimes show 16:12 -> 17:24 (≈ 72 min) for the whole run | `indep_eval/logs_pilot/*` | open |
| D-06 | Experiments EXP-10 (merged adapter) and EXP-11 (declaration pass) have outputs and logs but no CLAUDE.md entry, hypothesis or conclusion | `outputs/dev_merge_*`, `dp_*.log` | open: needs the user's account |
| D-07 | "Dev 15 -> 15" holds only for the independent 22. All of dev68 is 44 -> 44 (round 6 33 -> 35) | `val_dev_*` | clarified in METRICS_COMPARISON |
