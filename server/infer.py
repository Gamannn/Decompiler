#!/usr/bin/env python3
"""
Run the decompile driver over the held-out contracts, on the server's GPU.

  python server/infer.py --adapter runs/v5/adapter --out outputs/model_v5
  python server/infer.py --adapter runs/v5/adapter --out outputs/model_v5 --chunk-budget 6000

Writes outputs/<run>/<contract>/{source.sol,result.json}, skipping contracts already done,
so it is safe to re-run after an interruption.
"""
import argparse, json, os, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import torch
import decompile as D


class LocalBackend:
    """The fine-tuned model in this process. Greedy, so runs are reproducible."""

    def __init__(self, adapter, base, four_bit):
        from peft import PeftModel
        from transformers import AutoConfig, AutoModelForCausalLM, AutoTokenizer, BitsAndBytesConfig
        bf16 = torch.cuda.is_bf16_supported()
        # a base that ships quantized brings its own config; a second one is an error
        prequant = getattr(AutoConfig.from_pretrained(base), 'quantization_config', None) is not None
        load_kw = {}
        if four_bit and not prequant:
            load_kw['quantization_config'] = BitsAndBytesConfig(
                load_in_4bit=True, bnb_4bit_quant_type='nf4', bnb_4bit_use_double_quant=True,
                bnb_4bit_compute_dtype=torch.bfloat16 if bf16 else torch.float16)
        # Passing quantization_config=None would OVERWRITE a prequantized checkpoint's own config
        # and make repr(config) die on NoneType.to_dict(). Omit the kwarg instead.
        # An adapter saved by an older transformers writes fields the current one rejects
        # (e.g. extra_special_tokens as a list). The base tokenizer is the same Qwen vocab,
        # so falling back to it is correct rather than merely convenient.
        self.tok = None
        if (Path(adapter) / 'tokenizer.json').exists():
            try:
                self.tok = AutoTokenizer.from_pretrained(adapter)
            except Exception as e:
                print(f'adapter tokenizer unusable ({e}); falling back to {base}', flush=True)
        if self.tok is None:
            self.tok = AutoTokenizer.from_pretrained(base)
        m = AutoModelForCausalLM.from_pretrained(
            base, dtype=torch.bfloat16 if bf16 else torch.float16,
            attn_implementation='sdpa', device_map={'': 0}, **load_kw)
        self.model = PeftModel.from_pretrained(m, adapter).eval()

    def generate(self, messages, max_new_tokens=1024):
        ids = self.tok.apply_chat_template(messages, add_generation_prompt=True, tokenize=True,
                                           return_tensors='pt', return_dict=True).to('cuda')
        with torch.no_grad():
            out = self.model.generate(**ids, max_new_tokens=max_new_tokens, do_sample=False,
                                      pad_token_id=self.tok.pad_token_id or self.tok.eos_token_id)
        return self.tok.decode(out[0][ids['input_ids'].shape[1]:], skip_special_tokens=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--adapter', required=True)
    a.add_argument('--base', default='unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit',
                   help='must match the base the adapter was trained on')
    a.add_argument('--dataset', default='giga700-dataset')
    a.add_argument('--contracts', default='data_fn_v2/val_contracts.json')
    a.add_argument('--out', required=True)
    a.add_argument('--chunk-budget', type=int, default=0)
    a.add_argument('--load-4bit', action='store_true')
    a.add_argument('--limit', type=int, default=None)
    a = a.parse_args()

    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    cids = json.load(open(a.contracts))
    cids = cids[:a.limit] if a.limit else cids
    backend = LocalBackend(a.adapter, a.base, a.load_4bit)
    print(f'loaded {a.adapter}; {torch.cuda.memory_allocated()/1e9:.1f} GB', flush=True)

    t_all = time.time()
    for i, cid in enumerate(cids, 1):
        if (out / cid / 'source.sol').exists():
            continue
        d = Path(a.dataset) / 'dataset' / cid
        t0 = time.time()
        res = D.run_contract(cid, (d / 'gigahorse.tac').read_text(errors='ignore'),
                             (d / 'bytecode.txt').read_text(), backend,
                             log=lambda s: None, chunk_budget=a.chunk_budget)
        (out / cid).mkdir(exist_ok=True)
        (out / cid / 'source.sol').write_text(res['source'])
        json.dump({k: v for k, v in res.items() if k != 'source'},
                  open(out / cid / 'result.json', 'w'), indent=1)
        print(f"[{i}/{len(cids)}] {cid}: {res['n_calls']} calls, {time.time()-t0:.0f}s "
              f"(elapsed {(time.time()-t_all)/60:.0f} min)", flush=True)
    print('done ->', out, flush=True)


if __name__ == '__main__':
    main()
