#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build a REAL (non-synthetic) Solidity vulnerability dataset from public
ground-truth sources (no Etherscan -- it has no vulnerability labels):

  - SmartBugs-curated : 143 real contracts, line-level labels (vulnerabilities.json)
                        -> function containing each labelled line = vulnerable
  - SWC Registry      : canonical samples under "## Samples" in entries/docs/SWC-*.md
                        -> plain samples = vulnerable,
                           *_fixed / *_ok / *not_vulnerable / *false_positive /
                           *infeasible samples = safe ("already-patched negatives")
  - OpenZeppelin      : audited library functions = safe (vuln_type "none")
                        master (0.8.x) + v2.5.1 (0.5.x: SafeMath, PullPayment,
                        Escrow, TokenTimelock... closer in style to SmartBugs' 0.4.x)

Every record:  {id, label, vuln_type, source_category, source, code, meta}

Usage:
    git clone --depth 1 https://github.com/smartbugs/smartbugs-curated            sources/smartbugs-curated
    git clone --depth 1 https://github.com/SmartContractSecurity/SWC-registry     sources/SWC-registry
    git clone --depth 1 https://github.com/OpenZeppelin/openzeppelin-contracts    sources/openzeppelin-contracts
    git clone --depth 1 --branch v2.5.1 https://github.com/OpenZeppelin/openzeppelin-contracts sources/openzeppelin-contracts-v2
    python3 build_real.py [--keep-comments]
"""
import os, re, sys, json, random, hashlib
from collections import Counter, OrderedDict, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "sources")
OUT = os.path.join(HERE, "out")
os.makedirs(OUT, exist_ok=True)

# Comments are stripped by default: SmartBugs comments leak hints ("// <yes> <report>",
# "@vulnerable_at_lines", "// this is vulnerable") and OZ's heavy NatSpec would let the
# model learn "has docs => safe". Decompiled inference input has no comments either.
KEEP_COMMENTS = "--keep-comments" in sys.argv

# SmartBugs category -> project vuln_type (original kept in source_category)
CAT_MAP = {
    "access_control": "access_control",
    "arithmetic": "integer_overflow",
    "reentrancy": "reentrancy",
    "denial_of_service": "denial_of_service",
    "front_running": "front_running",
    "time_manipulation": "timestamp_dependence",
    "unchecked_low_level_calls": "unchecked_call",
    "bad_randomness": "bad_randomness",
    "short_addresses": "other",
    "other": "other",
}

# SWC id -> project vuln_type (titles from swcregistry.io)
SWC_MAP = {
    "100": "access_control",        # Function Default Visibility
    "101": "integer_overflow",      # Integer Overflow and Underflow
    "102": "other",                 # Outdated Compiler Version
    "103": "other",                 # Floating Pragma
    "104": "unchecked_call",        # Unchecked Call Return Value
    "105": "access_control",        # Unprotected Ether Withdrawal
    "106": "access_control",        # Unprotected SELFDESTRUCT
    "107": "reentrancy",            # Reentrancy
    "108": "access_control",        # State Variable Default Visibility
    "109": "other",                 # Uninitialized Storage Pointer
    "110": "other",                 # Assert Violation
    "111": "other",                 # Use of Deprecated Solidity Functions
    "112": "delegatecall",          # Delegatecall to Untrusted Callee
    "113": "denial_of_service",     # DoS with Failed Call
    "114": "front_running",         # Transaction Order Dependence
    "115": "access_control",        # Authorization through tx.origin
    "116": "timestamp_dependence",  # Block values as a proxy for time
    "117": "other",                 # Signature Malleability
    "118": "access_control",        # Incorrect Constructor Name
    "119": "other",                 # Shadowing State Variables
    "120": "bad_randomness",        # Weak Sources of Randomness
    "123": "other",                 # Requirement Violation
    "124": "access_control",        # Write to Arbitrary Storage Location
    "125": "other",                 # Incorrect Inheritance Order
    "126": "denial_of_service",     # Insufficient Gas Griefing
    "127": "other",                 # Arbitrary Jump with Function Type Variable
    "128": "denial_of_service",     # DoS With Block Gas Limit
    "129": "other",                 # Typographical Error
    "130": "other",                 # Right-To-Left-Override character
    "131": "other",                 # Presence of unused variables
    "132": "other",                 # Unexpected Ether balance
    "133": "other",                 # Hash Collisions With Variable Length Args
    "134": "other",                 # Message call with hardcoded gas amount
    "135": "other",                 # Code With No Effects
    "136": "other",                 # Unencrypted Private Data On-Chain
}
SWC_SAFE_NAME = re.compile(r'(_fixed(_\d+)?|_ok|not_vulnerable|false_positive|_infeasible)\.sol$', re.I)

# OpenZeppelin files to harvest (relative to <repo>/contracts)
OZ_SETS = {
    "openzeppelin-contracts": [
        "access/Ownable.sol", "access/Ownable2Step.sol", "access/AccessControl.sol",
        "token/ERC20/ERC20.sol", "token/ERC20/utils/SafeERC20.sol",
        "token/ERC20/extensions/ERC20Burnable.sol", "token/ERC20/extensions/ERC20Pausable.sol",
        "token/ERC20/extensions/ERC20Capped.sol", "token/ERC20/extensions/ERC20Votes.sol",
        "token/ERC20/extensions/ERC4626.sol",
        "token/ERC721/ERC721.sol", "token/ERC1155/ERC1155.sol",
        "utils/Address.sol", "utils/ReentrancyGuard.sol", "utils/Pausable.sol", "utils/Nonces.sol",
        "utils/Create2.sol", "utils/math/SafeCast.sol", "utils/math/Math.sol",
        "utils/math/SignedMath.sol", "utils/cryptography/ECDSA.sol",
        "utils/cryptography/MerkleProof.sol",
        "finance/VestingWallet.sol", "governance/TimelockController.sol",
        "proxy/utils/Initializable.sol",
    ],
    "openzeppelin-contracts-v2": [
        "math/SafeMath.sol", "math/Math.sol", "drafts/SignedSafeMath.sol",
        "ownership/Ownable.sol", "ownership/Secondary.sol", "access/Roles.sol",
        "access/roles/MinterRole.sol", "access/roles/PauserRole.sol",
        "access/roles/WhitelistAdminRole.sol", "access/roles/WhitelistedRole.sol",
        "lifecycle/Pausable.sol", "utils/ReentrancyGuard.sol", "utils/Address.sol",
        "utils/SafeCast.sol", "utils/Arrays.sol", "drafts/Counters.sol",
        "token/ERC20/ERC20.sol", "token/ERC20/SafeERC20.sol", "token/ERC20/ERC20Burnable.sol",
        "token/ERC20/ERC20Capped.sol", "token/ERC20/ERC20Mintable.sol",
        "token/ERC20/ERC20Pausable.sol", "token/ERC20/TokenTimelock.sol",
        "token/ERC721/ERC721.sol", "token/ERC721/ERC721Enumerable.sol",
        "payment/PullPayment.sol", "payment/PaymentSplitter.sol",
        "payment/escrow/Escrow.sol", "payment/escrow/ConditionalEscrow.sol",
        "payment/escrow/RefundEscrow.sol",
        "crowdsale/Crowdsale.sol", "crowdsale/validation/TimedCrowdsale.sol",
        "crowdsale/validation/CappedCrowdsale.sol", "crowdsale/distribution/RefundableCrowdsale.sol",
        "crowdsale/distribution/FinalizableCrowdsale.sol", "drafts/TokenVesting.sol",
        "cryptography/ECDSA.sol", "cryptography/MerkleProof.sol",
    ],
}

# ---------------------------------------------------------------- lexing helpers
def blank_comments(src, blank_strings=False):
    """Replace comment (and optionally string-literal) characters with spaces,
    preserving newlines so line numbers stay valid."""
    out = []; i = 0; n = len(src)
    while i < n:
        c = src[i]; nx = src[i+1] if i + 1 < n else ""
        if c == "/" and nx == "/":
            while i < n and src[i] != "\n":
                out.append(" "); i += 1
        elif c == "/" and nx == "*":
            out.append("  "); i += 2
            while i < n and not (src[i] == "*" and i + 1 < n and src[i+1] == "/"):
                out.append("\n" if src[i] == "\n" else " "); i += 1
            out.append("  "); i += 2
        elif c in "\"'":
            q = c; out.append(c); i += 1
            while i < n and src[i] != q and src[i] != "\n":
                if src[i] == "\\" and i + 1 < n:
                    out.append("  " if blank_strings else src[i:i+2]); i += 2; continue
                out.append(" " if blank_strings else src[i]); i += 1
            if i < n:
                out.append(src[i]); i += 1
        else:
            out.append(c); i += 1
    return "".join(out)

DECL = re.compile(r'^\s*(function\b|constructor\s*\(|modifier\b|fallback\s*\(|receive\s*\()')

def extract_functions(src):
    """Return [(start_line1, end_line1)] for every function-like block with a body."""
    scan = blank_comments(src, blank_strings=True).split("\n")
    n = len(scan); funcs = []; i = 0
    while i < n:
        if DECL.match(scan[i]):
            depth = 0; seen = False; j = i; abstract = False
            while j < n:
                for ch in scan[j]:
                    if ch == "{": depth += 1; seen = True
                    elif ch == "}": depth -= 1
                    elif ch == ";" and not seen: abstract = True; break
                if abstract or (seen and depth <= 0):
                    break
                j += 1
            if not abstract and seen and j < n:
                funcs.append((i + 1, j + 1)); i = j + 1; continue
        i += 1
    return funcs

ANNOT = re.compile(r'//\s*<(yes|no)>.*$|@vulnerable_at_lines.*$', re.I)

def clean(code):
    """Strip SmartBugs annotations (always) and all comments (default), tidy blank lines."""
    if KEEP_COMMENTS:
        lines = [ANNOT.sub("", l).rstrip() for l in code.split("\n")]
    else:
        lines = [l.rstrip() for l in blank_comments(code).split("\n")]
    out = []
    for l in lines:
        if l.strip() == "" and (not out or out[-1].strip() == ""):
            continue
        out.append(l)
    # dedent
    body = [l for l in out if l.strip()]
    ind = min((len(l) - len(l.lstrip()) for l in body), default=0)
    return "\n".join(l[ind:] for l in out).strip()

def get_lines(text, s, e):
    return "\n".join(text.split("\n")[s-1:e])

def pragma_of(src):
    m = re.search(r'pragma\s+solidity\s+([^;]+);', src)
    return m.group(1).strip() if m else None

def norm(code):
    return re.sub(r'\s+', ' ', code).strip()

records = []
def add(code, vuln_type, orig_cat, label, source, meta):
    code = clean(code)
    if len(code) < 25:
        return
    records.append(OrderedDict([
        ("id", None),
        ("label", label),               # "vulnerable" | "safe"
        ("vuln_type", vuln_type),       # project class, "none" for safe
        ("source_category", orig_cat),  # original label in the source
        ("source", source),
        ("code", code),
        ("meta", meta),
    ]))

# ================================================================ 1) SmartBugs-curated
sb_root = os.path.join(SRC, "smartbugs-curated")
vulns = json.load(open(os.path.join(sb_root, "vulnerabilities.json")))
sb_func = sb_win = 0
for entry in vulns:
    path = os.path.join(sb_root, entry["path"])
    if not os.path.exists(path):
        continue
    src = open(path, errors="ignore").read()
    funcs = extract_functions(src)
    # group all labelled lines by the function containing them
    by_func = OrderedDict()     # (s,e) -> list[(line, category)]
    windows = []
    for v in entry.get("vulnerabilities", []):
        cat = v.get("category", "other")
        for ln in v.get("lines", []):
            f = next(((s, e) for (s, e) in funcs if s <= ln <= e), None)
            if f: by_func.setdefault(f, []).append((ln, cat))
            else: windows.append((ln, cat))
    for (s, e), hits in by_func.items():
        cats = [c for _, c in hits]
        main = Counter(cats).most_common(1)[0][0]
        add(get_lines(src, s, e), CAT_MAP.get(main, "other"), main, "vulnerable",
            "smartbugs-curated",
            {"contract": entry["name"], "file": entry["path"], "pragma": entry.get("pragma"),
             "granularity": "function", "lines": [s, e],
             "vuln_lines": sorted({l for l, _ in hits}),
             "all_categories": sorted(set(cats)), "origin": entry.get("source")})
        sb_func += 1
    for ln, cat in windows:   # labelled line is a state var / contract-level statement
        lo, hi = max(1, ln - 3), ln + 3
        add(get_lines(src, lo, hi), CAT_MAP.get(cat, "other"), cat, "vulnerable",
            "smartbugs-curated",
            {"contract": entry["name"], "file": entry["path"], "pragma": entry.get("pragma"),
             "granularity": "line_window", "lines": [lo, hi], "vuln_lines": [ln],
             "all_categories": [cat], "origin": entry.get("source")})
        sb_win += 1
print(f"SmartBugs : {sb_func} function-level + {sb_win} line-window vulnerable examples")

# ================================================================ 2) SWC Registry
swc_dir = os.path.join(SRC, "SWC-registry", "entries", "docs")
swc_v = swc_s = 0
SAMPLE = re.compile(r'^###\s+(\S+)\s*\n+```(?:solidity)?[^\n]*\n(.*?)```', re.M | re.S)
for fn in sorted(os.listdir(swc_dir)):
    m = re.match(r'SWC-(\d+)\.md$', fn)
    if not m:
        continue
    sid = m.group(1)
    md = open(os.path.join(swc_dir, fn), errors="ignore").read()
    if "## Samples" not in md:
        continue
    body = md.split("## Samples", 1)[1]
    for name, block in SAMPLE.findall(body):
        if "function" not in block and "contract" not in block:
            continue
        safe = bool(SWC_SAFE_NAME.search(name))
        add(block, "none" if safe else SWC_MAP.get(sid, "other"), f"SWC-{sid}",
            "safe" if safe else "vulnerable", "swc-registry",
            {"swc": f"SWC-{sid}", "sample": name, "file": fn, "pragma": pragma_of(block),
             "granularity": "contract",
             **({"patched_from": SWC_MAP.get(sid, "other")} if safe else {})})
        swc_s += safe; swc_v += (not safe)
print(f"SWC       : {swc_v} vulnerable + {swc_s} fixed/safe sample contracts")

# ================================================================ 3) OpenZeppelin
oz_n = Counter()
for repo, files in OZ_SETS.items():
    base = os.path.join(SRC, repo, "contracts")
    if not os.path.isdir(base):
        print(f"  [warn] {repo} not cloned, skipping"); continue
    for rel in files:
        p = os.path.join(base, rel)
        if not os.path.exists(p):
            print(f"  [warn] missing {repo}/{rel}"); continue
        src = open(p, errors="ignore").read()
        for s, e in extract_functions(src):
            add(get_lines(src, s, e), "none", "clean_audited", "safe", repo,
                {"file": rel, "pragma": pragma_of(src), "granularity": "function",
                 "lines": [s, e]})
            oz_n[repo] += 1
print(f"OpenZeppelin: {dict(oz_n)} safe functions (pre-dedup)")

# ================================================================ dedup + write
# dedup on whitespace-normalised code; if the same code carries conflicting labels,
# keep the vulnerable one (a real label beats "comes from an audited library").
best = OrderedDict(); conflicts = 0
for r in records:
    k = norm(r["code"])
    if k in best:
        if best[k]["label"] != r["label"]:
            conflicts += 1
            if r["label"] == "vulnerable":
                best[k] = r
        continue
    best[k] = r
uniq = list(best.values())
random.Random(11).shuffle(uniq)
for i, r in enumerate(uniq):
    r["id"] = f"real_{i:05d}"
    r["meta"]["sha1"] = hashlib.sha1(norm(r["code"]).encode()).hexdigest()[:12]

out_path = os.path.join(OUT, "real_vuln_dataset.jsonl")
with open(out_path, "w") as f:
    for r in uniq:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

nv = sum(r["label"] == "vulnerable" for r in uniq)
ns = len(uniq) - nv
stats = {
    "total": len(uniq), "vulnerable": nv, "safe": ns,
    "safe_pct": round(100 * ns / max(1, len(uniq)), 1),
    "duplicates_removed": len(records) - len(uniq), "label_conflicts": conflicts,
    "vulnerable_by_type": dict(sorted(Counter(r["vuln_type"] for r in uniq if r["label"] == "vulnerable").items(), key=lambda x: -x[1])),
    "by_source_label": {f"{s}/{l}": c for (s, l), c in sorted(Counter((r["source"], r["label"]) for r in uniq).items())},
    "by_granularity": dict(Counter(r["meta"].get("granularity") for r in uniq)),
    "comments_stripped": not KEEP_COMMENTS,
}
json.dump(stats, open(os.path.join(OUT, "stats.json"), "w"), indent=2)

print("\n===== REAL DATASET =====")
print(f"records before dedup: {len(records)}   duplicates removed: {stats['duplicates_removed']}   label conflicts: {conflicts}")
print(f"TOTAL {len(uniq)}   vulnerable: {nv}   safe: {ns}   ({stats['safe_pct']}% safe)")
print("vulnerable by vuln_type:")
for k, v in stats["vulnerable_by_type"].items():
    print(f"   {k:22s} {v}")
print("by source/label:")
for k, v in stats["by_source_label"].items():
    print(f"   {k:40s} {v}")
print("by granularity:", stats["by_granularity"])
print("wrote", out_path)
