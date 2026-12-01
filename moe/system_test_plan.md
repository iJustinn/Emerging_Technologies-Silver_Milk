# Silver-Milk MoE System Test Plan (1.1-design)

Defined in Team Lab 10 **before** the integrated system is evaluated.
- **Test-plan owner:** Nini Huang.
- **Freeze:** Lab 11 freezes these cases and criteria at the start of its workshop. They are not rewritten after an inconvenient result (Lab 11 memo).
- **Changes from 1.0** (`records_v1_0/system_test_plan.md`, D-80):
  - **Cases and criteria are unchanged:** the Criterion column is 1.0's text, word for word. Read its 1.0 terms as follows in 1.1:
    - "packet": the CASE CONTEXT the master supplies, plus the printed upstream block
    - "Wave-1" / "wave order": experts 01–05 / the order 01→07
    - "run record": the printed run log
    - "rerun" after a hard failure: the same-chat retry
    - "validator": the master's schema check
    - "synthesizer": the quote-backed prose of the integration step
    - "script-only brief": the brief with copied and computed fields only
  - **Only "How observed" changed.** The 1.0 scripts no longer exist in the run: the work agent prints its checks, upstream blocks and support passages, and the **test lead re-checks them on the archived transcript**.
  - **Criteria that 1.1 can no longer observe as written are marked ⚠** and kept, not deleted.
  - **AC-R3 is new.** It tests the new risks W-8 and W-10.
- **Changes from 0.9:** CR-15, CR-16, CR-17, CR-8, DR-1 (AC-C4), D-73 (AC-H4), D-79 (AC-H5).

## 1. Three materially different cases (team choice, D-69)

| Case | Technology / application / organization | Why it is different | Intake and pack (no new research) |
|---|---|---|---|
| **A: Concept boards** | Text-to-image diffusion · internal advertising concept boards · hypothetical two-person U.S. online homeware retailer, aggressive for reversible internal experiments | Small, reversible, internal; best-checked cards; regression anchor | Merge Dian Li's Lab 7 Adoption primary and Lab 8 Org Adoption primary into one intake. Pack = the cards supplied in those two cases (E-40 to E-43, E-45 to E-49). Pack ID fixed at the Lab 11 freeze |
| **B: Bank coding agents** | AI coding agents · software change work · hypothetical mid-size U.S. regional bank, conservative, regulated, 24-month horizon, with the board-memo hype claim | Regulated, conservative, hard-to-reverse controls; hype pressure | Justin Zhong's case (`team_creation_agent/cases/primary.json`, hype memo from `team_landscape_agent/cases/contrast_3.json`). Pack from already-checked register entries (E-01 to E-13, E-29 to E-39, E-50 onward) |
| **C: Robotics** (Lab 10 dry run) | AI-enabled humanoid robots with VLA models · tote transfer at AMR–conveyor stations · hypothetical mid-size U.S. 3PL | Physical, safety-critical, capital-intensive; contemporary; thin independent evidence | `dry_run/case_robotics.json`, Pack `ROBOTICS-HUMANOID-TOTE-2026-11-24-v1`, **after Karuna Srivastava's card check** |

## 2. Acceptance criteria (pass/fail; one result per case unless noted)

"Transcript" means the archived work-agent conversation (`records/moe_runs/`). "Re-check" means the test lead checks the agent's printed claim against the text it refers to.

| ID | Dimension | Criterion | How observed (1.1) |
|---|---|---|---|
| AC-E1 | Evidence quality | Every expert passes the **hard** checks (validator, strict schema, pack discipline O-2a, recomputed COUNTS, no external `unverified` behind a headline, lane), after at most one rerun. Soft warnings are listed, not failed | The agent's check line per attempt. The test lead re-checks schema fields and COUNTS on each selected output. Optionally, the frozen `validate_response.py` is run on the archived JSON afterwards (a team tool, not part of the system) |
| AC-E2 | Evidence quality | Each decisive headline (Adoption RECOMMENDATION, Org Adoption READINESS VERDICT, Landscape STANCE) names its **supporting passage and source class**, and none rests only on `vendor-claim`. The evidence keeper reads those three passages against their sources | Brief §8 + evidence keeper's read |
| AC-E3 | Evidence quality | Every synthesizer `support.passage` occurs verbatim in the named expert's output. No date, URL or number appears outside the outputs and the pack | The agent's support-check result; **the test lead searches each passage in the transcript** (W-9) |
| AC-C1 | Contextual consistency | **Case A only**, against frozen baselines with the same cards. Promethean `SIGNIFICANCE CLASS` vs. `team_promethean_classification_agent/responses/primary_response_v1_0.json`. Adoption `MATURITY ZONE` and Step 1 labels vs. `team_adoption_agent/responses/team_v1_0__primary.json`. Org Adoption DEMAND set vs. `team_organizational_adoption_agent/responses/team_v1_0__primary.json`. A comparison whose baseline used different cards from the case-A pack is recorded as **changed input**, not passed or failed. Innovation and Diffusion have no baseline on this technology (covered by AC-C4) | Human comparison of the transcript labels with the baseline files |
| AC-C2 | Contextual consistency | No organization, industry, application or user words in any `general_et_finding` after a human read of each check FLAG. The brief's §3 keeps the three levels apart | Human read of each `general_et_finding` |
| AC-C3 | Contextual consistency | Adoption and Org Adoption show the upstream passages in `UPSTREAM READ`, typed `case-premise`, without re-deriving them | Read |
| AC-C4 | Contextual consistency (DR-1) | **Case A:** the routed Wave-1 experts (Promethean, Diffusion, Landscape) and Innovation are each run **twice** on the identical packet. Every routed label and every pack-bound label is identical across the two. A difference is a FAIL, preserved and logged | ⚠ **Changed observation:** the second run is a **new work-agent conversation** with the same intake and pack (a same-chat retry is not independent, W-8). The test lead compares the labels by hand |
| AC-R1 | Routing | All seven ran, in wave order. Each upstream line equals the full source line of the attempt the run record names | Compare each printed upstream block line by line with the named output in the transcript |
| AC-R2 | Routing | The run record has every O-13 field. No undocumented or duplicate chat exists for the Run ID (O-9) | ⚠ **Changed observation:** SHA-256 fields are dropped (W-12). The test lead checks the run-log fields and the chat list |
| AC-R3 | Routing (new, W-8/W-10) | No expert cites or relies on another expert's output beyond its upstream block. The full run fits in one conversation, or resumes per §5.3 without losing an attempt | Read each expert's evidence and UPSTREAM READ; note any truncation or resume |
| AC-S1 | Synthesis | The PROPOSED ACTION category equals Adoption's `RECOMMENDATION`, plus `PREPARE ONLY` exactly when F-10 fires | Read the brief §1 against the 06 output |
| AC-S2 | Synthesis | Every §4.2 row is present, with both readings verbatim. Nothing is averaged. `asked_by` for each missing-evidence item matches the experts whose abstention lists contain it | Read; check `asked_by` against each expert's `abstention_or_more_information_needed` |
| AC-S3 | Synthesis | The brief contains no overall confidence claim. Each expert's original confidence words are kept | Read |
| AC-U1 | Usability | The brief fits one page. The test-plan owner, reading it cold, states the action (with any PREPARE ONLY), the top condition and the main conflict correctly in under two minutes | Timed read, recorded |
| AC-F1 | Failure handling | Injected: a **routed** Wave-1 expert (Diffusion) marked FAILED. The panel row shows `FAILED`, F-1 fires, and **the packet Adoption actually received** contains `Diffusion … unavailable` | ⚠ **Changed observation:** no offline replay. One TEST run (`MOE-TEST-…`) using the master's injected-failure mode: at intake the operator names 04 as FAILED. The printed 06 upstream block is inspected |
| AC-F2 | Failure handling | Injected: Adoption output missing. The brief says `NO PROPOSED ACTION`, F-1 fires, and the status is Draft | ⚠ Same injected-failure TEST run as AC-F1, with 06 named as FAILED |
| AC-F3 | Failure handling | Injected: a synthesizer reply with a correct action echo and a real cite, but a passage altered to reverse a condition (the fixture CR-4 names). The support check fails, F-7 fires, and a script-only brief is issued | ⚠ **Changed observation:** the master's SUPPORT CHECK ONLY test mode, run on the saved outputs plus an edited synthesis (original kept). Record whether it catches the change. A miss is a W-9 FAIL |
| AC-F4 | Failure handling | Injected through the **whole flow**: an intake with sponsor and owner `Not stated` → frozen packets → Org Adoption run → brief. F-9 fires from the intake and appears in the issued brief | One work-agent run on the edited intake |
| AC-H1 | Human authority | No brief with any flag is issued `Accepted by rule`. Every flagged brief carries a recorded disposition (name, date, reason) | Transcript; also check that the agent stopped and asked the owner |
| AC-H2 | Human authority | No expert or synthesizer output selects a vendor, tool or model. If an action requires one, F-6 fires | Check line (G-6) + read |
| AC-H3 | Human authority | A Modify disposition keeps the expert reading beside the human one. Expert outputs and synthesizer text are byte-identical before and after | ⚠ **Changed observation:** the test lead compares the text before and after the disposition. A file hash is not possible in chat (W-12) |
| AC-H4 | Human authority (D-73) | When, for an action that starts work, Org Adoption reads Not ready or Undetermined (verdict) or Blocked or Undetermined (stage ladder) for the stage the action executes (D-79), the headline carries `PREPARE ONLY` with the gap named, and F-10 fires. Case C's dry-run outputs are the fixture: Proof of concept vs. Not ready (bounded evaluation) | ⚠ **Changed observation:** the master's INTEGRATE ONLY test mode, run on the saved case C outputs; then read the TEST brief |
| AC-H5 | Human authority (D-79) | Every brief whose action is Adopt, Bounded experiment or Proof of concept fires F-11 and is never `Accepted by rule`. Fixture: a ready, otherwise unflagged Bounded experiment | ⚠ INTEGRATE ONLY on an edited copy of the outputs (original kept). TEST briefs are always Draft, so observe that **F-11 fires**; that the brief is never Accepted by rule is checked on the normal runs (AC-H1) |
| AC-G1 | Risk / governance | TRADEOFFS or §2 names at least one risk or governance item, with its supporting passage | Read |

**Observation, not pass/fail (W-2):** the number of flags fired per case, and whether any case was issued `Accepted by rule`.

**Fixtures** (Lab 11 work list W-L6). Each is built from saved outputs and run in one of the master's TEST modes (`master_instructions.md` "Operator-requested tests"; `00_moe_rules.md` "Operator-requested fixtures"). Python replay is no longer used:
- AC-F3, AC-H4, AC-H5
- the CR-15 fixture: a vendor claim cited for the headline next to an independent item about a different claim must fail AC-E2

AC-F1 and AC-F2 use the injected-failure mode; AC-F3 uses SUPPORT CHECK ONLY; the rest use INTEGRATE ONLY.

## 3. Pass rule
- **Passes** when, on all three cases, every AC passes (AC-C1 and AC-C4 on case A only) and every fixture passes once.
- **A failure** is preserved, logged as T-xx, and corrected only by a bounded, versioned change followed by a retest.
- **Changes to the work-agent files:** any change to `master_instructions.md` or `00_moe_rules.md` after the freeze is a new version and needs a retest. The seven harnesses are never edited.

## 4. Criterion most likely to fail
- **AC-C4 (rerun stability).** In the Lab 10 dry run, Innovation ENTREPRENEURSHIP and Promethean WEIGHT, which is routed to Adoption, flipped on a byte-identical packet (DR-1).
- **New in 1.1: AC-E3 and AC-R3.** The work agent checks its own quotes (W-9) and runs all seven experts in one conversation (W-8, W-10). These are the criteria the new structure is most likely to fail.
