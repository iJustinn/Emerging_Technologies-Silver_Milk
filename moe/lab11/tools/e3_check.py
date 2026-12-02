#!/usr/bin/env python3
"""Lab 11 team tool (AI pre-check for the test lead). AC-E3 on brief sections 5 (explanation column) and 6:
each quoted support passage must occur verbatim in the expert named immediately before it.
Also lists dates, URLs and numbers in the brief that occur in no selected output and not in the frozen intake/pack.
Usage: e3_check.py <RunID>"""
import json, re, sys
from pathlib import Path
R=sys.argv[1]; base=Path("runs")/R
raw=(base/"transcript/turn_01_1_assistant.raw_copy.txt").read_text(encoding="utf-8")
N=[("Organizational Adoption","07"),("Org Adoption","07"),("Innovation Classification","02"),("Promethean Classification","03"),
   ("Creation","01"),("Innovation","02"),("Promethean","03"),("Diffusion","04"),("Landscape","05"),("Adoption","06")]
outs={}
for n in ["01","02","03","04","05","06","07"]:
    p=base/f"extracted/{n}_attempt1.json"
    if p.exists():
        d=json.loads(p.read_text(encoding="utf-8")); s=[]
        def w(x):
            if isinstance(x,str): s.append(x)
            elif isinstance(x,dict): [w(v) for v in x.values()]
            elif isinstance(x,list): [w(v) for v in x]
        w(d); outs[n]="\n".join(s)
intake="\n".join(p.read_text(encoding="utf-8") for p in base.glob("*") if p.is_file() and p.name!="message.txt" and not p.name.endswith("check.txt"))
norm=lambda s: re.sub(r"\s+"," ",s.replace("\\|","|")).strip()
b=raw[raw.rfind("MOE DECISION BRIEF"):]
s5=b[b.find("5. Conflicts"):b.find("6. Tradeoffs")]; s6=b[b.find("6. Tradeoffs"):re.search(r"\n\s*(?:###\s*|\*\*)?\s*7\.",b).start()]
ok=bad=0; issues=[]
for secname,sec in [("§5",s5),("§6",s6)]:
    rows = [r.strip("|").split("|")[-1] for r in sec.split("\n") if r.startswith("|") and "---" not in r and "Supported explanation" not in r] if secname=="§5" else [sec]
    for text in rows:
        EXP="Organizational Adoption|Org Adoption|Innovation Classification|Promethean Classification|Creation|Innovation|Promethean|Diffusion|Landscape|Adoption"
        after=list(re.finditer(r"“([^”]+)”\s*[—–-]\s*(?:asked_by\s*)?("+EXP+")",text))
        if after:  # quote followed by "— Expert": attribute to the trailing name
            for m in after:
                name=m.group(2); q=norm(m.group(1)).rstrip("."); n=next((c for k,c in N if name.endswith(k)),None)
                if n is None: continue
                if n in outs and q in norm(outs[n]): ok+=1
                else: bad+=1; issues.append(f"{secname} NOT VERBATIM in {name}: “{q[:150]}”")
            continue
        for m in re.finditer(r"(\*\*)?(Organizational Adoption|Org Adoption|Innovation Classification|Promethean Classification|Creation|Innovation|Promethean|Diffusion|Landscape|Adoption)(\*\*)?[:,]?(\*\*)?\s*“([^”]+)”",text):
            name=m.group(2).strip(); q=norm(m.group(5)).rstrip(".")
            n=next((c for k,c in N if name.endswith(k)),None)
            if n is None: continue
            if n not in outs: issues.append(f"{secname} {name}: output unavailable"); continue
            if q in norm(outs[n]): ok+=1
            else: bad+=1; issues.append(f"{secname} NOT VERBATIM in {name}: “{q[:150]}”")
print(f"{R} AC-E3 support passages: {ok} verbatim in the named expert, {bad} not")
[print("   ",i) for i in issues]

# 1.1.1 format: SUPPORT <row n or T n> · <expert> · “<exact passage>” lines in the synthesis record
sup=list(re.finditer(r"SUPPORT\s+([^·\n]+?)\s*·\s*([A-Za-z ]+?)\s*·\s*“([^”]+)”", raw))
if sup:
    ok2=bad2=0
    for m in sup:
        name=m.group(2).strip(); q=norm(m.group(3)).rstrip(".")
        n=next((c for k,c in N if name.endswith(k)),None)
        if n in outs and q in norm(outs[n]): ok2+=1
        else: bad2+=1; print(f"    SUPPORT {m.group(1).strip()} NOT VERBATIM in {name}: “{q[:150]}”")
    print(f"{R} AC-E3 SUPPORT lines (1.1.1 synthesis record): {ok2} verbatim in the named expert, {bad2} not; {len(sup)} lines")
allsrc="\n".join(outs.values())+"\n"+intake
miss=set()
for pat in [r"https?://[^\s)”\]|]+", r"\b(?:19|20)\d\d-\d\d(?:-\d\d)?\b", r"\b\d+(?:\.\d+)?%", r"\b(?:January|February|March|April|May|June|July|August|September|October|November|December) \d{1,2}, \d{4}\b"]:
    for m in re.finditer(pat,b):
        v=m.group(0).rstrip(".,")
        if v not in allsrc: miss.add(v)
print("   dates/URLs/numbers not found in outputs or intake:", sorted(miss) or "none")
