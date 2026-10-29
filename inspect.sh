#!/usr/bin/env bash
# Look at one contract: the original, what each arm of the ensemble produced,
# and whether each compiles.
#
#   bash inspect.sh b04_contract_105          # summary + which arm the union picks
#   bash inspect.sh b04_contract_105 --diff   # side-by-side against the original
#   bash inspect.sh b04_contract_105 --ours   # print our Solidity
#   bash inspect.sh b04_contract_105 --orig   # print the original
#   bash inspect.sh --list-failures           # contracts the union still fails on
#
# Originals: giga300/dataset/<id>/{source.sol,bytecode.txt,gigahorse.tac}
# Ours:      outputs/giga300_v{6,8}_fix9a_llm/<id>/source.sol

cd "$(dirname "$0")" || exit 1
V6=outputs/giga300_v6_fix9a_llm
V8=outputs/giga300_v8_fix9a_llm
ORIGD=giga300/dataset
PY=.venv/bin/python

compiles() {   # path -> prints "yes (N functions)" / "no: <first error>"
  [ -f "$1" ] || { echo "missing"; return; }
  "$PY" - "$1" <<'EOF'
import sys, re
sys.path.insert(0, '.')
import evaluate as E
src = open(sys.argv[1]).read()
ok, _abi, err = E.compile_src(src, E.pick_solc(src))
n = len(re.findall(r'\bfunction\s+\w+', src))
print(f"yes ({n} functions)" if ok and n else
      ("yes but EMPTY SHELL - counts as a failure" if ok else f"no: {err.splitlines()[0][:90] if err else '?'}"))
EOF
}

if [ "$1" = "--list-failures" ]; then
  "$PY" - <<'EOF'
import sys, re
from pathlib import Path
sys.path.insert(0, '.')
import evaluate as E
def good(p):
    if not p.is_file(): return False
    s = p.read_text()
    return E.compile_src(s, E.pick_solc(s))[0] and bool(re.search(r'\bfunction\s+\w+', s))
v6, v8 = Path("outputs/giga300_v6_fix9a_llm"), Path("outputs/giga300_v8_fix9a_llm")
ids = sorted(d.name for d in v6.iterdir() if d.is_dir())
bad = [c for c in ids if not good(v6/c/"source.sol") and not good(v8/c/"source.sol")]
print(f"{len(bad)} of {len(ids)} fail under BOTH arms:\n")
for c in bad: print("  ", c)
EOF
  exit 0
fi

ID="$1"; MODE="${2:-}"
[ -z "$ID" ] && { sed -n '2,12p' "$0"; exit 1; }
ORIG="$ORIGD/$ID/source.sol"
[ -f "$ORIG" ] || { echo "no such contract: $ID"; exit 1; }

case "$MODE" in
  --orig) cat "$ORIG"; exit 0 ;;
  --ours) for d in "$V6" "$V8"; do [ -f "$d/$ID/source.sol" ] && { echo "===== $d"; cat "$d/$ID/source.sol"; }; done; exit 0 ;;
  --diff)
    command -v diff >/dev/null || { echo "diff not found"; exit 1; }
    echo "left = original, right = round 6 output"
    diff -y --width=200 "$ORIG" "$V6/$ID/source.sol" | head -120
    exit 0 ;;
esac

echo "contract : $ID"
echo "original : $ORIG  ($(wc -l < "$ORIG" | tr -d ' ') lines)"
echo "bytecode : $ORIGD/$ID/bytecode.txt"
echo "TAC      : $ORIGD/$ID/gigahorse.tac  ($(wc -l < "$ORIGD/$ID/gigahorse.tac" 2>/dev/null | tr -d ' ') lines)"
echo
for d in "$V6" "$V8"; do
  f="$d/$ID/source.sol"
  printf "%-36s %s lines | compiles: %s\n" "$d" \
    "$( [ -f "$f" ] && wc -l < "$f" | tr -d ' ' || echo '-')" "$(compiles "$f")"
done
echo
echo "(--diff for side-by-side, --ours / --orig to print, --list-failures for the hard cases)"
