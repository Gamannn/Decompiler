# data_fn — function-level SFT pairs (built by prepare_functions.py)

train.jsonl / val.jsonl : one JSON record per line, TRL prompt/completion conversational format
  { "id": "<contract>::<signature>" | "<contract>::skeleton",
    "kind": "function" | "skeleton",
    "prompt":     [ {role: system, ...}, {role: user, content: <header + skeleton + fn TAC (+ helpers)>} ],
    "completion": [ {role: assistant, content: "```solidity\n...\n```"} ] }

Split is by contract: 616 train / 68 val. Records longer than 8192 Gemma tokens were dropped.
val_contracts.json : ids of the held-out contracts (evaluation runs the full driver on these)
val_support.json   : per val contract, the main contract name and the library/interface units the
                     original source needed (SafeMath etc.) — used by the assembler, never shown to the model
report.json        : counts and token statistics of the last build
