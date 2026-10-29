# Experiment records

| file | contents |
|---|---|
| `EXPERIMENT_LOG.md` | every experiment, EXP-00 to EXP-19, chronological |
| `METRICS_COMPARISON.md` | Table A in-split (285), Table B dev68, Table C independent pilot. Never combine across tables |
| `EDGE_CASES.md` | EC-01 to EC-32 |
| `REGRESSION_LOG.md` | R-01 to R-14 |
| `DECISION_LOG.md` | DEC-01 to DEC-23, pending decisions, discrepancies D-01 to D-07 |
| `evidence/` | `score_all.py` (read-only re-scorer), `all_scores.json` (every output dir, per contract [ok, success]), `stages_285.json` (285 fix series with coverage / error), `dev_overlap.json` (dev68 vs 285 Jaccard) |

Re-score: `./.venv-gpu/bin/python experiment_records/evidence/score_all.py <out.json>` (CPU, a few minutes, read-only).

## Template for a new experiment (fill in the first block BEFORE running)

```
### EXP-NN · <date> · <short name>
- Pipeline / code version: <tag, backup path or hash>      - Baseline compared against: <EXP id + output dirs>
- Hypothesis:                                              - Success criteria (decided in advance):
- Change tested:                                           - Data: <set, n, in-split / dev / independent>
- Command(s):                                              - Output dirs / logs:
--- after running ---
- Compilation (success = ok AND >= 1 function): r6 / r8 / union, clean where applicable
- Target-error resolution (resolved / removed / masked / still):
- Semantic fidelity (selectors_broken, coverage, manual labels):
- Regressions (per contract) and earlier gains preserved?:
- Runtime / cost:
- Conclusion and next action:   -> also update METRICS_COMPARISON, EDGE_CASES, REGRESSION_LOG, DECISION_LOG
```
