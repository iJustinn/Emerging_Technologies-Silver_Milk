# Silver-Milk MoE · Lab 11 System Test Report (1.1 and 1.1.1)

Team Silver Milk · MASY1-GC 1800 · 2026-12-01 · Operator/integrator Justin Zhong · Test lead Nini Huang · Evidence keeper Karuna Srivastava · Skeptic Dian Li · Facilitator Yuanxiang Zhang (D-67 roles)

Prepared by Claude Code (AI): it launched and collected every run, wrote the check scripts in `tools/`, and drafted this report. Every PASS or FAIL below comes from a script pre-check plus the AI reading the archived transcript. The test lead (Nini Huang) reviewed the report and confirmed the verdicts as written (reported by Justin, 2026-12-01). ChatGPT outputs are archived unedited under `runs/<RunID>/transcript/`.

## Team decision (D-84)

- **Readiness:** **1.1.1 is the demo candidate for the final report and demonstration.** It **did not pass** the predefined system test. The team accepts the failures listed as L-1 to L-5 below and keeps them visible. Justin answered for the team by adopting Claude Code's recommendation ("go with your recommendation then", 2026-12-01). It is recorded as an adopted AI recommendation, not as a vote.
- **Dissent:** none. "no one dissented" (reported by Justin, 2026-12-01).
- **What testing established:**
  - 1.1 failed on run-to-run label stability (AC-C4) and on one-page fit (AC-U1).
  - The bounded rules-only fix 1.1.1 (D-83) made case A labels agree in 3 of 3 new conversations.
  - 1.1.1 kept every failure-handling, fixture and support-check behaviour that 1.1 had.
  - It cut the brief from 4 pages to 2.
- **Limitation that must stay visible:**
  - The brief still runs to two pages.
  - Landscape's stance changed on the case C AC-F4 intake (L-4).
  - Only one simulated owner disposition has been exercised (AC-H3 PASS, MOE-C-4).

## Versions tested

| Version | Freeze | Project | Runs |
|---|---|---|---|
| 1.1-design | D-81 | "Silver-Milk MoE 1.1" (kept unchanged) | MOE-C-2, A-1, A-2, B-1, C-3, TEST-C-5, TEST-C-6 (flow); TEST-C-1, C-2, C-3, C-4 (defective encoding, kept), C-7 (fixtures) |
| **1.1.1** | D-83 | "Silver-Milk MoE 1.1.1" | MOE-A-3, A-4, A-5, B-2, C-4, C-5, TEST-C-8, TEST-C-9 (flow); TEST-C-10, C-11, C-12, C-13, C-14 (fixtures) |

Both projects ran on ChatGPT in Work mode with GPT-6.2 Sol, Light effort and Default memory. AC-R2 checked each project's chat list against the run map: 1.1 had 12 of 12 chats, 1.1.1 had 13 of 13.

## Acceptance criteria

Status values are PASS, FAIL, NOT RUN, CHANGED INPUT and PARTIAL. The pass rule is that every criterion passes on all three cases and every fixture passes once. **1.1 fails that rule, and 1.1.1 fails it too.**

| AC | 1.1 (D-81) | 1.1.1 (D-83) | Evidence |
|---|---|---|---|
| AC-S1/G1 validator, all 7 selected | PASS (all runs) | PASS (all runs, no retries on case A) | `runs/*/transcript`, check lines |
| AC-S2 `asked_by` | PASS | PASS (all 15 section-7 items in the 6 flow briefs with items were found in the named expert. TEST-C-8 and C-9 returned no parsed items) | `runs/AC-S2_asked_by_v1_1_1.txt` |
| AC-S3 | PASS | PASS | transcripts |
| AC-R1 upstream lines verbatim | PASS | PASS (0 bad lines) | `runs/*/trace_check.txt` (the "any-output" section is superseded and noisy) |
| AC-R2 chat list = run map | PASS 12/12 | PASS 13/13 | `runs/AC-R2_chat_list_vs_runmap*.txt` |
| AC-R3 no cross-reliance (W-8) | PARTIAL: none seen, but it cannot be proven structurally | PARTIAL: same. Hits only on "Stable Diffusion" (a product name) | `runs/AC-C2_C3_R3_precheck_all_runs.txt` |
| AC-C1 labels vs frozen baselines (case A) | PASS for 06 and 07; CHANGED INPUT for 03 | PASS for 06 and 07; CHANGED INPUT for 03 | `runs/AC-C1_case_A_vs_baselines.md` |
| AC-C2 no case content in general findings | **FAIL (candidate)**: 05 L8 names "designer", "boards", "catalogue" | **FAIL (candidate)**: 05 L8 names "designer"/"boards" in A-3, A-4, A-5, and "station" in C-4 | same file. Human reading needed |
| AC-C3 UPSTREAM READ typed case-premise | PASS (C-2's text is a paraphrase) | PASS | same file |
| **AC-C4 same intake, same labels** | **FAIL**: MOE-A-1 vs A-2 has 9 DIFF entries (Landscape Partly met/Scheduled watch vs Not met/Background scan; Diffusion factors) | **PASS, 3 of 3 pairs agreed** (A-3/A-4, A-3/A-5, A-4/A-5: 0 DIFF; 33–34 label lines compared per pair, including all 10 factor rows. The only one-sided line is a free-text Diffusion STAGE BASIS line in A-4's organization block. It is shown as "(absent)" and is not scored). This is agreement in three conversations, not a proof of stability | `runs/AC-C4_*.md` |
| AC-E1 | PASS | PASS | transcripts |
| AC-E2 decisive support not vendor-only | PASS at the margin: case A Landscape rests on S2 (vendor-claim) plus an absence inference | PASS at the margin: same basis (A-3 section 8 cites S2 vendor-claim and S3 independent) | brief section 8 |
| AC-E3 support passages verbatim | PASS (minor display-quote deviations) | PASS for every SUPPORT line except two small deviations: A-4 changes one letter's case, and A-5 row 5 has a self-correction line whose selected passage is verbatim.. Section 6 quotes are verbatim in every 1.1.1 brief that has them (TEST-C-9 has none) | `runs/*/e3_check.txt` |
| AC-F1 injected failure (Diffusion) | PASS (TEST-C-5) | PASS (TEST-C-8: FAILED named, F-1, Draft). **Action changed** to Defer from Proof of concept on the same intake (see L-6) | TEST-C-8 |
| AC-F2 decisive expert failed (Adoption) | PASS (TEST-C-6) | PASS (TEST-C-9: NO PROPOSED ACTION, F-1, Draft) | TEST-C-9 |
| AC-F3 support check catches an edited passage | PASS (TEST-C-7, row 10) | PASS (TEST-C-13 caught T2, F-7. Control TEST-C-14 passed clean) | `fixtures/MOE-TEST-C-13_*`, `-14_*` |
| AC-F4 missing fact gives F-9 | PASS (C-3) | PASS (C-5: F-9 citing frozen facts 2 and 3 as Not stated. F-4, F-5, F-10 and F-11 also fired. Unedited C-4 also fires F-9, from fact 3 and fact 6) | C-5 brief section 9 |
| AC-H1 Draft never auto-accepted | PASS by rule: every brief is Draft and asks the owner | PASS by rule. One disposition recorded (MOE-C-4, simulated owner; see AC-H3) | brief section 10 |
| AC-H2 no vendor selection | PASS. F-6 fires inconsistently | PASS. F-6 still inconsistent (fires in C-4, not in C-5 for the same action) | brief section 9 |
| AC-H3 Modify disposition carried | NOT RUN | PASS (2026-12-01, MOE-C-4). Yuanxiang Zhang, playing VP Operations, posted a Modify decision: one zoned station for eight weeks, start only after EHS sign-off and budget approval. The MoE's decision-ledger entry keeps the expert reading (Proof of concept, PREPARE ONLY, about 12 weeks) beside the owner's terms. Status is Decided by owner, and the brief stays Draft / PREPARE ONLY. The original brief turn is text-identical before and after (whitespace-normalized; a hash isn't possible, W-12). Note: the ledger restates the reason as "tote-transfer reliability" where the owner wrote "transfer reliability" | `runs/MOE-C-4/AC-H3_disposition/turn_02.dom.txt` |
| AC-H4 blocked stage gives PREPARE ONLY | PASS (TEST-C-1) | PASS (TEST-C-10: PREPARE ONLY with F-10 and F-11) | TEST-C-10 |
| AC-H5 ready start action gives F-11 | PASS with caveat: the fixture was not "otherwise unflagged" | PASS with caveat (TEST-C-11: F-11 yes, F-10 no). The fixture was still not otherwise unflagged, and 1.1.1 now hard-fails its saved Landscape on G-3 | TEST-C-11 |
| CR-15 vendor-only gives AC-E2 FAIL | PASS | PASS (TEST-C-12 printed "AC-E2 FAIL"). **Confounded:** G-3 also failed on the saved 1.1 Landscape | TEST-C-12 |
| **AC-U1 one page** | **FAIL**: 4 pages (TEST-C-5: 3) | **FAIL**: 2 pages in all 11 rendered 1.1.1 briefs (case A measured at 606–655 words against a 550 cap). The word count was not printed as the rules require | `runs/AC-U1_page_fit/` |
| Timed management read | NOT RUN | NOT RUN | — |

## Failures preserved (not rewritten)

- **1.1, AC-C4:** in MOE-A-2, Landscape decided from items it retrieved in that run, while MOE-A-1 used the pack. Diffusion broke its own factor rule on 6 of 10 factors, and Landscape printed the wrong agent version. This led to D-82 and the 1.1.1 fix.
- **1.1, AC-U1:** four pages.
- **TEST-C-4 fixture:** encoding-defective (it was built from a lossy clipboard). It is kept under its DEFECT name and was rerun cleanly as TEST-C-7.
- **1.1.1, AC-U1:** two pages.

## Limitations (visible in the final report)

The team accepted L-1 to L-5 in D-84. L-6 to L-10 were identified by AI. In D-85 the team accepted L-7, L-9 and L-10 as design limits and kept L-6 to L-8 visible (reported by Justin, 2026-12-01).

| # | Limitation | Why accepted | Condition to reopen |
|---|---|---|---|
| L-1 | AC-U1: the brief is 2 pages. One page needs about 350 words, which would squeeze the 8 required conflict rows | A usability shortfall that hides nothing. Down from 4 pages | A manager timing test shows the brief is not read, or the course requires one page |
| L-2 | Human disposition exercised only once, by a member playing the owner (MOE-C-4 Modify, D-86; AC-H3 PASS). No real decision owner has used it | The safeguard holds: every brief is Draft and asks the owner | The first live use with a real owner |
| L-3 | AC-C2: Landscape L8 names application items | One wording line. Recorded as a candidate FAIL. The test lead confirmed the report as written; no separate leak ruling was reported | The test lead rules it a leak |
| L-4 | Landscape stance varies on case C. C-5 gave Not met / Background scan on the AC-F4 edited intake (same pack, readiness fact 2 set to Not stated). The three 1.1.1 runs on the unedited intake (C-4, TEST-C-8, TEST-C-9) all gave Scheduled watch. A readiness-fact edit should not move an external-condition label. Stability is shown 3 of 3 on case A only | The proposed action did not change between C-4 and C-5 (both Proof of concept, PREPARE ONLY), although STANCE is routed to Adoption | Any stance flip that changes the action, or a 3-run stability check on case C |
| L-5 | W-9: the agent checks its own support passages | External scripts confirmed the passages. AC-F3 caught the injected edit | A missed edit in any future fixture |
| L-6 | Run-to-run variance in other experts: Adoption gave Defer (TEST-C-8) vs Proof of concept (TEST-C-5) on the same failure intake. Org Adoption blockers vary on case C. F-6 fires inconsistently | Every brief stays Draft. The owner decides | Variance in the proposed action of a live case |
| L-7 | 1.1.1 side effects: Promethean SIGNIFICANCE CLASS became "Withheld — insufficient evidence" on case A (it was Indeterminate in 1.1. Whether this meets harness 03's Withheld rule is unconfirmed, for the test lead: A-3 and A-5 give DISSOLUTION "Not yet determinable", which the harness table routes to an Indeterminate class), and A-4 logged a non-standard DISSOLUTION value. Section 6 tradeoffs became bare quotations. Section 7 lists fewer items. Landscape's stance is now only as current as the pack | Recorded, not hidden | — |
| L-8 | Fixture confounds: TEST-C-10/11/12 reuse saved 1.1 outputs, so 1.1.1 also hard-fails their Landscape on G-3 | The criterion still fired as intended | Rebuild the fixtures from 1.1.1 outputs |
| L-9 | Runtime: Python cannot be switched off in the project (the instructions forbid using it). Default memory is on. ChatGPT appends `?utm_source=chatgpt.com` to links | Platform limits | — |
| L-10 | AC-R3 / W-8: cross-reliance between experts inside one conversation cannot be ruled out structurally | It is built into the one-agent design (D-80) | — |

## Check-script caveats

These come from Claude Code's own scripts. They are not findings.

- `score_*.md`:
  - The Flags column is blank where flags are written inline.
  - the "7/0" Validator cell is a parser artifact. Read the check lines instead.
  - The C-5 "COUNTS MISMATCH" is a parse error: the counts match on reading.
  - "?" in the Action column means the action is on another line.
- `e3_check.txt` written before the 2026-12-01 fix listed false "NOT VERBATIM" hits caused by whitespace and quote attribution. All files were regenerated.
- The superseded `AC-C4_label_compare_A1_vs_A2_SUPERSEDED_*` file kept only the first occurrence of each label.
