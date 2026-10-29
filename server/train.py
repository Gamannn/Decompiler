#!/usr/bin/env python3
"""
Training on a real GPU. Replaces the Kaggle notebooks: no cells, resumable, runs under nohup.

Defaults adapt to the card it finds: bf16 where supported, 4-bit only when VRAM is tight,
batch size from free memory. Everything can be overridden.

  # continue the best adapter on the v2 data at longer sequences (the A5000 run)
  python server/train.py --data data_fn_v2 --init-adapter adapters/v3 \
      --max-seq 8192 --epochs 2 --out runs/v5

  # from scratch
  python server/train.py --data data_fn_v2 --out runs/scratch

  # resume after a crash: same --out, it picks up the last checkpoint

Rank is fixed once an adapter exists. --init-adapter keeps its rank and ignores --lora-r;
--merge-init is the only way around that and needs a full-precision base in ~40 GB of VRAM.
"""
import argparse, json, os, subprocess, sys, time
from pathlib import Path

import torch
from datasets import load_dataset
from peft import LoraConfig, PeftModel, prepare_model_for_kbit_training
from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
from trl import SFTConfig, SFTTrainer

TARGETS = ['q_proj', 'k_proj', 'v_proj', 'o_proj', 'gate_proj', 'up_proj', 'down_proj']


def gpu_facts():
    if not torch.cuda.is_available():
        sys.exit('no CUDA device visible')
    p = torch.cuda.get_device_properties(0)
    return {'name': p.name, 'gb': p.total_memory / 1e9, 'bf16': torch.cuda.is_bf16_supported(),
            'count': torch.cuda.device_count()}


def parse():
    a = argparse.ArgumentParser()
    a.add_argument('--model', default='unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit',
                   help='the base adapters/v3 was trained on. Already 4-bit: a 5.5 GB download '
                        'instead of 15.2 GB, and the exact weights the adapter was fitted to. '
                        'Pass Qwen/Qwen2.5-Coder-7B-Instruct for full precision on a big card.')
    a.add_argument('--data', default='data_fn_v2', help='dir holding train.jsonl and val.jsonl')
    a.add_argument('--out', required=True)
    a.add_argument('--init-adapter', default=None, help='continue from this LoRA instead of a fresh one')
    a.add_argument('--merge-init', action='store_true',
                   help='fold --init-adapter into the base weights, then start a FRESH LoRA. '
                        'The only way to change rank while keeping what the old adapter learned. '
                        'Needs bf16 weights in memory, so no 4-bit and roughly 40 GB of VRAM.')
    a.add_argument('--max-seq', type=int, default=8192)
    a.add_argument('--lora-r', type=int, default=64)
    a.add_argument('--lora-alpha', type=int, default=None, help='default: 2x rank')
    a.add_argument('--lr', type=float, default=1e-4)
    a.add_argument('--epochs', type=float, default=2)
    a.add_argument('--batch', type=int, default=0, help='0 = pick from VRAM')
    a.add_argument('--grad-accum', type=int, default=0, help='0 = keep effective batch at 16')
    a.add_argument('--eval-n', type=int, default=200, help='validation subset size')
    a.add_argument('--eval-every', type=int, default=100)
    a.add_argument('--save-every', type=int, default=100)
    a.add_argument('--load-4bit', choices=['auto', 'yes', 'no'], default='auto')
    a.add_argument('--liger', action='store_true',
                   help='fused Liger kernels. The big win is fused linear+cross-entropy, which never '
                        'materialises the [seq x 152k vocab] logits tensor -- that tensor is what OOMs '
                        'a 24 GB card at seq 8192. Needs: pip install liger-kernel')
    a.add_argument('--no-resume', action='store_true')
    return a.parse_args()


def main():
    a = parse()
    g = gpu_facts()
    print(f"GPU: {g['name']}  {g['gb']:.0f} GB  bf16={g['bf16']}  visible={g['count']}", flush=True)

    # A checkpoint that ships quantized carries its own config; passing a second one is an error.
    prequant = getattr(AutoConfig.from_pretrained(a.model), 'quantization_config', None) is not None
    four_bit = True if prequant else {'yes': True, 'no': False}.get(a.load_4bit, g['gb'] < 40)
    if prequant and a.load_4bit == 'no':
        sys.exit(f'{a.model} is already quantized; --load-4bit no needs a full-precision base '
                 f'such as Qwen/Qwen2.5-Coder-7B-Instruct')
    if a.batch == 0:
        a.batch = 4 if g['gb'] >= 70 else 2 if g['gb'] >= 40 else 1
    if a.grad_accum == 0:
        a.grad_accum = max(1, 16 // a.batch)
    alpha = a.lora_alpha or a.lora_r * 2
    if a.init_adapter and not a.merge_init:      # the adapter dictates rank; report it truthfully
        _old = json.load(open(Path(a.init_adapter) / 'adapter_config.json'))
        if _old.get('r') != a.lora_r:
            print(f"NOTE: continuing {a.init_adapter} keeps its rank {_old.get('r')}; "
                  f"--lora-r {a.lora_r} is ignored (use --merge-init to change rank)", flush=True)
        a.lora_r, alpha = _old.get('r'), _old.get('lora_alpha')
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    print(f"4bit={four_bit}{' (prequantized)' if prequant else ''}  batch={a.batch}x{a.grad_accum}  "
          f"seq={a.max_seq}  r={a.lora_r}/a={alpha}  lr={a.lr}", flush=True)

    tok = AutoTokenizer.from_pretrained(a.model)
    tok.pad_token = tok.pad_token or tok.eos_token

    load_kw = {}
    if four_bit and not prequant:
        load_kw['quantization_config'] = BitsAndBytesConfig(
            load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_use_double_quant=True,
            bnb_4bit_compute_dtype=torch.bfloat16 if g['bf16'] else torch.float16)
    # A prequantized checkpoint carries its own config. Passing quantization_config=None here
    # does NOT mean "leave it alone" -- it overwrites the checkpoint's, and repr(config) then
    # dies on NoneType.to_dict(). So omit the kwarg entirely rather than passing None.
    model = AutoModelForCausalLM.from_pretrained(
        a.model, dtype=torch.bfloat16 if g['bf16'] else torch.float16,
        attn_implementation='sdpa', device_map={'': 0}, **load_kw)
    model.config.use_cache = False
    if four_bit:
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)

    peft_cfg = None
    if a.init_adapter and a.merge_init:
        if four_bit:
            sys.exit(f"--merge-init folds the adapter into the base weights, so they must be "
                     f"full precision: about 40 GB of VRAM and a non-quantized --model. "
                     f"This card has {g['gb']:.0f} GB. Drop --merge-init and keep the adapter's "
                     f"own rank instead.")
        model = PeftModel.from_pretrained(model, a.init_adapter).merge_and_unload()
        peft_cfg = LoraConfig(r=a.lora_r, lora_alpha=alpha, lora_dropout=0.0, bias='none',
                              task_type='CAUSAL_LM', target_modules=TARGETS)
        print(f'merged {a.init_adapter} into the base; fresh LoRA at r={a.lora_r}', flush=True)
    elif a.init_adapter:
        model = PeftModel.from_pretrained(model, a.init_adapter, is_trainable=True)
        print(f'continuing from {a.init_adapter}', flush=True)
    else:
        peft_cfg = LoraConfig(r=a.lora_r, lora_alpha=alpha, lora_dropout=0.0, bias='none',
                              task_type='CAUSAL_LM', target_modules=TARGETS)

    # TRL computes loss on the completion only for prompt/completion datasets
    ds = load_dataset('json', data_files={'train': f'{a.data}/train.jsonl', 'val': f'{a.data}/val.jsonl'})
    keep = {'prompt', 'completion'}
    ds = ds.remove_columns([c for c in ds['train'].column_names if c not in keep])

    def n_tokens(msgs):
        # transformers 5.x returns a BatchEncoding here, 4.x a plain list of ids.
        # len() of the BatchEncoding is 2 (its keys), which would pass every record.
        out = tok.apply_chat_template(msgs, tokenize=True)
        return len(out['input_ids']) if hasattr(out, 'keys') else len(out)

    def fits(ex):
        return n_tokens(ex['prompt'] + ex['completion']) <= a.max_seq - 8
    before = {k: len(v) for k, v in ds.items()}
    ds = ds.filter(fits, num_proc=8)      # drop, never truncate: a clipped target teaches early stopping
    print('kept after length filter:', {k: f'{len(v)}/{before[k]}' for k, v in ds.items()}, flush=True)
    val = ds['val'].shuffle(seed=0).select(range(min(a.eval_n, len(ds['val']))))

    cfg = SFTConfig(
        output_dir=str(out), max_length=a.max_seq,
        num_train_epochs=a.epochs,
        per_device_train_batch_size=a.batch, per_device_eval_batch_size=a.batch,
        gradient_accumulation_steps=a.grad_accum,
        learning_rate=a.lr, lr_scheduler_type='cosine', warmup_ratio=0.03,
        bf16=g['bf16'], fp16=not g['bf16'],
        gradient_checkpointing=True, gradient_checkpointing_kwargs={'use_reentrant': False},
        optim='paged_adamw_8bit' if four_bit else 'adamw_torch',
        logging_steps=10,
        eval_strategy='steps', eval_steps=a.eval_every,
        save_strategy='steps', save_steps=a.save_every, save_total_limit=3,
        report_to='none', dataset_num_proc=8, packing=False,
        completion_only_loss=True,
        use_liger_kernel=a.liger,
    )
    trainer = SFTTrainer(model=model, args=cfg, peft_config=peft_cfg,
                         train_dataset=ds['train'], eval_dataset=val, processing_class=tok)

    # Prove the loss is on the Solidity only, not on the TAC prompt. Labels are built by the
    # collator from completion_mask, not stored on the dataset, so ask the collator for them.
    batch = trainer.data_collator([trainer.train_dataset[0]])
    ids, labels = batch['input_ids'][0], batch['labels'][0]
    n_train = int((labels != -100).sum())
    print(f'masking check: prompt {len(ids) - n_train} tokens, trained {n_train} tokens', flush=True)
    assert 0 < n_train < 0.6 * len(ids), 'completion masking looks wrong'

    ck = sorted(out.glob('checkpoint-*'), key=lambda p: int(p.name.split('-')[1]))
    resume = str(ck[-1]) if ck and not a.no_resume else None
    if resume: print('resuming from', resume, flush=True)

    t0 = time.time()
    trainer.train(resume_from_checkpoint=resume)
    print(f'trained in {(time.time() - t0) / 3600:.2f} h', flush=True)

    adapter = out / 'adapter'
    trainer.save_model(str(adapter)); tok.save_pretrained(str(adapter))
    json.dump(trainer.state.log_history, open(out / 'log_history.json', 'w'), indent=1)
    evals = [(h['step'], round(h['eval_loss'], 4)) for h in trainer.state.log_history if 'eval_loss' in h]
    print('eval losses:', evals, flush=True)
    print('adapter ->', adapter, flush=True)


if __name__ == '__main__':
    main()
