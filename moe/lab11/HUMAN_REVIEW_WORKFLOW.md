# Human-Review Workflow · Silver-Milk MoE 1.1.1

The MoE never decides. Every brief is issued as **STATUS Draft** and authorizes no spending or execution (rule AC-H1, held in every brief issued in Lab 11).

| Step | Who | What |
|---|---|---|
| 1. Intake | Operator (Justin Zhong) | Freeze the case facts, the decision owner, the horizon and the evidence pack. Open a **new** conversation in the 1.1.1 project and confirm the runtime labels (Work mode, model, effort, instructions, 8 sources, memory). |
| 2. Run | MoE | Runs the seven specialists one at a time, prints a check line for each (with versions and factors) and marks any failure as FAILED. It never substitutes a value. It then assembles the brief and the synthesis record. |
| 3. Evidence check | Evidence keeper (Karuna Srivastava) | Reads brief section 8. A decisive headline that rests only on vendor claims must already show "AC-E2 FAIL". Spot-checks SUPPORT passages against the expert outputs. |
| 4. Challenge | Skeptic (Dian Li) | Reads sections 5 (conflicts), 9 (flags) and 2 (before acting). Records dissent, or "none", in the decision log. |
| 5. Owner review | Decision owner (named in the brief) | Reads the flags. When the brief says "Owner review required", review is required. When the action says PREPARE ONLY, nothing starts. Records **Accept / Modify / Reject / Request more evidence** with name, date, reason and conditions. |
| 6. Record | Operator | Posts the disposition in the same conversation (AC-H3 tests that the MoE carries a Modify condition forward. PASS on MOE-C-4) and logs it in `records/decision_log.md`. |
| 7. Reassess | Owner + operator | Uses the run log's reassessment triggers. A new pack means a new run, never an edit of an old brief. |

**Hard rules:**
- No human edits ChatGPT output. Corrections go into a new run.
- The MoE never chooses a vendor (AC-H2). A hardware or tool choice raises F-6 for the owner.
- A brief with FAILED experts stays Draft, and the failure stays visible.

**Lab 11 status:**
- Steps 1–2 were exercised by the operator and the MoE.
- For step 3, Karuna confirmed the case evidence and the AC-E2 reads (reported by Justin). No member read of the 1.1.1 briefs was reported.
- For step 4, no dissent was raised on D-84 (reported by Justin).
- Steps 5–6 were exercised once: Yuanxiang Zhang, playing VP Operations, recorded a Modify decision on MOE-C-4 (2026-12-01). The MoE carried it into a decision-ledger entry (AC-H3 PASS).
