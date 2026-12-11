# LLM-Based Decompilation of Deployed EVM Bytecode to Compilable Solidity

A five-phase pipeline that decompiles deployed Ethereum Virtual Machine (EVM) bytecode back to Solidity source code that the Solidity compiler (`solc`) accepts. Built as a research project for ACM ASIACCS 2027.

https://decompiler1.vercel.app/

![Pipeline](code/pipeline_diagram.png)

## Results

| Metric | Value |
|---|---|
| In-split compile rate (285 contracts) | **210/285 = 73.7%** |
| Clean subset (233 uncontaminated) | **167/233 = 71.7% ± 5.8** |
| Independent evaluation (59 contracts) | **16/59 = 27.1%** |
| ABI F1 (compiling files) | **0.952** |
| Baselines: Panoramix, heimdall | 0/285 (0%) |
| Baseline: SmartHalo | 13/73 (17.8%) |

> The 71.7% rate is in-split for post-generation repair and declaration-pass development. The 27.1% independent rate is the fair generalisation figure.

![Trajectory](code/fig_trajectory.png)

## Pipeline Overview

**Phase 1 — Lifting.** Extract the compiler version from bytecode metadata. Lift bytecode to three-address code (TAC) using [Gigahorse](https://github.com/nevillegrech/gigahorse-toolchain). Split and compress per-function TAC.

**Phase 2 — Generation.** A QLoRA-fine-tuned [Qwen2.5-Coder-7B](https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct) generates a contract skeleton (declarations) and each function body separately (~6–12 calls per contract). A programmatic assembler combines them into one `.sol` file.

**Phase 3 — Declaration Pass.** A scanner detects identifiers the generated functions reference but the skeleton did not declare. A single LLM call infers the missing declarations from usage patterns. Skipped for 43% of contracts with no gaps. This is the largest single gain in the project (+84 raw-stage contracts for round 6, +18 union at the end of the full chain).

**Phase 4 — Repair.** Iterative compiler-guided repair (up to 3 rounds):
- Rule-based repair: syntax fixes, renames, declaration synthesis, deduplication
- Single-window model repair: one error at a time, using the base code model
- Multi-location model repair: up to 4 related code units edited together

Each edit is kept only if recompilation improves.

**Phase 5 — Validation.** Compilation check with `solc`, ensemble selection (run both adapters, keep whichever output compiles), and optional vulnerability scanning.

## Repository Structure

```
├── decompile.py              # Main pipeline: generation + assembly
├── declaration_pass.py       # Phase 3: missing declaration inference
├── repair.py                 # Phase 4: rule-based repair
├── llm_repair.py             # Phase 4: model-assisted repair (single + multi)
├── prepare_functions.py      # TAC preprocessing and prompt construction
├── evaluate.py               # Compilation scoring (compile_src)
├── baseline_eval.py          # Baseline tool evaluation
├── vuln_detect.py            # Vulnerability detection adapter
├── parse_vuln_report.py      # Vulnerability report analysis
│
├── server/
│   ├── infer.py              # GPU inference server
│   ├── train.py              # QLoRA fine-tuning (SFT)
│   └── serve_openai.py       # OpenAI-compatible API wrapper
│
├── prepare_data.py           # Training data preparation
├── prepare_vuln_data.py      # Vulnerability training data
├── convert_real_vuln.py      # Real audit data conversion
│
├── giga300/                  # Test set metadata (285 contracts)
├── batch7_contracts_300/     # Independent evaluation contracts
├── indep_eval/               # Independent evaluation framework
│   ├── code_base/            # Frozen pre-fix4 baseline
│   ├── code_fix8/            # Frozen fix8 checkpoint
│   ├── code_fix9a/           # Frozen fix9a checkpoint
│   └── score.py              # Evaluation scorer
│
├── experiment_records/       # Experiment log, metrics, edge cases
└── RUNBOOK.md                # Server workflow documentation
```

## Training

Two LoRA adapters fine-tuned on the same Qwen2.5-Coder-7B-Instruct base:

| Adapter | Data format | Training records | GPU hours | Purpose |
|---|---|---|---|---|
| `adapters/v6` | Single-function | 17,600 | 29.2 | Primary generation |
| `runs/v8/adapter` | Chunked (multi-function) | 9,175 | 17.4 | Ensemble diversity |

Hyperparameters: LoRA rank 32, alpha 64, lr 1e-4, 1 epoch, max-seq 8192, Liger kernels. Hardware: single NVIDIA A5000 (24 GB), shared.

A separately trained vulnerability adapter (`runs/vuln_v2/adapter`) scans compiling output for security issues (1,332 training records: 45.5% safe, 54.5% vulnerable).

## Usage

### Inference (requires GPU server with adapters)

```bash
# Single contract
python decompile.py \
    --tac-dir giga300/b04_contract_101 \
    --adapter adapters/v6 \
    --output output.sol

# With declaration pass (recommended)
python decompile.py \
    --tac-dir giga300/b04_contract_101 \
    --adapter adapters/v6 \
    --decl-pass \
    --output output.sol

# Chunked inference (round 8 adapter)
python decompile.py \
    --tac-dir giga300/b04_contract_101 \
    --adapter runs/v8/adapter \
    --chunk-budget 7600 \
    --output output.sol
```

### Repair

```bash
# Rule-based repair
python repair.py output.sol --solc-version 0.4.24

# Model-assisted repair (single-window + multi-location)
python llm_repair.py output.sol --solc-version 0.4.24
python llm_repair.py output.sol --solc-version 0.4.24 --multi --skip-single
```

### Vulnerability scanning

```bash
python vuln_detect.py \
    --source-dir outputs/giga300_v6_declpass_fix9a/ \
    --adapter runs/vuln_v2/adapter \
    --output-dir outputs/vuln_scan/
```

### Evaluation

```bash
# Score compilation rate
python evaluate.py --output-dir outputs/giga300_v6_declpass_fix9a/

# Baseline comparison
python baseline_eval.py
```

### Training

```bash
# Prepare training data
python prepare_data.py \
    --corpus giga1700-dataset/ \
    --output data_v6/ \
    --max-tokens 8192

# Fine-tune
python server/train.py \
    --data data_v6/ \
    --init-adapter adapters/v3 \
    --output runs/v6 \
    --lora-r 32 --lora-alpha 64 \
    --lr 1e-4 --epochs 1 \
    --max-seq 8192 --liger
```

## Key Findings

1. **Repair > Training.** Post-generation repair nearly doubles the raw compile rate. Training gains become visible only once repair can convert them.

2. **Ensemble from diversity.** Two adapters trained on different data formats (single-function vs chunked) fail on different contracts. Keeping whichever output compiles adds +7.7 percentage points. Weight merging and prompt-format variation do not reproduce this — the diversity must come from separate weights.

3. **Skeleton gap, not function disagreement.** The dominant failure mode was missing skeleton declarations (167/170 undeclared names), not cross-function naming conflicts. The declaration pass targets this directly.

4. **Cheap signals mislead.** Validation loss, raw compile rate, and the 68-contract dev set each ranked models in the wrong order. Repair tuned on the test set improved it without improving independent contracts.

## Vulnerability Detection

The vuln_v2 adapter scans compiling contracts for security issues:

| Metric | v1 (synthetic only) | v2 (+ real safe examples) |
|---|---|---|
| Functions classified safe | 0% | 89.1% |
| Vulnerabilities found | 1,659 | 162 |
| Contracts with 0 findings | 0% | 44.3% |
| Compilation preserved | 100% | 100% |

Covers 4 categories: integer overflow, timestamp dependence, access control, frozen ether. Heuristic classification: 56% plausibly correct, 25% misclassified type, 17% uncertain, 2% ineffective. Requires further calibration against real audit labels.

## Requirements

- Python 3.10+
- PyTorch 2.0+
- transformers < 5.0
- peft, bitsandbytes
- py-solc-x (for `solc` version management)
- Gigahorse (Docker: `dockerofsyang/skanf:latest`)
- NVIDIA GPU with >= 16 GB VRAM for inference, >= 24 GB for training

## Citation

Paper under review at ACM ASIACCS 2027 (double-blind).

## License

Research code. Not licensed for production use.
