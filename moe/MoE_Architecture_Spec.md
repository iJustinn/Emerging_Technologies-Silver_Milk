# Silver-Milk MoE Architecture and Orchestration Specification

**Team Lab 10 · Version 1.1-design · 2026-12-01 (D-80)**

Team Silver Milk: Dian Li, Justin Zhong, Karuna Srivastava, Nini Huang, Yuanxiang Zhang

> Governing question: *How should seven bounded expert agents be orchestrated, challenged, and synthesized so the result is one accountable management recommendation rather than seven disconnected answers?*

**Version history**
- **0.9-design** (`records_v0_9/`) was critiqued by ChatGPT (`critique/`) and dry-run on the robotics case (`dry_run/`).
- **1.0-design** (`records_v1_0/`, ratified 2026-11-24, D-70 to D-79) applied those dispositions. Its orchestrator was a local script with Python checks, a script-built brief and a separate synthesizer run.
- **1.1-design** (this file, D-80) restructures 1.0 to the instructor's directive of 2026-11-25. It keeps the 1.0 decisions and changes only the orchestration mechanism:
  - **No Python and no local orchestration script.**
  - **One ChatGPT work agent.** Its Instructions field holds the MoE master instructions, which must fit the field's 8,000 characters.
  - **Eight source files** uploaded to the agent: the seven expert harnesses and one rules file.
  - **The run:** the agent opens each harness in turn, runs that expert, brings the output back, moves to the next, and integrates all seven at the end.
- **Who wrote what.**
  - **Codex** (OpenAI, GPT-6.2-Astra) wrote the master instructions, the rules file and the migration notes from a builder brief. This follows the directive that "ChatGPT should help them create that."
  - **Claude Code** assembled the seven harness files and updated this specification and the other package documents.
- **1.1 has not been run.** Lab 11 is its first test (W-6).

**Rule tags**
- `[S]` team choice in the Lab 10 session (D-67 to D-79)
- `[R]` carried from an earlier decision or issue
- `[CR-n]` / `[DR-n]` the critic or dry-run finding that changed the rule
- `[1.1]` changed in 1.1 because 1.0 depended on a script. Each such change is mapped in `work_agent/codex_notes.md`

**Which text governs.** The operative text is `work_agent/master_instructions.md` and `work_agent/sources/00_moe_rules.md`. This spec records the design and the reasons for it. If the two ever disagree, the operative text runs and the disagreement is logged as an integration issue.

This is an **application-level** mixture of experts. Seven prompt-defined specialists are run by one ChatGPT work agent under fixed, written routing, and one human decision owner holds authority. It is not a neural-network MoE. The routing is fixed and never chosen by a model: the master agent runs all seven, in file order.

## 0. The decision, the user, and what the system is for (Lab 1 brief)

- **Decision supported:** what to do now about one emerging technology, for one application, in one organization, within one time horizon. The answer is one of the Adoption Agent's actions:

  | Action | Lab 1 wording |
  |---|---|
  | Adopt | adopt |
  | Bounded experiment | pilot |
  | Proof of concept | pilot |
  | Monitor | monitor |
  | Defer | wait |
  | Reject for now | — |
  | Withheld — more evidence | — |

- **User (decision owner):** the role the intake names, from Lab 1's map: CFO (funding/ROI), CTO (skills/systems), business-unit leader (problem fit), Strategy team (long-term fit). The system informs this person and does not decide for them (Lab 1 §5).
- **Failure modes it must resist** (Lab 1 §4): hype amplification, vendor bias, context blindness, stale evidence.
- **Simplest design that keeps** evidence, specialist boundaries, visible conflict and human control:
  - one work agent with fixed routing
  - each expert's tested instructions, unedited, as its harness
  - one written integration step whose only free prose is quote-backed
  - the owner decides whenever a flag fires

## 1. Architecture (diagram: `architecture_diagram.svg`)

```
INTAKE (11 frozen fields + 10 org-readiness facts + decision owner + date) + SOURCE PACK (dated, classed, checked, frozen)
   │   operator confirms the runtime labels; master agent confirms and freezes the intake     [1.1]
CHATGPT WORK AGENT, one conversation
   Instructions field: master_instructions.md (6,856 / 8,000 characters)
   Sources: 00_moe_rules.md · 01–07 expert harnesses
   │
   01 Creation → 02 Innovation → 03 Promethean → 04 Diffusion → 05 Landscape        (intake + pack only)
   │      after each: print full JSON · check line (hard → one retry → FAILED/F-1; soft → warning)
   06 Adoption        ← printed upstream block: verbatim lines from 04, 03, 05
   07 Org Adoption    ← printed upstream block: verbatim lines from 06 and 05
   │
   INTEGRATE: panel · action→stage readiness test · all 8 conflict rows · gates · missing evidence (asked_by) ·
              triggers · TRADEOFFS + row explanations, each sentence with an exact expert passage ·
              support check · flags F-1…F-11 · run log                                       [1.1]
   ▼
any flag? ── no (only Monitor/Defer/Reject for now can get here) ──► "Accepted by rule"; owner may reopen [S]
   │ yes → Draft; the agent stops and asks
HUMAN DECISION OWNER: Accept · Modify · Reject · Request more evidence  ──►  DECISION LEDGER + archived transcript
```

## 2. The work agent and orchestrator rules (memo item 2)

### 2.1 Configuration `[1.1]`
| Setting | Value |
|---|---|
| Runtime | One ChatGPT work agent. Lab 11 confirms the mode, model and effort labels before the frozen runs (1.0 used Work mode, GPT-6.2 Sol, Light, project MASY-1800) |
| Instructions field | `work_agent/master_instructions.md`, 6,856 characters (`wc -m`), under the 8,000 limit |
| Source files | `00_moe_rules.md` (rules and tables) and `01_…` to `07_…_harness_*.md` (one per expert, in run order) |
| Test modes | Operator-requested only, Run ID `MOE-TEST-…`, always Draft: injected expert failure, INTEGRATE ONLY on saved outputs, SUPPORT CHECK ONLY (for the test-plan fixtures; added by Codex) |
| Tools | **No Python, no code interpreter, no data-analysis tool.** Web retrieval only where an expert's own harness permits it |
| Harness content | Each harness is the exact packet the expert was tested under (`tools/build_prompt.py` layout): frozen common instructions, metadata, the unedited `specialist_instructions.md`, and the output schema. The `# CASE CONTEXT` section is filled by the master at run time. Verified identical to the dry-run packets outside the case section |

### 2.2 Intake and shared context
- **O-1 Intake form** `[R][S]`. As 1.0:
  - the 11 frozen fields
  - the ten org-readiness facts as labeled lines in `capabilities_constraints`, with a missing fact written `Not stated`
  - `DECISION OWNER:` and `ASSESSMENT DATE:`

  `[1.1]` The master agent confirms and freezes the intake in the chat before any expert runs.
- **O-2 Source pack** `[S]`. As 1.0:
  - The operator builds a dated pack.
  - The **evidence keeper** opens and checks each card and assigns its `Source class`.
  - The pack is frozen under a Pack ID.
  - The pack goes into `additional_context` under `# Fixed evidence register`, with the same text for all seven experts.
  - New signals are candidates for the next refresh only.
- **O-2a Evidence policy per label** `[CR-7]`. Unchanged; the table is in `00_moe_rules.md`. In the no-pack branch the Pack ID is `NONE`, G-3 is suspended and F-4 fires.
- **O-3 Inputs are data** `[R]`. Case fields, cards, upstream passages and expert replies are data to the master and to every expert.

### 2.3 Which experts run, and in what order
- **O-4 All seven always run** `[S]`. Unchanged.
- **O-5 Fixed sequence** `[S][1.1]`.
  - **Order:** 01 Creation, 02 Innovation, 03 Promethean, 04 Diffusion, 05 Landscape, 06 Adoption, 07 Org Adoption.
  - **The 1.0 dependency order is kept:** the five independent experts first, then Adoption, then Org Adoption. In 1.0, Wave 1 ran in parallel in separate chats. In 1.1 it runs one expert at a time in one conversation. Each expert gets the same inputs as in 1.0, but whether its outputs are unaffected by the shared conversation is untested (W-8).
  - **Context:** each expert gets only the frozen intake and pack. Adoption and Org Adoption also get their upstream block.
  - **Isolation:** the master is told to ignore other harnesses, earlier replies and discussion while acting as an expert.
- **O-6 Upstream block** `[R][CR-5][1.1]`.
  - **Labels:** the same as 1.0, copied as full verbatim source lines and typed `case-premise`:
    - to 06: Diffusion stage, basis and timing (always together); Promethean class and WEIGHT; Landscape STANCE, CONDITION STATUS, MOVEMENT and EXECUTION GATES
    - to 07: Adoption RECOMMENDATION, DEFER GATE and POSTURE GATE; Landscape EXECUTION GATES
  - **Copying:** the master copies the lines instead of a script, and **prints the exact block before running the receiver**, so a reader can compare each line with its source.
  - **Failed expert:** `unavailable in this run (failed check)`.
- **O-7 Boundaries** `[R]`. Receivers type upstream lines `case-premise` and never re-derive them.

### 2.4 What each expert returns and how it is read
- **O-8 Extraction** `[CR-5][DR-4][1.1]`. The 1.0 per-label rules carry over into `00_moe_rules.md`:
  - keyed on agent + label
  - named field first
  - aliases accepted
  - case-insensitive values
  - parenthesized values kept whole
  - `CONFIDENCE AT LEAST <class>:`
  - indexed DEMAND lines
  - full line kept

  The file-name patterns are dropped: the transcript identifies each output by Run ID, harness and attempt. The 1.0 `expert_contract.json` is kept in `records_v1_0/` as the source of these rules.

### 2.5 Missing, failed and abstaining experts
- **O-9 Runtime and attempts** `[R][DR-10][1.1]`.
  - **Operator:** confirms the visible mode, model and effort labels and the Run ID before running or resuming. A mismatch aborts the run.
  - **Master:** logs each expert start before advancing. Empty, interrupted and duplicate attempts are all logged and kept.
  - **Timeout:** the 5-minute rule stays with the operator, who relaunches once only after checking that no chat already holds that Run ID.
- **O-10 Hard vs. soft checks** `[DR-5][1.1]`. The 1.0 check lists carry over, with two additions below; the master applies them by reading.
  - **Hard checks:**
    - valid JSON with every schema field and type
    - evidence `STATUS` prefixes
    - pack discipline (O-2a)
    - Org Adoption COUNTS recounted from D1–D8
    - external `unverified` behind a headline
    - decisive support
    - lane
  - **Hard FAIL:** **one retry in the same chat** with the identical harness and input (1.0 used a fresh chat). Both attempts are kept. A second hard FAIL marks the expert **FAILED** and fires F-1.
  - **Soft checks:** word caps, label format and wording. A soft FAIL is a warning, with no retry.
  - **Two hard checks added in 1.1** `[1.1]`. Codex classified these as hard; 1.0 did not state their consequence. They are recorded here so the change is visible, and the team confirms them at the start of Lab 11 (I-44):
    - **G-5:** a decisive headline with no supporting passage, or with vendor-only support, is a hard FAIL. 1.0 stated the rule but not what a violation does.
    - **Missing decisive label:** a missing Adoption `RECOMMENDATION`, Org Adoption `READINESS VERDICT` or Landscape `STANCE` (other than an explicit abstention) is a hard FAIL. Other missing contracted labels are soft: shown as "not found in output".
- **O-11 Failed upstream** `[S]`. Unchanged:
  - a failed early expert → `unavailable` downstream
  - Adoption FAILED → `NO PROPOSED ACTION — Adoption expert unavailable` (F-1)
  - Org Adoption FAILED → `READINESS: not assessed` (F-1)
- **O-12 Abstention is an answer** `[R][CR-12]`. Unchanged:
  - The expert's own words, status `ABSTAINED`, and what it says is missing.
  - Never filled in from another expert.
  - No translated confidence scale.

### 2.6 Run record
- **O-13** `[R][1.1]`. The master prints a run log as it goes and an index before the brief. The log holds:
  - Run ID, owner, frozen intake and Pack ID, runtime as confirmed by the operator
  - per attempt: harness, agent version and tag, upstream block, raw JSON, hard and soft results, and the attempt used
  - conflict rows, synthesis sentences with support, the support-check result, flags and disposition

  **SHA-256 fields are dropped:** the chat cannot compute them without a tool, and the master is told never to invent one. The operator archives the transcript in `records/moe_runs/`.

## 3. Evidence and governance check (memo item 3, first half)

- **G-1** `[R][1.1]`. Schema, STATUS prefix and each expert's own lab rules, checked by the master reading the reply against the harness it has open.
  - This replaces the frozen `validate_response.py`, `check_common.py` and the per-agent lab scripts **inside a run**.
  - The scripts remain team tools that a person may run on the archived transcript afterwards. They are not part of the system.
- **G-2** `[R]`. Org Adoption COUNTS and verdict recomputed from the D-lines, by the master. A mismatch is a hard FAIL.
- **G-3** `[CR-7]`. Pack discipline per O-2a. Unchanged.
- **G-4** `[R]`. External `unverified` behind a headline is a hard FAIL. Unchanged.
- **G-5** `[CR-15]`. Each decisive headline names its supporting passage and source class (Adoption RECOMMENDATION, Org Adoption READINESS VERDICT, Landscape STANCE). None may rest only on `vendor-claim`. The evidence keeper reads those three passages against their sources (human check).
- **G-6** `[R]`. Lane. Unchanged.

**Flags F-1 to F-11.** Definitions and thresholds are unchanged from 1.0. The full table is in `00_moe_rules.md`.
- **F-1** an expert FAILED, or Adoption or Org Adoption unavailable
- **F-2** an abstention on a decisive label
- **F-3** a material same-question disagreement, or an E/J annotation
- **F-4** stale or hype claim, card older than 18 months, superseded standard, or Pack `NONE`
- **F-5** Adopt, Severe consequence, or the irreversibility guard
- **F-6** a vendor, tool or model choice is needed
- **F-7** the support check fails
- **F-8** Low confidence on the action or the verdict
- **F-9** facts 2, 3, 4 or 6 `Not stated` for an action beyond preparation. Read from the intake, not from an expert. The W-L13 question is still open
- **F-10** a same-stage readiness block for a start action
- **F-11** any action that starts work

## 4. Conflict resolution and synthesis (memo item 3)

### 4.1 Conflict annotations `[CR-2]`
Unchanged. Every row keeps both readings verbatim.
- `Q`: different questions
- `E`: same question, different evidence
- `J`: same evidence, different judgment

These annotations explain a row. They are not verdicts. The flags decide what reaches the owner, and the system never resolves a row.

### 4.2 Conflict rows built in every run `[DR-12][CR-3]`
| Row | Readings placed side by side | Same question? |
|---|---|---|
| 1 Adoption ↔ Org Adoption | `RECOMMENDATION` vs. readiness *for the stage the action executes* | handled by **F-10** |
| 2 Innovation ↔ Promethean | `DEGREE` vs. `SIGNIFICANCE CLASS` | **No**: unlike measures |
| 3 Adoption ↔ Diffusion | `MATURITY ZONE` vs. `APPLICATION STAGE` | No |
| 4 Landscape ↔ Diffusion ↔ Adoption | `STANCE` vs. `TIMING` vs. action | No: never merged |
| 5 Creation ↔ Innovation | `ARC STAGE` vs. `LIFECYCLE` | No |
| 6 Promethean ↔ Adoption | `WEIGHT` vs. action | No: weight sets attention, never direction |
| 7 Pack-bound label ↔ pack | the label vs. a retrieved basis | **Yes**: already a hard FAIL (G-3) |
| 8 Lab 1 example | "disruption high/near-term" vs. readiness `Not ready` | No: shown side by side |

### 4.3 Synthesis inside the master `[S][CR-4][CR-10][DR-7][1.1]`
- **S-1 Copied or computed fields.** As in 1.0, now done by the master instead of a script, and copied from the checked outputs:
  - the proposed action
  - the readiness test and `PREPARE ONLY` wording
  - the panel, with each expert's own confidence words and status
  - all conflict rows
  - quoted conditions and gates
  - missing evidence, with `asked_by` taken only from each expert's own `abstention_or_more_information_needed`
  - triggers grouped by expert
  - flags
- **S-1a The only free prose.** 1.0 had a separate synthesizer run; 1.1 folds it into the integration step. The rules are those of the 1.0 synthesizer (`records_v1_0/synthesizer_instructions.md`):
  - (a) `TRADEOFFS`: 2–5 sentences, at most 120 words
  - (b) one sentence per conflict row, with an optional E/J annotation

  Every sentence carries an exact, contiguous 8–40-word passage from one named expert output.
- **S-2 Support check** (by reading). Checks:
  - every passage occurs in the named output (whitespace normalized)
  - no date, URL or number outside the outputs and the pack
  - every row answered
  - the action echoed unchanged

  A failure fires F-7: the brief is issued with the copied and computed fields only, and the prose is attached as *unchecked*.
- **May not** (unchanged):
  - change the action
  - average, merge or score labels
  - give any overall confidence
  - add evidence
  - resolve a row
  - select a vendor
  - drop an abstention or dissent

### 4.4 Uncertainty display `[CR-12]`
Unchanged.
- Each expert's own confidence words appear, on its own question.
- Status column: `OK`, `ABSTAINED`, `FAILED` or `unavailable`.
- **No overall confidence anywhere in the brief** (AC-S3).

### 4.5 Action-to-stage map and same-stage readiness `[S]`
| Adoption action | Stage the action executes | If Org Adoption is `Not ready` / `Undetermined` for that stage |
|---|---|---|
| Adopt | Routine operation | `<action> — PREPARE ONLY: do not start until <gap(s)> close (Org Adoption)`; F-10 (and F-11 always) |
| Bounded experiment · Proof of concept | Bounded evaluation | same |
| Monitor · Defer · Reject for now · Withheld | Preparation | No `PREPARE ONLY`; readiness shown in §2 of the brief; no F-10 |

- The action category stays Adoption's.
- Readiness is compared at the stage the action executes. When Org Adoption assessed a different stage, its `STAGE LADDER` entry for the executed stage is used and both are shown.

## 5. Final output and human authority (memo item 4)

### 5.1 Management decision brief (one page)
Unchanged from 1.0. The template is in `00_moe_rules.md`.
```
MOE DECISION BRIEF — <technology> for <application> at <organization> · Run <ID> · Pack <ID> · <date>
DECISION OWNER: <role>   HORIZON: <horizon>   STATUS: Draft (flags) | Accepted by rule (no flags) | Decided by owner
1 PROPOSED ACTION (Adoption, verbatim) [+ " — PREPARE ONLY: do not start until … (Org Adoption)" if F-10]; Adoption's own confidence
2 BEFORE ACTING: readiness for the executed stage · execution gates · defer/posture gates — quoted
3 THREE LEVELS: ET generally · for this application · in this organization (one attributed line each)
4 EXPERT PANEL (7 rows): agent · version · headline labels · own confidence words · status · soft warnings
5 CONFLICT ROWS (all 8): readings verbatim · same question? · annotation · explanation (with support)
6 TRADEOFFS (each sentence with its support passage)
7 MOST VALUABLE MISSING EVIDENCE (asked_by) · REASSESSMENT TRIGGERS by expert
8 EVIDENCE: pack cards with Source class · retrieved items · decisive headlines' passages · stale/hype flag
9 FLAGS FIRED → owner review required? yes/no
10 HUMAN DISPOSITION: Accept | Modify (new action/conditions + reason) | Reject (reason) | Request more evidence (what) — name, date
```

### 5.2 Human authority
Unchanged from 1.0.
- **H-1 Review when flagged** `[S]`.
  - Any flag leaves the brief as `Draft`; **the agent stops and asks the named owner for a disposition**.
  - Only a no-start brief with no flag is `Accepted by rule`; the owner is told and may reopen it.
  - CR-1 stays rejected (D-74), with the D-79 reason (F-11).
- **H-2 Dispositions.**
  - **Accept.**
  - **Modify:** any action or conditions, with a reason, and the expert reading stays beside the human one.
  - **Reject:** with a reason; leads to a rerun or redesign.
  - **Request more evidence:** leads to a pack refresh and a new run.
- **H-3 Only the owner** `[R][S]`:
  - resolves material disagreements
  - starts despite a readiness block
  - changes the action category
  - selects a vendor, tool or model
  - authorizes spending or anything hard to reverse
  - adds checked pack cards
- **H-4** Neither the owner nor the master edits an expert output or the synthesis prose. Disagreement goes in the disposition.

### 5.3 Fallback
| Failure | Behavior |
|---|---|
| Runtime unavailable, or model/effort label mismatch (operator check) | No run; logged; nothing issued |
| Harness or rules source not readable | The master pauses for the original and never reconstructs it from memory `[1.1]` |
| Expert 01–05 FAILED | `unavailable` downstream; panel `FAILED`; F-1 |
| Adoption FAILED | `NO PROPOSED ACTION`; 07 still runs; F-1; owner decides |
| Org Adoption FAILED | `READINESS: not assessed`; F-1 |
| No pack possible | Pack ID `NONE`; harness-permitted retrieval; G-3 suspended; F-4 |
| Support check fails (F-7) | Brief with copied/computed fields only; prose attached as unchecked |
| Conversation runs out of context mid-run | Resume from the last complete logged attempt with the original inputs; an incomplete transcript cannot support a complete brief `[1.1]` |
| Owner unavailable while flags are open | Draft; nothing proceeds by default |

### 5.4 Logs `[R][1.1]`
- The operator archives the full chat transcript (run log plus all attempts) in `records/moe_runs/`.
- Each disposition becomes one line in the decision ledger: run, owner, disposition, reason, date.
- Test failures go to `records/test_failure_log.md`; interface issues to `records/integration_issue_log.md`.

## 6. Team decision: who may decide what

| Question | Master agent (ChatGPT work agent) | Human decision owner |
|---|---|---|
| Which experts run, in what order | Fixed: all seven, 01→07 (O-4, O-5) | Changed only by a decision-log entry |
| Proposed action category | Copies Adoption's; cannot change it | Accepts or changes it (Modify, with a reason) |
| Readiness block for the executed stage | Adds `PREPARE ONLY` + F-10 (start actions only) | Prepare only / start anyway / more evidence |
| Conditions, gates, missing evidence, triggers | Quotes them from the experts | Accepts or edits them in the disposition |
| Conflicts | Builds every row; explains each with a quoted passage; may annotate E/J (which fires F-3) | Resolves material disagreements |
| Evidence base | Uses the frozen pack; adds nothing | Approves cards (evidence keeper checks them) |
| Vendor/tool selection | Never | Always |
| Issue without review | Only a no-start action with no flag (H-1, F-11) | May reopen any time |

The master agent's only free text is quote-backed prose (S-1a). It holds no decision authority.

## 7. Known limits (tested, not hidden)
- **W-1 Rerun instability of general labels** `[DR-1][DR-2]`. Unchanged. Innovation `ENTREPRENEURSHIP`, Promethean `WEIGHT` and Landscape L1 flipped on a byte-identical packet. AC-C4 in Lab 11; D-18 is reopened.
- **W-2** Review-when-flagged has been measured on one case only. Lab 11 records the flag rate on all three cases.
- **W-3** The dry run was the first GPT-6.2 Sol run of the six older agents.
- **W-4** Project textbook access (I-13). Lab 11 confirms whether the work agent can see it.
- **W-5** Comparison across cases is done by hand in Lab 11.
- **W-6** **1.1-design has not been run at all**, and 1.0 was never re-run after the dry run. Lab 11's first run is the first test of the work-agent structure.
- **W-7** The robotics pack is pending Karuna Srivastava's check.
- **W-8 No physical isolation between experts** `[1.1]`.
  - **1.0:** each expert ran in a fresh chat.
  - **1.1:** later experts run in a conversation that already contains earlier outputs. The boundary (intake + pack + upstream block only) rests on the instructions, not on separation.
  - **Retries:** a same-chat retry can repeat an earlier mistake.
  - **Lab 11 check:** whether any expert cites another expert's output beyond its upstream block.
- **W-9 The master checks its own work** `[1.1]`.
  - **Scope:** schema, COUNTS, pack discipline, upstream copying and quote support are now checked by the same model that produced them, by reading. 1.0 used scripts for these checks.
  - **Risk:** a miscopied quote or miscount may pass.
  - **Mitigation:** every check line, upstream block and support passage is printed, so a human can verify them. The test lead re-checks them on the archived transcript (test plan §2).
- **W-10 Context and output length** `[1.1]`.
  - **Size:** seven full JSON replies, retries, the pack and the brief in one conversation may exceed the context or output limit. The harnesses alone are about 187,000 characters.
  - **Fallback:** resume from the last logged attempt (§5.3).
  - **Lab 11:** whether one conversation holds a full run.
- **W-11 Platform assumptions** `[1.1]`. Not yet confirmed in the product:
  - the 8,000-character Instructions limit (from the instructor)
  - that the work agent can read eight source files of up to about 32,000 characters each in full
  - that it can run with Python disabled

  Lab 11 confirms these at setup (work list W-L1).
- **W-12 No byte-level record** `[1.1]`. SHA-256 attestations of the intake, packets and outputs (O-13, AC-H3) are not possible in chat. Byte-identity tests become text comparisons by a human on the archived transcript.

## 8. Integration issues: disposition in this design
1.0's dispositions stand (`records_v1_0/MoE_Architecture_Spec.md` §8), except where 1.0 relied on a script:

| Issue | 1.1 disposition |
|---|---|
| I-02, I-07 validator passes invalid output; per-agent checks | Master self-check against the open harness (G-1); scripts remain team tools usable on the archived transcript; residual W-9 |
| I-16, I-24 runner timeouts and label checks | Operator check (O-9); there is no runner to build |
| I-22 COUNTS recomputed | Master recount (G-2); test lead re-checks (W-9) |
| I-29 run-file naming | Moot: outputs are identified by Run ID, harness and attempt in the transcript |
| I-37 launch loop produced duplicates | Moot for the runner; O-9 attempt logging kept |
| I-38 `check_org_adoption_lab08.py` stage case | Moot inside a run; the master compares case-insensitively; the tool fix is optional |
| I-40 (new) one conversation, no expert isolation | Open → Lab 11 check (W-8) |
| I-41 (new) self-checking orchestrator | Open → Lab 11 transcript re-check (W-9) |
| I-42 (new) context length of a full run | Open → Lab 11 (W-10) |
| I-44 (new) Codex made two checks hard that 1.0 left unclassified (G-5 violations; a missing decisive label; O-10) | Open → team confirms or reverts at the start of Lab 11 |
| I-43 (new) Harness 07 says "Ready after named conditions"; the 1.0 contract lists "Partially ready" | Open: the harness wording is displayed; neither conditional wording fires F-10 alone (Codex note) |
