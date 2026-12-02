#!/usr/bin/env python3
"""Lab 11 team tool (test lead aid, not part of the system).
AC-R1: every printed upstream line '- <agent> <ver>: <LABEL>: <source line>' must equal a full decoded line of the named selected output.
AC-E3: every curly-quoted passage in the brief/synthesis record (after the 07 output) must occur verbatim in the named expert's selected output
(or, if no expert is named nearby, in any selected output or the frozen intake).
Usage: trace_check.py <RunID>"""
import json, re, sys, glob
from pathlib import Path
rid = sys.argv[1]; base = Path("runs")/rid
raw = (base/"transcript/turn_01_1_assistant.raw_copy.txt").read_text(encoding="utf-8")
names = {"01":"Creation","02":"Innovation","03":"Promethean","04":"Diffusion","05":"Landscape","06":"Adoption","07":"Org Adoption"}
outs = {}
for n in names:
    p = base/f"extracted/{n}_attempt1.json"
    if p.exists():
        d = json.loads(p.read_text(encoding="utf-8"))
        lines = []
        def walk(x):
            if isinstance(x, str): lines.extend(x.split("\n"))
            elif isinstance(x, dict): [walk(v) for v in x.values()]
            elif isinstance(x, list): [walk(v) for v in x]
        walk(d); outs[n] = lines
full = {n: "\n".join(l) for n, l in outs.items()}
intake_files = [p for p in base.glob("*.json")] + [p for p in base.glob("*.txt") if p.name != "message.txt" and not p.name.endswith("check.txt")]
intake = "\n".join(p.read_text(encoding="utf-8") for p in intake_files)
def norm(s): return s.replace("\\|", "|").replace("’", "'").replace("‘","'").strip()
# AC-R1
print(f"# {rid}\n## AC-R1 upstream lines")
agent2n = {"Creation":"01","Innovation":"02","Promethean":"03","Diffusion":"04","Landscape":"05","Adoption":"06","Organizational Adoption":"07"}
r1_bad = r1_n = 0
for m in re.finditer(r"^>?\s*- (Silver-Milk Team ([A-Za-z ]+?) Agent)( [0-9.]+-team)?: (.+)$", raw, re.M):
    who = m.group(2).replace(" Classification",""); n = agent2n.get(who)
    rest = m.group(4)
    if rest.startswith("unavailable in this run"):
        print(f"  unavailable line: {m.group(1)}"); continue
    r1_n += 1
    lab, _, src = rest.partition(": ")
    ok = n in outs and any(norm(src) == norm(l) for l in outs[n])
    if not ok:
        r1_bad += 1; print(f"  MISMATCH {who}: {lab}: {src[:160]}")
print(f"  {r1_n} upstream lines checked, {r1_bad} mismatches")
# AC-E3
i07 = raw.find('"agent"', raw.find("## 07") if "## 07" in raw else raw.find("### 07"))
tail = raw[raw.find("\n#", raw.find("abstention_or_more_information_needed", max(i07,0))):]
print("## AC-E3 quoted passages after the 07 output")
cnt = bad = 0
for m in re.finditer(r"“([^”]{8,})”", tail):
    q = norm(m.group(1)).rstrip(".")
    ctx = tail[max(0, m.start()-200):m.start()]
    named = None
    for key, n in [("Org Adoption","07"),("Organizational Adoption","07"),("Adoption","06"),("Landscape","05"),("Diffusion","04"),("Promethean","03"),("Innovation","02"),("Creation","01")]:
        j = ctx.rfind(key)
        if j >= 0 and (named is None or j > named[1]): named = (n, j)
    hits = [n for n in full if q in norm(full[n])]
    in_intake = q in norm(intake)
    cnt += 1
    if not hits and not in_intake:
        bad += 1; print(f"  NOT FOUND (near {names.get(named[0]) if named else '-'}): “{q[:170]}”")
    elif named and named[0] not in hits and not in_intake:
        print(f"  FOUND ELSEWHERE (near {names[named[0]]}, in {[names[h] for h in hits]}): “{q[:120]}”")
print(f"  {cnt} quotes checked, {bad} not found verbatim in any selected output or the frozen intake")
