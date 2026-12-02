# Freeze D-83 · Silver-Milk MoE 1.1.1 (Lab 11 bounded fix)

- **Date:** 2026-12-01 (America/New_York). **Operator:** Justin Zhong. Prepared by Claude Code (AI) under D-82.
- **D-82 (delegated):** after the 1.1 system test failed, Justin answered for the team: "do all with the best option you believe, we want the MoE to be as good as possible, do more runs if needed." Claude Code therefore chose AC-C4 as the most consequential failure, a bounded 1.1.1 fix and a retest. The team delegated the choice; it did not vote on the content.
- **Scope:** only the master instructions and `00_moe_rules.md` change. The seven harnesses, test plan and cases are byte-identical to D-81. The 1.1 files and the 1.1 ChatGPT project are kept unchanged as the record of the failed test.
- **Runtime:** new ChatGPT project "Silver-Milk MoE 1.1.1" (Work mode, GPT-6.2 Sol, Light, Default memory). Instructions are 6,966 characters, and re-reading them after saving showed the same text. Its 8 sources are `00_moe_rules.md` (1.1.1) plus harnesses 01–07.

## What changed and why (diffs: `../work_agent_v1_1_1/*.diff`)

| # | Change | Failure it targets |
|---|---|---|
| 1 | O-2a: with a pack present, Landscape CONDITION STATUS and MOVEMENT are pack-bound (cards or frozen case facts only). Retrieved items become refresh signals. A register below 6–12 items is a soft warning. | AC-C4. In MOE-A-1, Landscape decided from the pack and gave Partly met / Scheduled watch. In MOE-A-2 it decided from items retrieved in that run and gave Not met / Background scan. |
| 2 | G-1: agent.name and agent.version must equal the harness, and a mismatch is hard. The check line now prints both the harness and output versions. | In MOE-A-2, Landscape printed 1.0-team where the harness says 1.1-team. The 1.1 check line accepted it without comparing. |
| 3 | New hard check: harness 04's factor rule (Favors or Inhibits only with Observed; Speculative is Neutral; a vendor demo never counts as Observed). The check line prints the ten factor values. | In MOE-A-2, Diffusion broke the factor rule on 6 of 10 factor lines, and the check logged none of them. These breaks caused the Diffusion AC-C4 differences. |
| 4 | Brief budget: at most 550 words on one page. Support passages go into the synthesis record as `SUPPORT` lines, and the brief shows label values. Reassessment triggers move to the run log. | AC-U1. All five 1.1 briefs rendered to 4 Letter pages. |

## SHA-256

| File | SHA-256 |
|---|---|
| work_agent_v1_1_1/master_instructions.md | 2d46d2fca029a6a53f2da27c965a62e829d678921ab30c94fcca39d876353a6c |
| work_agent_v1_1_1/sources/00_moe_rules.md | a6ca63ad007979a3a75ed818bfe27218abf30d1e5be547b61c63f7fe1c58898f |
| harnesses 01–07, test plan, cases A/B/C | unchanged from FREEZE_D-81.md |

## Retest plan (D-82)

Run case A first, in three new conversations (MOE-A-3, A-4, A-5). Then check AC-C4 for each pair, agent versions, FAILED count and the one-page fit. Only after that, run cases B and C, AC-F4, the injected-failure tests and the four integration fixtures on 1.1.1. A single agreeing pair is reported as "n of n agreed", not as proof of stability.
