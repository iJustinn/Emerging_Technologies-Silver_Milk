# Silver-Milk Final MoE Architecture and Orchestration Package (Team Lab 10)

**Version:** 1.1-design (2026-12-01, D-80; branch `lab-10-moe-work-agent`, commit `fc0ee85`, PR #9). **Status:** designed, not built or run. It is built and tested in Lab 11.

**Supersedes:** 1.0-design, ratified 2026-11-24 with tag `moe_design-v1.0-team`. 1.0 is kept unchanged in `records_v1_0/`.

**Why 1.1:** the instructor's announcement of 2026-11-25 set the structure the MoE must have:
- no Python in ChatGPT
- the MoE master instructions in a ChatGPT work agent's Instructions field, within 8,000 characters
- the seven agents' instructions stored as source files ("harnesses")
- the agent runs each expert in turn, brings its output back, and integrates all seven at the end
- ChatGPT writes the instructions

Our 1.0 used a local script, Python checks and a separate synthesizer run. The team agreed to restructure; the 1.0 decisions are kept and only the mechanism changes.

## What the team had to produce → where
| Memo item | File |
|---|---|
| 1. Architecture/routing diagram (intake, seven specialists, evidence/governance check, synthesis, human review, logs, fallback) | `architecture_diagram.svg`; spec §1 |
| 2. Orchestrator rules: which experts run, what context they receive and return, missing/failed/abstaining experts | **`work_agent/master_instructions.md`** (the work agent's instructions) and `work_agent/sources/00_moe_rules.md`; rationale in `MoE_Architecture_Spec.md` §2 |
| 3. Conflict-resolution and synthesis rules that keep disagreement visible | `00_moe_rules.md` (checks, conflict rows, flags, support check); spec §3, §4 |
| 4. Management-facing output and human authority | `00_moe_rules.md` (brief template, dispositions, fallback, run log); spec §5, §6 |
| 5. Three-case system test plan with acceptance criteria | `system_test_plan.md` (same cases and criteria as 1.0, observation methods updated) |
| The seven experts as source files | `work_agent/sources/01_…` to `07_…_harness_*.md` (unedited team agents in their tested packet layout; package only) |
| ChatGPT/Codex writes the instructions | `work_agent/codex_builder_brief.md` → Codex → `master_instructions.md`, `00_moe_rules.md`, `codex_notes.md` |
| AI as architecture critic | `critique/` (on 0.9; packet, raw ChatGPT reply, `disposition.md`) |
| Dry run on one contemporary case | `dry_run/` (robotics, on the 0.9 script-driven design; evidence for the experts and the rules, **not** a test of 1.1) |
| Post-class integration work list | `integration_work_list.md` |
| Earlier versions | `records_v0_9/`, `records_v1_0/` |
| I-01 evidence from Labs 3–9 | `evidence/cross_lab_label_table.md` |

## Team decision

**Ratification:** D-70 to D-79 were ratified in session on 2026-11-24. D-80 records the 1.1 restructure, which the team agreed after the instructor's directive, as reported by Justin Zhong.

**Orchestration (1.1):**
- **One ChatGPT work agent, no Python.**
  - Its Instructions field holds the master instructions (6,856 of 8,000 characters).
  - Its eight sources are `00_moe_rules.md` and the seven expert harnesses.
- **All seven experts always run**, one at a time, in a fixed order:
  - 01 Creation, 02 Innovation, 03 Promethean, 04 Diffusion, 05 Landscape (intake and pack only)
  - 06 Adoption, reading Diffusion's stage and timing, Promethean's class and weight, and Landscape's stance and gates, verbatim
  - 07 Org Adoption, reading Adoption's action and gates and Landscape's gates
- **No model chooses the routing.**
- **After each expert**, the agent prints the full JSON and one check line.
  - **Hard failure:** one retry; a second failure marks the expert FAILED and fires F-1.
  - **Before 06 and 07:** it prints the exact upstream block each will receive.

**Shared evidence:** a dated source pack, curated at intake, checked and classed by the evidence keeper, and frozen for all seven.

**The one recommendation:** the Adoption Agent's action. The system may only qualify it:
- `PREPARE ONLY` when Org Adoption is not ready for the stage the action executes (F-10)
- every action that starts work goes to the owner (F-11)
- conflicts are shown side by side and never averaged
- vendor selection is always the owner's

**Synthesis:** inside the same agent, after 07.
- **Free prose allowed:** only TRADEOFFS (at most 120 words) and one sentence per conflict row.
- **Support:** each sentence carries an exact quoted expert passage, which the agent checks.
- **On a failed check:** F-7 fires and the prose is attached as unchecked.

**Human authority (unchanged):**
- **Review when flagged:** the named owner reviews whenever any of eleven flags fires, and the agent stops and asks.
- **Accepted by rule:** only a no-start brief with no flag is issued this way, and the owner can reopen it.
- **The agent decides** nothing beyond its quote-backed prose.
- **The owner may override** everything: the action, the conditions, starting despite PREPARE ONLY, and vendor choice. The reason goes in the disposition, never into an expert's output.

## What changed from 1.0, and what it costs (spec §7, `work_agent/codex_notes.md`)
- **Script → master self-check.** The master agent now does by reading what scripts did in 1.0:
  - upstream copying
  - schema and lab checks
  - COUNTS recount
  - F-9 from the intake
  - the support check

  Every check line, upstream block and quote is printed, and the test lead re-checks them on the archived transcript (W-9).
- **Dropped:** SHA-256 fields, run-file naming and the runner (W-12).
- **New limits:**
  - **W-8:** no physical isolation between experts in one conversation
  - **W-9:** the agent checks its own work
  - **W-10:** context length of a full run
  - **W-11:** platform assumptions not yet confirmed (the 8,000-character limit, full reading of the sources, Python off)
- **Test plan:** the cases and criteria are unchanged. Eight criteria now have a changed observation method (marked ⚠), and AC-R3 was added.

## Best evidence (from the Lab 10 dry run on the 0.9 design)
- All seven experts produced valid output, and the upstream reads worked as designed.
- **The central conflict:** the system proposed *Proof of concept*, while Org Adoption said *Not ready* for that stage (no budget, no owner). That conflict is the source of `PREPARE ONLY` + F-10.
- **An accidental same-packet rerun** flipped Innovation ENTREPRENEURSHIP and Promethean WEIGHT (W-1, AC-C4).
- **The ChatGPT critic** returned 17 findings, of which 16 were accepted and CR-1 rejected.
- **The synthesizer** passed every check but credited three experts with requests they never made, which led to the narrowed synthesis kept in 1.1.

This evidence comes from the script-driven design. It supports the experts and the rules, but **1.1 itself has not been run** (W-6).

## Dissent and limits
- **No member dissent was recorded** on 1.0 or on the 1.1 restructure.
- **Recorded alternatives:**
  - the critic's CR-1 ("the owner should always decide")
  - its "drop the synthesizer" alternative
- **Biggest unresolved conflict:** prepare versus start, when the action is sound but the organization is not ready.
- **Criteria most likely to fail:**
  - AC-C4 (rerun stability)
  - in 1.1, also AC-E3 (self-checked quotes) and AC-R3 (one-conversation isolation)

## Roles (D-67)
- Justin Zhong: operator and submitter
- Yuanxiang Zhang: facilitator
- Karuna Srivastava: evidence keeper
- Dian Li: skeptic
- Nini Huang: test-plan owner and PR reviewer

## AI use
- **Justin Zhong** coordinated the work and supplied every team decision, including the agreement to restructure (D-80).
- **Codex** (OpenAI, GPT-6.2-Astra, in a local session) wrote the 1.1 agent instructions:
  - `master_instructions.md`
  - `00_moe_rules.md`
  - `codex_notes.md`

  It worked from a builder brief and the 1.0 records. It made no ChatGPT or network calls.
- **Claude Code:**
  - for 1.1:
    - assembled the seven harness files
    - wrote the builder brief
    - drove the Codex session
    - checked Codex's output (length, coverage, harness identity)
    - updated the spec, diagram, test plan, work list, READMEs and records
  - for 1.0: as recorded in `records_v1_0/README.md`
- **ChatGPT** (Work mode, GPT-6.2 Sol, Light, project MASY-1800) generated the 0.9 critique, the 12 dry-run expert replies and the synthesizer reply. All are saved unedited.

## Handoff to Lab 11
- **Ready to load:** a version-identified work agent, one instructions text plus eight source files.
- **Test material:** three named cases with a test plan frozen before any run.
- **10 work items** (`integration_work_list.md`), starting with setting up the agent (W-L1) and a smoke run (W-L4).
- **Open issues:** I-18, I-30, I-32, I-39, I-40 to I-44.

## Lab 11 (2026-12-01)

The system was tested in Lab 11. The 1.1 test failed (AC-C4, AC-U1). **1.1.1** (D-83) is the demo candidate (D-84), with its limitations kept visible. See `lab11/README.md`.
