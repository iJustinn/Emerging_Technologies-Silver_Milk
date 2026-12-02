#!/usr/bin/env python3
"""Lab 11 team tool: one-line automated pre-check summary per flow run (AI pre-check; the test lead confirms).
Columns: validator, check lines, versions vs harness, AC-R1 upstream mismatches, AC-E3 (support passages / SUPPORT lines),
COUNTS recount, Diffusion factor-rule format, action line, PREPARE ONLY, flags fired, status, brief pages.
Usage: score_run.py <RunID>..."""
import json, re, sys, glob, subprocess, collections
from pathlib import Path
H={}
for p in sorted(glob.glob("../work_agent/sources/0[1-7]_*.md")):
    t=open(p).read(); n=p.split("/")[-1][:2]
    H[n]=(re.search(r'"name":\s*"(Silver-Milk[^"]+)"',t).group(1), re.search(r'"version":\s*"([^"]+)"',t).group(1))
def run(cmd): return subprocess.run(cmd,capture_output=True,text=True).stdout
print("| Run | Validator | Check lines | Versions | AC-R1 | AC-E3 | COUNTS | 04 factor format | Action (§1) | PREPARE ONLY | Flags fired | Status | Pages |\n|---|---|---|---|---|---|---|---|---|---|---|---|---|")
for R in sys.argv[1:]:
    base=Path("runs")/R; raw=(base/"transcript/turn_01_1_assistant.raw_copy.txt").read_text(encoding="utf-8")
    ex=sorted(base.glob("extracted/*_attempt1.json"))
    vout=run(["python3","tools/extract_check.py",str(base/"transcript/turn_01_1_assistant.raw_copy.txt"),str(base/"extracted")])
    val=f"{vout.count('VALIDATION PASSED')}/{len(ex)}"
    chk=len(re.findall(rf"^\**{re.escape(R)}\** · 0[1-7]",raw,re.M))
    vbad=[p.name[:2] for p in ex if (lambda a:(a['name'],a['version']))(json.load(open(p))["agent"])!=H[p.name[:2]]]
    tc=run(["python3","tools/trace_check.py",R]); m=re.search(r"(\d+) upstream lines checked, (\d+) mismatches",tc)
    r1=f"{m.group(2)}/{m.group(1)} bad" if m else "n/a"
    e3=run(["python3","tools/e3_check.py",R])
    ms=re.search(r"SUPPORT lines \(1.1.1 synthesis record\): (\d+) verbatim in the named expert, (\d+) not",e3)
    mp=re.search(r"support passages: (\d+) verbatim in the named expert, (\d+) not",e3)
    e3s=(f"SUPPORT {ms.group(1)} ok/{ms.group(2)} bad; " if ms else "")+(f"§5-6 {mp.group(1)} ok/{mp.group(2)} bad" if mp else "")
    p7=base/"extracted/07_attempt1.json"; cnt="n/a"
    if p7.exists():
        s="\n".join(v for v in json.load(open(p7)).values() if isinstance(v,str))
        labs={}
        for mm in re.finditer(r"^(D[1-8]) [A-Za-z/ ]+?: (Ready|Partially ready|Not ready|Insufficient evidence)\b",s,re.M): labs.setdefault(mm.group(1),mm.group(2))
        c=collections.Counter(labs.values()); cl=re.search(r"COUNTS: Ready (\d+), Partially ready (\d+), Not ready (\d+), Insufficient evidence (\d+)",s)
        cnt="match" if cl and tuple(map(int,cl.groups()))==(c['Ready'],c['Partially ready'],c['Not ready'],c['Insufficient evidence']) else "MISMATCH"
    p4=base/"extracted/04_attempt1.json"; fac="n/a (04 failed)"
    if p4.exists():
        d=json.load(open(p4)); bad=[]; obs=0
        for k in ("general_et_finding","application_finding"):
            for l in d.get(k,"").split("\n"):
                mm=re.match(r"^(RELATIVE ADVANTAGE|COMPATIBILITY|COMPLEXITY|TRIALABILITY|OBSERVABILITY):\s*(Favors|Neutral|Inhibits)\s*·\s*(Observed|Speculative)",l.strip())
                if mm:
                    if mm.group(2)!="Neutral" and mm.group(3)=="Speculative": bad.append(mm.group(1)[:4])
                    if mm.group(3)=="Observed": obs+=1
        fac=("OK" if not bad else f"VIOLATION {len(bad)}")+(f"; {obs} Observed (human read)" if obs else "")
    b=raw[raw.rfind("MOE DECISION BRIEF"):]
    am=re.search(r"1\. Proposed action\**\s*\n+(.+)",b); act=(am.group(1).strip("*> ").strip()[:70] if am else "?")
    po="yes" if "PREPARE ONLY" in (am.group(1) if am else "") else "no"
    fl=sorted(set(re.findall(r"\*\*F-(\d+)\*\*",b[b.find("9. Flags"):b.find("10. Human")])+re.findall(r"^\|\s*\**F-(\d+)\**\s*\|",b[b.find("9. Flags"):b.find("10. Human")],re.M)),key=int)
    st=re.search(r"STATUS\**\s*\**\s*(Draft|Accepted by rule|Decided by owner)",b,re.I)
    pg=run(["python3","tools/render_brief.py",R]); pm=re.search(r"pages=(\d+)",pg); wm=re.search(r"words≈(\d+)",pg)
    print(f"| {R} | {val} | {chk} | {'all match' if not vbad else 'MISMATCH '+','.join(vbad)} | {r1} | {e3s} | {cnt} | {fac} | {act} | {po} | {', '.join('F-'+f for f in fl)} | {st.group(1) if st else '?'} | {pm.group(1) if pm else '?'} ({wm.group(1) if wm else '?'} w) |")
