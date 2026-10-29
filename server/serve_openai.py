#!/usr/bin/env python3
"""A minimal OpenAI-compatible /v1/chat/completions server over a local transformers model.

Why not vLLM: its install stalled mid-download on this link, and nothing here needs vLLM's
scheduler. SmartHalo drives ~10 concurrent threads, so the only thing that matters is that
concurrent requests are BATCHED rather than serialised -- serially a 2,873-function stage would
take most of a day, batched it takes under an hour. Stdlib HTTP plus the model already in the
HF cache, so there is nothing to download.

  python server/serve_openai.py --port 8000
  curl localhost:8000/v1/models

Requests that arrive within BATCH_WAIT of each other are padded and generated together. Every
reply is greedy, so a rerun gives the same answer.
"""
import argparse, json, threading, time, uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer

BATCH_WAIT = 0.25      # seconds to let a batch fill before running it
MAX_BATCH = 8          # left padding + 4-bit 7B: 8 sequences fit in 24 GB with room to spare

_q, _lock, _cv = [], threading.Lock(), None
MODEL = TOK = None
NAME = ''


class Job:
    __slots__ = ('messages', 'max_new_tokens', 'out', 'done')

    def __init__(self, messages, max_new_tokens):
        self.messages, self.max_new_tokens = messages, max_new_tokens
        self.out, self.done = None, threading.Event()


def worker():
    while True:
        with _lock:
            while not _q:
                _cv.wait()
            time.sleep(BATCH_WAIT)                 # let siblings arrive before we commit
            batch, del_n = _q[:MAX_BATCH], min(len(_q), MAX_BATCH)
            del _q[:del_n]
        try:
            run_batch(batch)
        except Exception as e:                     # one bad batch must not kill the server
            for j in batch:
                j.out = f'[server error: {type(e).__name__}: {e}]'
                j.done.set()


def run_batch(batch):
    texts = [TOK.apply_chat_template(j.messages, add_generation_prompt=True, tokenize=False)
             for j in batch]
    TOK.padding_side = 'left'                      # generation reads from the right edge
    enc = TOK(texts, return_tensors='pt', padding=True, truncation=True, max_length=7000).to('cuda')
    with torch.no_grad():
        out = MODEL.generate(**enc, max_new_tokens=max(j.max_new_tokens for j in batch),
                             do_sample=False, pad_token_id=TOK.pad_token_id or TOK.eos_token_id)
    gen = out[:, enc['input_ids'].shape[1]:]
    for j, row in zip(batch, gen):
        j.out = TOK.decode(row, skip_special_tokens=True)
        j.done.set()


class H(BaseHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'

    def _send(self, code, obj):
        body = json.dumps(obj).encode()
        self.send_response(code)
        self.send_header('Content-Type', 'application/json')
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass                                        # the access log would drown the stage output

    def do_GET(self):
        if self.path.rstrip('/').endswith('/models'):
            self._send(200, {'object': 'list', 'data': [{'id': NAME, 'object': 'model'}]})
        else:
            self._send(404, {'error': 'not found'})

    def do_POST(self):
        if not self.path.rstrip('/').endswith('/chat/completions'):
            return self._send(404, {'error': 'not found'})
        try:
            req = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))) or b'{}')
        except Exception as e:
            return self._send(400, {'error': str(e)})
        job = Job(req.get('messages', []), int(req.get('max_tokens') or 1536))
        with _lock:
            _q.append(job)
            _cv.notify()
        if not job.done.wait(timeout=900):
            return self._send(504, {'error': 'generation timed out'})
        self._send(200, {'id': 'chatcmpl-' + uuid.uuid4().hex[:12], 'object': 'chat.completion',
                         'created': int(time.time()), 'model': req.get('model', NAME),
                         'choices': [{'index': 0, 'finish_reason': 'stop',
                                      'message': {'role': 'assistant', 'content': job.out}}],
                         'usage': {'prompt_tokens': 0, 'completion_tokens': 0, 'total_tokens': 0}})


def main():
    global MODEL, TOK, NAME, _cv
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='unsloth/Qwen2.5-Coder-7B-Instruct-bnb-4bit')
    ap.add_argument('--name', default='Qwen/Qwen2.5-Coder-7B-Instruct')
    ap.add_argument('--port', type=int, default=8000)
    ap.add_argument('--workers', type=int, default=1)
    a = ap.parse_args()
    NAME = a.name
    _cv = threading.Condition(_lock)

    print(f'loading {a.model} ...', flush=True)
    TOK = AutoTokenizer.from_pretrained(a.model)
    if TOK.pad_token is None:
        TOK.pad_token = TOK.eos_token
    # The checkpoint is prequantized: passing quantization_config here would OVERWRITE its own
    # and break repr(config). Let from_pretrained read what the checkpoint already carries.
    MODEL = AutoModelForCausalLM.from_pretrained(
        a.model, dtype=torch.bfloat16 if torch.cuda.is_bf16_supported() else torch.float16,
        attn_implementation='sdpa', device_map={'': 0}).eval()
    for _ in range(a.workers):
        threading.Thread(target=worker, daemon=True).start()
    print(f'ready on :{a.port}  (batch<={MAX_BATCH}, wait={BATCH_WAIT}s)', flush=True)
    ThreadingHTTPServer(('127.0.0.1', a.port), H).serve_forever()


if __name__ == '__main__':
    main()
