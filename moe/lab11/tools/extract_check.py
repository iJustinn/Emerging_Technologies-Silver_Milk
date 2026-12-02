#!/usr/bin/env python3
"""Lab 11 transcript re-check helper (team tool, not part of the MoE system).
Extracts each expert JSON from an archived work-agent reply (raw Copy output), writes it to
<run>/extracted/<prefix>_attempt<n>.json without changing any text, and runs the frozen
validator on it. The only repair: the Copy markdown escapes some characters (\\#, \\_, \\*, \\[ ...)
outside JSON strings; inside JSON we undo only backslash-escapes that are invalid JSON escapes,
and log the count. Usage: extract_check.py <raw_copy.txt> <out dir>
"""
import json, re, subprocess, sys
from pathlib import Path
raw = Path(sys.argv[1]).read_text(encoding="utf-8"); out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
root = Path(__file__).resolve().parents[3]
heads = [(m.start(), m.group(1), m.group(2)) for m in re.finditer(r"^#{2,3} (0[1-7])\b[^\n]*?[Aa]ttempt (\d+)", raw, re.M)]
dec = json.JSONDecoder()
VALID = set('"\\/bfnrtu')
def fix(s):
    n = 0; o = []; i = 0
    while i < len(s):
        if s[i] == "\\" and i + 1 < len(s) and s[i+1] not in VALID: o.append(s[i+1]); i += 2; n += 1; continue
        if s[i] == "\\" and i + 1 < len(s): o.append(s[i:i+2]); i += 2; continue
        o.append(s[i]); i += 1
    return "".join(o), n
for k, (pos, pre, att) in enumerate(heads):
    end = heads[k+1][0] if k + 1 < len(heads) else len(raw)
    seg = raw[pos:end]; j = seg.find("{")
    body = seg[j:]
    try: obj, _ = dec.raw_decode(body); rep = 0
    except json.JSONDecodeError:
        fixed, rep = fix(body)
        try: obj, _ = dec.raw_decode(fixed)
        except json.JSONDecodeError as e: print(f"{pre} attempt {att}: JSON PARSE FAIL ({e})"); continue
    p = out / f"{pre}_attempt{att}.json"; p.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    r = subprocess.run([sys.executable, str(root / "tools/validate_response.py"), str(p)], capture_output=True, text=True)
    print(f"{pre} attempt {att} | {obj.get('agent',{}).get('name')} {obj.get('agent',{}).get('version')} | repaired escapes={rep} | validator: {(r.stdout.strip() or r.stderr.strip()).splitlines()[-1] if (r.stdout.strip() or r.stderr.strip()) else '?'}")
