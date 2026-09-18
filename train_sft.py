#!/usr/bin/env python3
"""
Step 2: QLoRA supervised fine-tuning with TRL.

Loss is computed on the completion (Solidity) only; the prompt (TAC) is masked.
This is TRL's default for prompt/completion datasets.

Typical run on one 80 GB GPU (A100/H100):
  python train_sft.py --model google/gemma-4-12B-it --max-seq-len 16384 --out runs/gemma12b-r32

Smaller / cheaper sanity run on a 24 GB GPU:
  python train_sft.py --model google/gemma-4-E4B-it --max-seq-len 8192 --out runs/e4b-test
"""
import argparse, json, os, torch
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM, BitsAndBytesConfig
from peft import LoraConfig, prepare_model_for_kbit_training
from trl import SFTConfig, SFTTrainer

def parse():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='google/gemma-4-12B-it')
    ap.add_argument('--data', default='data')
    ap.add_argument('--out', default='runs/sft')
    ap.add_argument('--max-seq-len', type=int, default=16384)
    # --- the hyperparameters you will actually tune ---
    ap.add_argument('--lora-r', type=int, default=32)
    ap.add_argument('--lora-alpha', type=int, default=64)
    ap.add_argument('--lora-dropout', type=float, default=0.05)
    ap.add_argument('--lr', type=float, default=1.5e-4)
    ap.add_argument('--epochs', type=float, default=3)
    ap.add_argument('--batch', type=int, default=1, help='per-device micro-batch')
    ap.add_argument('--grad-accum', type=int, default=8, help='effective batch = batch * grad_accum')
    ap.add_argument('--warmup-ratio', type=float, default=0.03)
    ap.add_argument('--no-4bit', action='store_true', help='full-precision LoRA (needs more VRAM)')
    ap.add_argument('--eval-steps', type=int, default=25)
    return ap.parse_args()

def main():
    a = parse()
    os.makedirs(a.out, exist_ok=True)
    json.dump(vars(a), open(f'{a.out}/run_args.json', 'w'), indent=2)

    tok = AutoTokenizer.from_pretrained(a.model)
    tok.pad_token = tok.pad_token or tok.eos_token

    quant = None if a.no_4bit else BitsAndBytesConfig(
        load_in_4bit=True, bnb_4bit_quant_type='nf4',
        bnb_4bit_compute_dtype=torch.bfloat16, bnb_4bit_use_double_quant=True)
    model = AutoModelForCausalLM.from_pretrained(
        a.model, quantization_config=quant, torch_dtype=torch.bfloat16,
        attn_implementation='sdpa', device_map={'': 0})
    if quant is not None:
        model = prepare_model_for_kbit_training(model, use_gradient_checkpointing=True)

    lora = LoraConfig(
        r=a.lora_r, lora_alpha=a.lora_alpha, lora_dropout=a.lora_dropout,
        bias='none', task_type='CAUSAL_LM',
        target_modules=['q_proj', 'k_proj', 'v_proj', 'o_proj',
                        'gate_proj', 'up_proj', 'down_proj'])

    ds = load_dataset('json', data_files={'train': f'{a.data}/train.jsonl',
                                          'val': f'{a.data}/val.jsonl'})
    ds = ds.remove_columns(['id'])

    cfg = SFTConfig(
        output_dir=a.out,
        max_length=a.max_seq_len,
        num_train_epochs=a.epochs,
        per_device_train_batch_size=a.batch,
        per_device_eval_batch_size=a.batch,
        gradient_accumulation_steps=a.grad_accum,
        learning_rate=a.lr,
        lr_scheduler_type='cosine',
        warmup_ratio=a.warmup_ratio,
        weight_decay=0.0,
        bf16=True,
        gradient_checkpointing=True,
        gradient_checkpointing_kwargs={'use_reentrant': False},
        optim='paged_adamw_8bit' if quant is not None else 'adamw_torch',
        logging_steps=5,
        eval_strategy='steps', eval_steps=a.eval_steps,
        save_strategy='steps', save_steps=a.eval_steps, save_total_limit=3,
        load_best_model_at_end=True, metric_for_best_model='eval_loss',
        report_to='none',
        completion_only_loss=True,   # mask the TAC prompt, learn only the Solidity
        packing=False,               # samples are long; never pack them together
    )
    trainer = SFTTrainer(model=model, args=cfg, peft_config=lora,
                         train_dataset=ds['train'], eval_dataset=ds['val'],
                         processing_class=tok)
    trainer.train()
    trainer.save_model(f'{a.out}/adapter')
    print('saved LoRA adapter to', f'{a.out}/adapter')

if __name__ == '__main__':
    main()
