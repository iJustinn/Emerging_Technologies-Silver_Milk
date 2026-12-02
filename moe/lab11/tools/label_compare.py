#!/usr/bin/env python3
"""Lab 11 team tool: compare labeled lines (LABEL: value) of the same expert across two runs.
Value = text before the first ' — ', ' – ', '. ', ' | ' or ';' outside parentheses (00_moe_rules extraction rule), case-insensitive.
Usage: label_compare.py <runA> <runB> [prefixes...]"""
import json, re, sys
from pathlib import Path
def head(v):
    depth = 0; out = ""
    i = 0
    while i < len(v):
        c = v[i]
        if c == "(": depth += 1
        if c == ")": depth -= 1
        if depth == 0 and (v.startswith(" — ", i) or v.startswith(" – ", i) or v.startswith(". ", i) or v.startswith(" | ", i) or c == ";"): break
        out += c; i += 1
    return out.strip().rstrip(".").lower()
def labels(p):
    d = json.loads(Path(p).read_text()); res = {}
    for k, v in d.items():
        if not isinstance(v, str): continue
        for line in v.split("\n"):
            m = re.match(r"^([A-Z][A-Z0-9 /&\-\[\]]{2,60}):\s*(.+)$", line.strip())
            if m: res.setdefault(m.group(1).strip(), (head(m.group(2)), k, m.group(2)[:140]))
    return res
a, b = sys.argv[1], sys.argv[2]; pre = sys.argv[3:] or ["02","03","04","05"]
for p in pre:
    A = labels(f"runs/{a}/extracted/{p}_attempt1.json"); B = labels(f"runs/{b}/extracted/{p}_attempt1.json")
    keys = [k for k in A if k in B]; diff = [k for k in keys if A[k][0] != B[k][0]]
    print(f"## {p}: {len(keys)} shared labels, {len(diff)} differ; only in {a}: {sorted(set(A)-set(B))}; only in {b}: {sorted(set(B)-set(A))}")
    for k in keys:
        mark = "DIFF" if k in diff else "same"
        print(f"  {mark} | {k} | {a}: {A[k][2]} | {b}: {B[k][2]}" if k in diff else f"  same | {k} | {A[k][0][:70]}")
