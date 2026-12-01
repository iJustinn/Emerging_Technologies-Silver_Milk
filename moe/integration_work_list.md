# Integration work list for Team Lab 11 (from 1.1-design)

The memo's post-class rule: "prepare the integration work list … do not begin an unlimited hidden coding sprint." Nothing below is built in Lab 10.

**1.1 changes the work.**
- **No orchestrator script, runner or Python check layer is built** (instructor directive, D-80).
- **What Lab 11 does instead:** it sets up one ChatGPT work agent from the files in `work_agent/`, runs it, and checks the transcripts.
- **The 1.0 list** is kept in `records_v1_0/integration_work_list.md`.
- **The dry-run helpers** (`moe_labels.py`, `moe_upstream.py`, `moe_brief.py`, `moe_synth_check.py`) belong to the 0.9 dry run only. They are not part of 1.1.

Owners are named only where the team already assigned the role. Everything else is assigned at the start of Lab 11.

| ID | Item | Spec rule / AC | Before or in Lab 11 | Owner |
|---|---|---|---|---|
| W-L1 | **Set up the work agent.** Paste `work_agent/master_instructions.md` into the Instructions field and check that it fits the 8,000-character limit. Upload the eight source files `00_moe_rules.md` and `01_…` to `07_…_harness_*.md`. Turn off Python, code interpreter and data analysis. Record the mode, model and effort. Confirm the three W-11 assumptions (limit, full reading of the sources, Python off) | §2.1, W-11 | Start of Lab 11 | Operator (Justin Zhong) |
| W-L2 | Assemble the case A and case B intakes and packs from existing, already-checked material only; fix the Pack IDs | Test plan §1 | Before (posting window) | Nini Huang (test-plan owner) with the evidence keeper |
| W-L3 | Check robotics pack cards S1–S12 against their pages; confirm or correct each Source class | O-2, W-7 | Before | Karuna Srivastava (evidence keeper) |
| W-L4 | **Smoke run** on case C. Confirm that the agent opens each harness, prints each JSON and check line, prints the upstream blocks before 06 and 07, and stops for the owner. Log any instruction defect as an integration issue before the frozen runs | W-6, W-10, AC-R3 | In, first | Operator |
| W-L5 | **Rerun-stability check (AC-C4)** on case A, in a second conversation. Then the team decides whether to version Promethean (WEIGHT) and/or Innovation (ENTREPRENEURSHIP), since D-18 is reopened | W-1, DR-1, D-77 | In | Team decision |
| W-L6 | Fixtures in the master's TEST modes: SUPPORT CHECK ONLY for AC-F3 (passage altered to reverse a condition); INTEGRATE ONLY for AC-H4 (dry-run outputs), AC-H5 (ready, unflagged Bounded experiment) and CR-15 (vendor claim plus an irrelevant independent cite); injected failure for AC-F1 and AC-F2 | Test plan | In | Test lead |
| W-L7 | **Transcript re-check** of every frozen run: schema fields and COUNTS on the selected outputs, each upstream line against its source, each support passage found verbatim. This replaces the 1.0 support-check and validator scripts (W-9) | AC-E1, AC-E3, AC-R1 | In | Test lead |
| W-L8 | `records/moe_runs/` (one archived transcript per Run ID) and the disposition ledger | §5.4 | In | Evidence keeper |
| W-L9 | Team question: should F-9 (missing sponsor, owner, environment or budget) also fire for no-start actions (Monitor, Defer, Reject for now)? 1.1 keeps the 0.9 scope, beyond preparation only | §3 F-9 | Start of Lab 11 | Team decision |
| W-L10 | Version rule: any change to `master_instructions.md` or `00_moe_rules.md` after the freeze is a new version (1.1.x) with a retest. The seven harnesses are never edited; an expert change means a new agent version and a rebuilt harness | Test plan §3 | In | Operator |

**Lab 11 run load (estimate):**
- **One work-agent conversation per case:** 3 cases = 3 conversations.
- **Plus:** 1 second conversation on case A for AC-C4, 1 AC-F4 run, 2 failed-expert runs (AC-F1, AC-F2), and up to 4 "integrate only" fixture requests.
- **Size of one run:** a case runs seven experts in sequence in one conversation. The dry run took 10–47 s per expert reply, so a run is likely several minutes plus integration.
- **Implication:** two cases in class (the memo minimum) is realistic if the smoke run (W-L4) passes first time. The third case and the AC-C4 rerun fit the posting window as "already-defined frozen runs".

**Open issues carried into Lab 11:**
- I-18 (Defer may resolve to Monitor)
- I-30 (PR reviews not recorded)
- I-32 (comparison across cases, done by hand)
- I-39 (F-9 scope)
- new for 1.1: I-40 to I-44
- W-1 to W-12 in the spec
