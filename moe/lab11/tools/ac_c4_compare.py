#!/usr/bin/env python3
"""Lab 11 team tool (AI pre-check for the test lead): AC-C4 routed and pack-bound labels across two runs.
Labels are keyed by (field, LABEL, occurrence#), so repeated labels in different blocks are compared separately.
Value = text before the first explanation dash / period-space / spaced bar outside parentheses, case-insensitive (00 rules).
Usage: ac_c4_compare.py <runA> <runB>  -> markdown table on stdout"""
import json, re, sys
def head(v):
    depth=0; out=""; i=0
    while i < len(v):
        c=v[i]
        if c=="(": depth+=1
        if c==")": depth-=1
        if depth==0 and (v.startswith(" — ",i) or v.startswith(" – ",i) or v.startswith(". ",i) or v.startswith(" | ",i) or c==";"): break
        out+=c; i+=1
    return out.strip().rstrip(".").lower()
def labels(p):
    d=json.load(open(p)); res={}; seen={}
    for k,v in d.items():
        if not isinstance(v,str): continue
        for line in v.split("\n"):
            m=re.match(r"^([A-Z][A-Z0-9 /&\-]{2,60}):\s*(.*)$", line.strip())
            if m:
                lab=m.group(1).strip(); seen[(k,lab)]=seen.get((k,lab),0)+1
                res[(k,lab,seen[(k,lab)])]=(head(m.group(2)), m.group(2))
    return res
SPEC={"02":{"ENTREPRENEURSHIP":"pack-bound"},
"03":{"SIGNIFICANCE CLASS":"routed + pack-bound","WEIGHT OF BROAD SIGNIFICANCE ON THIS DECISION":"routed","WEIGHT":"routed"},
"04":{"TECHNOLOGY STAGE":"pack-bound","APPLICATION STAGE":"routed + pack-bound","PEER GROUP STAGE":"pack-bound","STAGE BASIS":"routed (application block) / pack-bound basis",
      "RELATIVE ADVANTAGE":"pack-bound","COMPATIBILITY":"pack-bound","COMPLEXITY":"pack-bound","TRIALABILITY":"pack-bound","OBSERVABILITY":"pack-bound",
      "MESSAGING SHIFT":"pack-bound (accel/inhib)","MAIN INHIBITOR":"pack-bound (accel/inhib)","STANDARDS":"pack-bound (accel/inhib)","COMPLEMENTARY ASSETS":"pack-bound (accel/inhib)","NETWORK-EFFECT DEPENDENCY":"pack-bound (accel/inhib)","CHANGE AGENTS":"pack-bound (accel/inhib)","CRITICAL MASS":"pack-bound (accel/inhib)","STRONGEST SIGNAL":"pack-bound (accel/inhib, free text)","TIMING IMPLICATION":"routed (TIMING alias)","TIMING":"routed"},
"05":{"CONDITION STATUS":"routed","MOVEMENT":"routed","STANCE":"routed","EXECUTION GATES":"routed (free text)"}}
FREE={"STAGE BASIS","EXECUTION GATES","STRONGEST SIGNAL","CHANGE AGENTS"}
a,b=sys.argv[1],sys.argv[2]
print(f"| Expert | Field | Label (occurrence) | Why compared | {a} value | {b} value | Result |\n|---|---|---|---|---|---|---|")
for n,labs in SPEC.items():
    A=labels(f"runs/{a}/extracted/{n}_attempt1.json"); B=labels(f"runs/{b}/extracted/{n}_attempt1.json")
    keys=sorted({k for k in list(A)+list(B) if k[1] in labs}, key=lambda k:(k[0],k[1],k[2]))
    for k in keys:
        va=A.get(k,("(absent)","(absent)")); vb=B.get(k,("(absent)","(absent)"))
        if k[1] in ("TIMING","TIMING IMPLICATION") and ("(absent)" in (va[0],vb[0])):
            res="alias only (TIMING / TIMING IMPLICATION)"
        elif k[1] in FREE: res="same" if va[0]==vb[0] else "wording differs (free text)"
        else: res="same" if va[0]==vb[0] else "**DIFF**"
        print(f"| {n} | {k[0]} | {k[1]} ({k[2]}) | {labs[k[1]]} | {va[1][:95]} | {vb[1][:95]} | {res} |")
