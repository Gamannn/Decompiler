#!/usr/bin/env python3
"""Step 3: merge the LoRA adapter into the base weights (bf16) so it can be served
with vLLM/llama.cpp. Convert to GGUF afterwards with llama.cpp's convert_hf_to_gguf.py."""
import argparse, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from peft import PeftModel
ap = argparse.ArgumentParser()
ap.add_argument('--model', default='google/gemma-4-12B-it')
ap.add_argument('--adapter', required=True)
ap.add_argument('--out', required=True)
a = ap.parse_args()
base = AutoModelForCausalLM.from_pretrained(a.model, torch_dtype=torch.bfloat16, device_map='cpu')
merged = PeftModel.from_pretrained(base, a.adapter).merge_and_unload()
merged.save_pretrained(a.out, safe_serialization=True)
AutoTokenizer.from_pretrained(a.model).save_pretrained(a.out)
print('merged model at', a.out)
