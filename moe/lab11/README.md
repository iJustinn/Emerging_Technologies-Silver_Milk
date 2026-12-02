# Lab 11 · Code, Integrate and Test the Final MoE Agent

**Team decision (D-84):** **Silver-Milk MoE 1.1.1 is the demo candidate.** It did **not** pass the predefined system test. The team accepts these limitations and keeps them visible:
- the brief is 2 pages, not 1 (AC-U1)
- only one simulated owner disposition has been exercised (AC-H3 PASS on MOE-C-4)
- Landscape stance changed on the case C AC-F4 intake
- the agent checks its own support passages (W-9)

No member dissented (reported by Justin Zhong, 2026-12-01). D-85 accepted L-7, L-9 and L-10 as design limits and kept L-6 to L-8 visible.

| File | Contents |
|---|---|
| `SYSTEM_TEST_REPORT.md` | Every acceptance criterion for 1.1 and 1.1.1, the preserved failures, accepted limitations L-1 to L-10, and caveats about the check scripts |
| `VERSION_MANIFEST.md` | The seven specialists, with agent versions and SHA-256 hashes for the harness and orchestration files |
| `HUMAN_REVIEW_WORKFLOW.md` | Who reviews each Draft brief and how a disposition is recorded |
| `FREEZE_D-81.md`, `FREEZE_D-83_v1_1_1.md` | 1.1 frozen as built; 1.1.1 bounded fix (D-82 delegated) |
| `../work_agent_v1_1_1/` | 1.1.1 master instructions and rules, plus diffs from 1.1. The harnesses are unchanged; see `../work_agent/` and `agents/` |
| `cases/` | Case A (concept boards), case B (bank coding agents), case C (robotics) and the AC-F4 edited intake |
| `runs/MOE-*/` | Unedited ChatGPT replies (`transcript/*_assistant.raw_copy.txt`), the seven parsed expert outputs, and AC-E3/AC-R1 checks |
| `runs/AC-*`, `runs/score_*` | AC-C1, AC-C2/C3/R3, AC-C4, AC-R2, AC-S2 results and score tables |
| `tools/` | Check scripts written by Claude Code (AI) |

Kept out of the repo:
- prompt and packet text
- fixtures that embed packets
- the run map, launch log and chat list, which contain chat URLs
- rendered PDFs

These are in the submission package.

**AI use:** Claude Code (AI) built cases A and B, ran the W-L3 web check, drafted 1.1.1 under the delegated decision D-82, launched and collected all 25 ChatGPT runs (12 on 1.1, 13 on 1.1.1), wrote the check scripts, and drafted these reports. The ChatGPT work agent produced every expert output and brief. Verdicts started as AI pre-checks. The test lead (Nini Huang) reviewed the report and confirmed them (reported by Justin, 2026-12-01).
