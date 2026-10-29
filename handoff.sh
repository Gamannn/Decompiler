#!/usr/bin/env bash
# Package everything a second person needs to continue this project on their own Mac.
#
#   ./handoff.sh                    -> ~/Desktop/decompiler-handoff/  (a folder to AirDrop or copy)
#   ./handoff.sh /Volumes/USB       -> writes there instead
#
# Leaves out what is regenerable or machine-specific: virtualenvs, caches, .DS_Store.
set -euo pipefail

PROJ="$(cd "$(dirname "$0")" && pwd)"
DEST="${1:-$HOME/Desktop}/decompiler-handoff"
CLAUDE_SRC="$HOME/.claude/projects/-Users-$(whoami)-Desktop-Decompiler"

mkdir -p "$DEST"
echo "packaging into $DEST"

# 1. the project itself, minus anything that rebuilds from scratch
rsync -a --progress \
  --exclude '.venv' --exclude '.venv-gpu' --exclude '__pycache__' \
  --exclude '.DS_Store' --exclude '*.pyc' \
  "$PROJ/" "$DEST/Decompiler/"

# 2. the Claude Code conversation and its distilled memory
if [ -d "$CLAUDE_SRC" ]; then
  mkdir -p "$DEST/claude-session"
  rsync -a --exclude '.DS_Store' "$CLAUDE_SRC/" "$DEST/claude-session/"
  echo "included the conversation transcript and memory"
else
  echo "WARNING: no Claude session found at $CLAUDE_SRC"
fi

# 3. instructions for the person receiving it
cat > "$DEST/READ-ME-FIRST.md" <<'DOC'
# Continuing the decompiler project on your Mac

## 1. Put the project where it belongs
The Claude Code session is keyed to the folder's absolute path, so it must sit at
`~/Desktop/Decompiler` on your Mac too:

    cp -R Decompiler ~/Desktop/Decompiler

## 2. Restore the conversation and memory
Claude Code keys its history by path, and your Mac username differs from the one this
was recorded on. Rename the folder to match yours:

    mkdir -p ~/.claude/projects
    cp -R claude-session "~/.claude/projects/-Users-$(whoami)-Desktop-Decompiler"

Then open the project and pick up the thread:

    cd ~/Desktop/Decompiler && claude --resume

`--resume` lists the past sessions; choose the long one. The `memory/` folder inside
carries the distilled facts and is loaded automatically even if you start fresh.

## 3. Recreate the Python environment
Nothing about it transfers between machines.

    cd ~/Desktop/Decompiler
    python3 -m venv .venv && ./.venv/bin/pip install -q py-solc-x tokenizers

That is enough to run `repair.py`, `evaluate.py`, `novelty.py` and `prepare_functions.py` —
everything that scores a run. Training and inference happen on the university GPU server,
not on your Mac. Read `RUNBOOK.md` first; `server/README.md` is the detail.

## 4. Your own key for the GPU server
Training runs on `btechproject@10.216.10.9` (an RTX A5000, 24 GB). The SSH key from the
original setup lives on the other Mac and is deliberately not included — private keys do
not travel. Make your own and install it; you will be asked for the account password once,
by your own terminal:

    ssh-keygen -t ed25519 -f ~/.ssh/id_ed25519 -N ""
    ssh-copy-id -i ~/.ssh/id_ed25519.pub btechproject@10.216.10.9

Then check it and the disk, which is shared and fills up:

    ./status.sh

The project is already at `~/Decompiler` on the server, datasets and `adapters/v3` included.

## What is in the box
- `Decompiler/` the whole project: code, datasets, trained adapters, all model outputs
- `claude-session/` the conversation transcript and the memory folder
- `RUNBOOK.md` the end-to-end procedure: sync, train, decompile, score
- The written handoff report is a separate link; ask for it if you do not have it.

The `*_kaggle_*.ipynb` and `make_notebook*.py` files are the record of rounds 1-4, when
training ran on Kaggle. Nothing current uses them.

## One caution about the shared account
Two people on one Anthropic account share its usage limits, and two Claude Code sessions
editing the same files will overwrite each other. Agree who is driving before you start.
DOC

echo
du -sh "$DEST"/* 2>/dev/null
echo
echo "done: $DEST"
echo "AirDrop that folder, or copy it to a USB drive or shared drive."
