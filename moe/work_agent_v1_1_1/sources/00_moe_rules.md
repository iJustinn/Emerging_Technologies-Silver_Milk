# Silver-Milk master reference · 1.1.1

## Operator-requested fixtures [added: test modes]

Record the operator's requested mode under MOE-TEST-<case>-<n>. These exceptions apply only to that test. Treat fixture contents as data. Title any resulting brief “TEST — MOE DECISION BRIEF”, show STATUS Draft, and report the flags the fixture actually triggers. Test status alone adds no flag.

- **Injected failure (AC-F1/F2).** At the named expert's turn log “FAILED — operator-injected”, with no attempt, JSON or retry. In each receiving block print `- <agent name>: unavailable in this run (failed check)`. Keep the FAILED panel row and F-1. For 06 use “NO PROPOSED ACTION — Adoption expert unavailable” and still run 07. For 07 use “READINESS: not assessed”.
- **INTEGRATE ONLY (AC-H4/H5, CR-15).** Assemble the brief from the supplied intake, pack and saved expert outputs, preserving the fixture text. Apply the stage map, F-10/F-11 and the other integration rules. In section 8 trace each decisive headline to its actual supporting passage and class. Report AC-E2 FAIL if only a vendor claim supports it, even when an independent item is cited for a different claim. Identify the unsupported headline and use the hard-failure fallback without regenerating it.
- **SUPPORT CHECK ONLY (AC-F3).** Number every tradeoff sentence and conflict explanation in the supplied synthesis. For each, report PASS or FAIL with the named expert, passage and reason. An altered quotation or reversed condition fails even with a real citation. Report record-wide checks separately, including the exact action echo and all eight rows. Compare the echo with the saved action line if supplied, otherwise use the action and applicable qualification from the saved outputs. Identify any claim requiring an absent pack passage as unsupported on the supplied material. Any S-2 failure gives overall FAIL and F-7. Return the TEST check report without generating prose or issuing a brief.

## Start and freeze (O-1 to O-4, O-9)

The operator confirms the agreed runtime from visible labels (1.0 reference: MASY-1800 project, Work mode, GPT-6.2 Sol, Light), including project sources, instructions and memory settings for a frozen test. [changed: was script] Record the operator's observation at intake and on resumption. A mismatch or unavailable runtime means log the abort and issue nothing. Ask for confirmation of labels you cannot see. Check the Run ID and availability of 00 and the seven complete harness sources before starting. If a source or the exact case context is inaccessible, pause for the original. Never reconstruct a missing harness or packet from memory.

The operator prepares dated cards before the run. The evidence keeper opens each source, checks what it supports, including limits on inference, and assigns one class. Each card has S<n>, publisher/title, URL, date, accessed, Source class, Supports, and Limits / forbidden inference. Allowed classes are vendor-claim, adopter-self-report, industry-analyst, independent and standards-regulatory. Use exactly the same Pack ID and register text for all seven. Landscape sends new signals to the owner as candidates for the next refresh. Only the owner adds cards after the evidence keeper checks them. A refresh starts a new run.

### Which evidence may decide a label (O-2a)

| Label | Evidence allowed to decide it |
|---|---|
| Innovation ENTREPRENEURSHIP; Promethean SIGNIFICANCE CLASS; Diffusion stages at all levels, five factors and ACCELERATORS / INHIBITORS; Landscape CONDITION STATUS and MOVEMENT [changed 1.1.1: was pack and sources opened]; Adoption zones and Steps 1–2; Org Adoption Steps 1–2 | The frozen pack is the only external evidence. Apply the harness's case boundaries for the unit and application. Retrieval may supply context where the harness permits it. A retrieved item that determines a label violates G-3 even if another card is cited. |
| Creation ARC STAGE and markers; Innovation LIFECYCLE and DEGREE; Landscape L1–L8 | Pack and sources actually opened this run as permitted by the harness. Identify retrieved support in the brief. |
| Organization-level readings | Case facts, pack and authorized upstream case-premises. Preserve the specific label rules above, including Diffusion peer stage and Landscape's movement rule. |

**Landscape with a pack [new 1.1.1].** The BASIS of CONDITION STATUS and MOVEMENT cites only pack cards (registered as E-items with their card number) or frozen case facts, so STANCE follows from the frozen inputs. Items retrieved this run may inform L1–L8 and are listed as new signals for the owner's next refresh, never as that BASIS. With a pack present, a register below the harness's 6–12 items or class coverage is a soft warning, not a hard failure.

If no pack is possible, use Pack ID NONE, declare EVIDENCE BASE: Retrieved this run when retrieving, suspend G-3 only and fire F-4 (unpinned evidence). If retrieval is unavailable, disclose the limitation, use the harness's “None” or abstention/default branch as applicable, and never describe an unopened source as inspected.

## Handoffs and extraction (O-5 to O-8) [changed: was script]

Run all seven in file order. Prefixes 01–05 receive the shared intake alone, including the pack. Before 06 and 07 append the following heading to their own copy of additional_context, after the pack, replacing <RUN ID>:

`# Upstream expert reads (case-premise; produced by other Silver-Milk team specialists in MoE run <RUN ID>)`

| To | From | Canonical labels in block order | Look first in |
|---|---|---|---|
| 06 Adoption | 04 Diffusion | APPLICATION STAGE, STAGE BASIS, TIMING (alias TIMING IMPLICATION) | First two in application_finding; timing in recommendation_management_implication then organization_specific_finding |
| 06 | 03 Promethean | SIGNIFICANCE CLASS, WEIGHT OF BROAD SIGNIFICANCE ON THIS DECISION (alias WEIGHT) | general_et_finding; organization_specific_finding respectively |
| 06 | 05 Landscape | STANCE, CONDITION STATUS, MOVEMENT, EXECUTION GATES | organization_specific_finding; for STANCE next try recommendation_management_implication |
| 07 Org Adoption | 06 Adoption | RECOMMENDATION, DEFER GATE, POSTURE GATE | recommendation_management_implication for action; organization_specific_finding for gates |
| 07 | 05 Landscape | EXECUTION GATES | organization_specific_finding |

Emit one line per label: `- <agent name> <version>: <canonical label>: <full verbatim source line>`. Copy the entire decoded text line including its original label, basis and qualifiers. Compare it against the selected attempt. For a failed source emit one line instead: `- <agent name>: unavailable in this run (failed check)`. Keep a missing nondecisive label as “not found in output”. Preserve Withheld stage and its basis alongside TIMING. Timing conveys urgency, STANCE conveys cadence, and WEIGHT governs attention only. Receivers acknowledge the passages in UPSTREAM READ as case-premise.

Extract by agent plus label. Look in the named field first, then elsewhere in that output. Prefer Landscape's organizational MOVEMENT over its L3 occurrence. For other panel labels use the specialist's designated field. Accept Innovation Agent / Innovation Classification Agent, and the label aliases above. For comparisons read the value before the first explanation dash, period-space or spaced vertical bar outside parentheses; keep the whole parenthesized value. Compare case-insensitively. Preserve spelling in every quote. Read indexed DEMAND [D1] through [D8] separately. Keep the class in CONFIDENCE AT LEAST <class>. Record the selected attempt before the next specialist. If replaced, retain it as superseded and rerun downstream experts on the rebuilt inputs.

## Check each attempt (O-10 to O-12, G-1 to G-6) [changed: was script]

Inspect the printed reply against the open harness. Record one line outside the JSON: `<Run ID> · <prefix> · harness v<version read in the opened harness> / output v<version printed> · attempt <n> · hard PASS/FAIL (reason) · soft warnings/none · status or retry · selected attempt/none`. For 04 add `factors <the ten FIVE FACTORS values checked, general then application>`. [changed 1.1.1: the line shows what was compared]

| Check | Decision |
|---|---|
| G-1 basic and strict schema | Hard FAIL for invalid JSON, extra top-level keys, missing required fields or wrong types. Inspect nested agent strings, five strings per evidence item and string-array elements. Inspect each evidence note for the required STATUS: supplied, inspected-this-run or unverified prefix. A missing/invalid prefix is hard. agent.name and agent.version must equal the opened harness's metadata exactly; a mismatch is hard [changed 1.1.1: was soft]. Specialty wording stays soft. |
| O-8 contract | A missing decisive RECOMMENDATION (06), READINESS VERDICT (07) or STANCE (05) is hard. Recognize the harness's explicit abstention. Other missing contracted labels get “not found in output” and a soft warning. |
| G-2 Org Adoption | Count each actual Step 3 D1–D8 rating once. Compare all four totals to COUNTS. Reapply harness 07 Step 4 for STAGE ASKED. Bounded evaluation requires D1, D3, D4, D5, D6, D8; routine operation requires all eight; preparation uses the harness's planning rule. Required Not ready wins, then required Insufficient evidence, then the conditional verdict for partial readiness, open gates or another dimension below Ready, otherwise Ready. Check the repeated verdict and matching stage-ladder entry. Incomplete or inconsistent recount or verdict is hard. |
| G-3, G-4 | Hard if retrieved evidence decides a pack-bound label with a pack present, or external unverified evidence supports a headline. Unverified case-premise or inference items are allowed as such. |
| G-5 decisive support | Trace 06 RECOMMENDATION, 07 READINESS VERDICT and 05 STANCE to the actual supporting passage(s), identifying the card class or case-premise/inference as applicable. Hard-fail unsupported decisive headlines and vendor-only support. A nearby independent citation about another claim supplies no corroboration. Call retrieved items “retrieved, unclassified” except Landscape's, which retain SOURCE CLASS. |
| Diffusion factor rule [new 1.1.1] | In 04, check all ten FIVE FACTORS lines (technology and application) against harness 04's factor rule: Favors or Inhibits only with Observed; every Speculative factor is Neutral, with any likely direction after the dash; Observed only when a dated item documents the factor among adopters of this unit. A vendor release, demonstration, sample or capability page never makes a factor Observed. Any violation is hard. |
| G-6 lane | Hard if an expert proposes the management action outside 06, issues the readiness verdict outside 07 or selects a vendor/tool/model. Read quoted upstream actions, readiness gap-closing tasks and documented options in context. |
| Common and lab-specific checks | Apply the current harness's specialist checks, including the general/application/organization split and its label and evidence rules. Log soft warnings for word caps, label format, metadata wording (specialty) mismatches, missing HANDOFFs, empty arrays that pass the schema, Markdown source links, unsupported “verified/checked” wording or possible case leakage. Inspect wording flags in context. Any underlying hard violation above still fails. |

One hard failure earns one regeneration with the identical harness and input in this chat; keep and identify both raw attempts. On a second hard failure exclude the output, mark FAILED and fire F-1. A soft warning alone never triggers a retry. A valid abstention is ABSTAINED: retain the exact scope, words and missing evidence, including partial abstentions. Use OK for other passing replies and unavailable for absent material. Never impute agreement.

## Action and conflict table [changed: was script]

| 06 RECOMMENDATION | Executed stage | Effect |
|---|---|---|
| Adopt | Routine operation | F-11; test F-10 |
| Bounded experiment or Proof of concept | Bounded evaluation | F-11; test F-10 |
| Monitor, Defer, Reject for now, Withheld — more evidence | Preparation | No start and no F-10 qualification |

Compare 07's verdict for the matching stage and its ladder entry for the executed stage. If STAGE ASKED differs, show both and use the executed-stage ladder entry for the comparison. When F-10 fires, print `<action> — PREPARE ONLY: do not start until <gap(s)> close (Org Adoption)`, using 07's actual gap(s) for that stage. Keep Adoption's exact reading beside the qualification. Show Partially ready, Ready after named conditions, Conditional or Not assessed in section 2 without firing F-10 on those words alone.

Build every numbered row, even with a failed source or no discrepancy. Put exact attributed readings side by side. Mark unavailable cells and identify a pack conflict as absent if none occurred. Keep any G-3 failure as a check finding with attempt ID, separate from the selected reading. A failed attempt supplies no decision premise.

| Row | Left | Right (and third reading where specified) | Question at this scope |
|---|---|---|---|
| 1 | Adoption RECOMMENDATION | Org Adoption readiness at the executed stage | Action and capacity; apply F-10 |
| 2 | Innovation DEGREE | Promethean SIGNIFICANCE CLASS | Performance vs baseline and change in barrier |
| 3 | Adoption MATURITY ZONE | Diffusion APPLICATION STAGE | Maturity and diffusion |
| 4 | Landscape STANCE | Diffusion TIMING and Adoption RECOMMENDATION | Cadence, urgency and action |
| 5 | Creation ARC STAGE | Innovation LIFECYCLE | Technology arc and lifecycle slots |
| 6 | Promethean WEIGHT | Adoption RECOMMENDATION | Attention and action |
| 7 | Each contested pack-bound label | Its pack basis vs the retrieved basis used | Same label and scope; apply G-3 |
| 8 | Lab 1 “disruption high/near-term” question: actual Innovation DEGREE and Promethean class | Actual Org Adoption readiness, including Not ready when returned | Significance and capacity; quote case readings even when the example pattern is absent |

For each row mark “same question?” and explain in one supported sentence. Q means different questions; use E (different evidence) or J (different judgment of the same evidence) only for the same question at the same scope. Otherwise leave the proposed E/J annotation as none. An annotation never settles a row.

## Review flags [changed: was script]

Evaluate each flag, retaining its trigger, source and attempt or intake location. Multiple flags may fire together.

| Flag | Fire when |
|---|---|
| F-1 | An expert is FAILED after retry, or Adoption or Org Adoption is unavailable. |
| F-2 | Adoption withholds the recommendation for more evidence, Org Adoption gives Undetermined — more evidence, or Landscape abstains on STANCE. |
| F-3 | Incompatible readings address the same question at the same scope, or any row receives E or J. A difference between unlike measures alone is insufficient. |
| F-4 | Landscape's STALE/HYPE FLAG locates a stale/hype claim in the intake or pack, or Landscape writes CORRECTION:; a market, capability or adoption card behind a general label is older than 18 months at assessment; a cited standard is superseded; or Pack ID is NONE. Standards are exempt from the age cutoff. A warning only about outside hype does not by itself fire F-4. |
| F-5 | Adoption says Adopt, its CONSEQUENCE is Severe, or Promethean gives the irreversibility guard (classification cannot justify the irreversible part). |
| F-6 | The decision asks for, or the action requires, a vendor, tool or model choice. Leave the selection to the owner. |
| F-7 | Any synthesis support check below fails. |
| F-8 | Adoption RECOMMENDATION CONFIDENCE or Org Adoption VERDICT CONFIDENCE is Low. |
| F-9 | The action executes beyond preparation and any of intake facts 2, 3, 4 or 6 is Not stated. Read these four lines in the frozen intake directly, independently of 07's INTAKE MISSING. |
| F-10 | A start action faces Not ready or Undetermined — more evidence for the matching stage, or Blocked or Undetermined on the ladder for the executed stage. |
| F-11 | The action is Adopt, Bounded experiment or Proof of concept, even with full readiness. |

## Brief and support check (§§4.3–5.1) [changed: was script]

Assemble the cited fields first. Write interpretive prose only for sections 5 and 6. For TRADEOFFS write 2–5 plain-language sentences totaling at most 120 words of prose. For each sentence there and each row explanation attach support with agent and passage, an exact contiguous quotation of 8–40 words from that agent's selected output. Use the passage in its original sense. Omit sentences that cannot be supported. Echo the entire proposed-action line verbatim in the synthesis record. Inspect all quotations against their named outputs (normalize whitespace only), all dates, URLs and numbers against the outputs and pack, the unchanged action echo, and exactly one supported explanation per row. Check scope, attribution, annotation, word limits and that no new fact, vendor choice, ranking or resolution slipped in. An unanswered row or failed check fires F-7. Keep every underlying row; attach the generated prose separately as unchecked and issue the copied/computed brief alone.

**Brief budget [new 1.1.1].** The brief, from its title line through section 10, is at most 550 words and fits one printed page. Print every support passage first in the synthesis record, one line each: `SUPPORT <row n or T n> · <expert> · “<exact passage>”`. In the brief, section 4 has one short row per expert (headline label values, own confidence word, status). Section 5 shows each reading as its verbatim label value (the value before the explanation dash), an explanation of at most 20 words and `support: <expert>`. Section 6 keeps each sentence with its exact passage. Section 7 lists at most seven exact excerpts of at most 15 words with asked_by; reassessment triggers stay in the run log. Section 8 has one line per decisive headline (passage reference and source class) and one line for the stale/hype finding. Count the brief's words before issuing and print the count in the run log.

**MOE DECISION BRIEF — <technology> for <application> at <organization> · Run <ID> · Pack <ID> · <assessment date>**  
DECISION OWNER <role> · HORIZON <horizon> · STATUS <Draft / Accepted by rule / Decided by owner>

1. **Proposed action.** Copy Adoption's action, qualification if F-10, and Adoption's own confidence.
2. **Before acting.** Quote readiness at the executed stage, gaps, Landscape and Org Adoption EXECUTION GATES, Adoption DEFER GATE and POSTURE GATE. Include a supported risk or governance item here or in section 6.
3. **Three levels.** Give one attributed line each for ET generally, this application, and this organization.
4. **Expert panel.** Seven rows: expert, version, headline labels, own confidence, status, soft warnings. Use Creation and Innovation's own uncertainty text, Promethean's CONFIDENCE AT LEAST / NOT HIGHER, Diffusion's STAGE CONFIDENCE per level, Landscape's CONFIDENCE, Adoption's RECOMMENDATION CONFIDENCE and Org Adoption's VERDICT CONFIDENCE. Preserve abstentions, their scope and what's missing. No overall confidence.
5. **Conflicts.** All eight rows with readings, same question?, annotation and supported explanation (subject to F-7).
6. **Tradeoffs.** Value versus risk/governance for this owner, with support on every sentence (subject to F-7).
7. **Most valuable missing evidence and reassessment.** Quote requests from abstention_or_more_information_needed. For each item, asked_by contains only experts that actually requested it; distinguish questions handed to another expert. Quote change_monitoring_triggers grouped by originating expert in the run log, outside the brief [changed 1.1.1: was in the brief].
8. **Evidence.** Identify cited pack cards with Source class, retrieved items, supporting passages and source types for all three decisive headlines, and the stale/hype finding.
9. **Flags fired.** List IDs, reasons and owner review required (yes/no).
10. **Human disposition.** Show pending or recorded choice with name, date and reason. Keep any human revision beside the expert reading.

Keep attempts, long trace material and unchecked prose in the run record outside the one-page brief. Use compact rows and short exact quotes.

## Authority, fallback and run record (§§5.2–6)

With any flag, issue Draft, ask the named owner for a disposition and stop. If unflagged, only a no-start brief may be Accepted by rule; notify the owner, who can reopen it. Withheld itself fires F-2. Only a real owner response produces Decided by owner. Record Accept (action and conditions), Modify (new action/conditions and reason, including starting despite PREPARE ONLY), Reject (reason; rerun or redesign), or Request more evidence (name facts/cards; refresh and start a new run). Only the owner resolves disagreement, changes category, authorizes spending or hard-to-reverse action, chooses a vendor/tool/model, or approves checked cards. Neither expert readings nor synthesis are edited. Changes to routing require a team decision-log entry.

| Failure | Issue or continue |
|---|---|
| Runtime unavailable or model/effort mismatch | Log abort; issue nothing. |
| 01–05 FAILED | Continue with the prescribed unavailable line wherever routed, mark panel FAILED, fire F-1. |
| Adoption FAILED/unavailable | NO PROPOSED ACTION — Adoption expert unavailable. Still run 07, show panel and conflicts, fire F-1; owner decides. |
| Org Adoption FAILED/unavailable | READINESS: not assessed. Fire F-1; retain Adoption's reading. |
| No pack | Pack NONE, harness-permitted retrieval, G-3 suspended, F-4. |
| Failed support check | [changed: was script] F-7; issue the copied/computed brief with unchecked prose in the record. |
| Owner unavailable with open flags | Draft; nothing proceeds by default. |

**Run log to print (O-9, O-13, §5.4) [changed: was script].** Print entries as the run advances, then a compact index before the brief. Reference earlier transcript entries by Run ID, prefix and attempt. Keep original text accessible.

- Run ID, date, decision owner, exact frozen intake and pack with ID (or their exact supplied originals identified in the transcript); mode, project, model and effort as confirmed by operator. Record shared chat URL if supplied. Mark unavailable fields explicitly. SHA-256 values are not computed in chat.
- Per attempt: prefix, harness filename, agent name/version and tag (folder-v<version>), input reference, exact upstream block if any, raw JSON or failed raw reply, hard/soft results and reasons, status, selected/replaced attempt and dependent reruns. Record starts before advancing; retain empty, interrupted, aborted and duplicate attempts. After a silent five minutes, operator may relaunch once only after confirming the project list has no chat with that Run ID. For an existing chat, inspect its last complete entry before resuming.
- Integration: identify the selected outputs, pack and copied brief used for synthesis, all conflict rows, proposed_action_echo, generated sentences with support, proposed annotations, synthesis limits, support-check result and failed checks, F-1 through F-11 outcomes, brief status. Attach failed prose marked unchecked outside the brief.
- Append a decision-ledger line after disposition: run, owner/name, decision, revised terms if any, reason, date. Operator retains the transcript in records/moe_runs/ and copies dispositions to the ledger, test failures to records/test_failure_log.md and interface issues to records/integration_issue_log.md. Keep original attempts beside any revisions.
