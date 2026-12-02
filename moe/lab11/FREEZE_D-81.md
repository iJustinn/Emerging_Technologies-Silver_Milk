# Lab 11 freeze record (D-81)

**Frozen:** 2026-12-01 18:50 EST, before any Lab 11 evaluated run. Recorded by Claude Code from Justin Zhong's answers in session.

## Team decisions (as reported by Justin Zhong)
- **Container (W-L1):** a new dedicated ChatGPT project "Silver-Milk MoE 1.1" holds the work agent: master_instructions.md in the project Instructions, the eight files in Sources. Work mode, GPT-6.2 Sol, Light. Chosen over a Custom GPT (GPTs retire 2026-12-11 per the ChatGPT banner) and a Plugin.
- **Roles (D-67 kept):** Justin Zhong operator/integrator and submitter; Karuna Srivastava evidence keeper; Nini Huang test lead (test-plan owner) and PR reviewer; Dian Li skeptic; Yuanxiang Zhang facilitator.
- **W-L9 (F-9 scope):** unchanged. F-9 fires only when the action goes beyond preparation. No change to 00_moe_rules.md.
- **Run scope:** the full test plan (three cases, AC-C4 second conversation, AC-F4, injected failure AC-F1/F2, INTEGRATE ONLY AC-H4/AC-H5/CR-15, SUPPORT CHECK ONLY AC-F3). Anything not run is reported as not run.
- **Cases frozen as built** (below), including the AI-made construction choices listed.
- **Smoke-run rule (delegated to Claude Code by Justin Zhong):** the case C smoke run (W-L4) is run once under frozen 1.1-design. If no instruction defect forces a versioned change, it is case C's frozen run. If one does, it is kept as failure evidence and case C is rerun on 1.1.x.
- **Test plan:** `system_test_plan.md` frozen word for word as handed over from Lab 10 (sha256 below).

## Case construction (AI-prepared by Claude Code; frozen by the team; pending member confirmation where marked)
- **Case A** `lab11/cases/case_A_concept_boards.json`, Pack `CONCEPT-BOARDS-T2I-2026-12-01-v1` (5 cards S1-S5 from the Lab 7 Adoption and Lab 8 Org Adoption primaries; register E-40 to E-47). DECISION OWNER = the store owner. Test plan wording "E-45 to E-49" read as the cards in the two primaries; E-48 and E-49 belong to the coding-agent contrast cases and are not in pack A (I-45).
- **Case B** `lab11/cases/case_B_bank_coding_agents.json`, Pack `BANK-CODING-AGENTS-2026-12-01-v1` (19 cards from confirmed register entries; secondary-only, partly confirmed and not-retrieved entries excluded). DECISION OWNER = the CIO (the source case names none). Readiness facts 1, 2, 3, 6, 8 are Not stated because the source case is silent. The decision-level management question merges the Creation primary and Landscape contrast_3 questions.
- **Case C** `lab11/cases/case_C_robotics.json`, Pack `ROBOTICS-HUMANOID-TOTE-2026-12-01-v2`: the Lab 10 v1 pack with six wording/quote corrections (S4, S5, S6, S7, S9, S11) from the W-L3 web check (`lab11/cases/W-L3_robotics_card_check.md`, all 12 pages retrieved 2026-12-01 by a Claude Code subagent). Intake facts unchanged.
- **Assessment date:** 2026-12-01 for all three.
- **Pending confirmation:** source classes on the A and B cards are AI-proposed and the W-L3 check was done by AI; both await the evidence keeper (Karuna Srivastava). They are not recorded as checked by a member.
- **Update 2026-12-01:** Karuna Srivastava confirmed the A/B card source classes, the W-L3 robotics check, the AC-E2 decisive-passage reads and the NIST card identity for AC-C1 (confirmed as reported by Justin, 2026-12-01). The confirmation does not cover the 1.1.1 runs.

## Frozen file hashes (sha256)
```
b1775e1390655b8932a06907ee5d1462df6ca594ec5024afc393b40b87b79900  work_agent/master_instructions.md
802cc2d459773cd0bfdca69c47816d8378a8894c288d6c5c5f2cb9ac6753a853  work_agent/sources/00_moe_rules.md
6a7745eb3b2498426307d3d72b555cd38c1984741fc51ea038b5ddd2ab3a41d9  work_agent/sources/01_harness_team_creation_agent.md
69b0083aaa2d990c70c6d80b9a866819c2cb8a205c36ac565b3457aa5347a41f  work_agent/sources/02_harness_team_innovation_classification_agent.md
d5165963befa0870ae73cd810b4e89112b481952e6d2c6c969d792fa8512ddaf  work_agent/sources/03_harness_team_promethean_classification_agent.md
87e3b2d0eb7842eb098c6891e7f872d3eb2f45ac0bf1cae13edf3cdacf2887c3  work_agent/sources/04_harness_team_diffusion_agent.md
48f7e8282f077b1833336fdca004cf077548f0fe597456e2c739d3b6b6a1264c  work_agent/sources/05_harness_team_landscape_agent.md
a8945b464a2a2601edf5c5f589ab1c34b3c7bf2d2414b3120843de25942d51b6  work_agent/sources/06_harness_team_adoption_agent.md
0397896717a9c5a0901ffcf0c696e1b967e80556127eee06738f8ee0db3706ff  work_agent/sources/07_harness_team_organizational_adoption_agent.md
6f1d4941c60e5e5d3f0d3b6cbd674cea7551f73947951882333ae750e61aa7f8  system_test_plan.md
3aec6490430cd40d2164997f8a3873ccd77ca542fa30de49d8b8dc3ec3c22042  lab11/cases/case_A_concept_boards.json
488860d8bf7e0936e5857c061f78a2545086bae9e030850a68e1ac646afd7c36  lab11/cases/case_B_bank_coding_agents.json
3d4dae3206c7b9b70157aed17d03430695d949b13f1667eec240566f384865db  lab11/cases/case_C_robotics.json
```
