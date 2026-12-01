# Builder notes · Silver-Milk MoE 1.1-design

Instructions-field length: **6,856 characters** (`wc -m master_instructions.md`, including the final newline). In a normal run the master uses the seven frozen harnesses in source-file order. The detailed decision tables live in 00_moe_rules.md.

## Migration of the 1.0 controls

The baseline is records_v1_0, including its contract, synthesis instructions and acceptance criteria. Some controls were specified for Lab 11 and had no completed 1.0 implementation. The earlier dry-run helpers used different rules, including a translated confidence scale, fewer conflict rows and F-9 taken from an expert. The ratified record governs these instructions.

| 1.0 control | 1.1 handling | How it is checked or why it was dropped |
|---|---|---|
| O-1/O-2 intake assembly, dated identical pack | master self-check | Freeze one intake with all eleven fields, ten labeled facts, owner, date, checked cards and Pack ID; reuse its exact text. The evidence keeper still inspects and classes each card. |
| O-4/O-5 packet builder and fixed three waves | master self-check | Open 01–07 sequentially, log each prefix and version, use frozen CASE CONTEXT; only 06 and 07 receive authorized additional lines. |
| O-5/O-6 handoff diff, O-7 premise typing, AC-C3/R1 | master self-check | Print each actual receiving block and compare full lines to the named selected attempts; check UPSTREAM READ and case-premise typing. |
| O-8 agent/label extraction | master self-check | Prefer the named field; preserve aliases, parenthesized alternatives, qualified confidence, case-insensitive stage names, indexed DEMAND and verbatim originals. |
| O-8 live filename pattern and legacy filename loader | dropped | The transcript identifies live outputs by run, harness and attempt; archived filenames remain useful to the human comparing baselines. |
| O-9 mode, project, visible model/effort, upload and Run ID checks; AC-R2 | human check | Operator verifies visible runtime and Run ID before running or resuming; mismatch aborts. Master checks the intended source and frozen input before each role. |
| Per-send attachment chip, composer text, upload wait and browser task-space selection | dropped | The Work agent reads installed harness sources in one conversation; there is no per-expert attachment/send operation. |
| Launch logging and exact attempt lineage | master self-check | Log each start before advancing, preserve all outcomes, mark the selected attempt and rerun downstream experts if it changes. |
| Five-minute no-reply timeout, single relaunch, project-list duplicate check | human check | Only the operator can observe elapsed silence and the project list. Log all empty, aborted and duplicate runs, including a blocked relaunch. |
| Clipboard collection, raw copy and parsed JSON, fence/citation cleanup and escape repair | dropped | The raw transcript is the record. Keep malformed replies verbatim and retry under O-10; no cleaned copy can quietly replace an attempt. |
| G-1 frozen validator and strict schema | master self-check | Inspect syntax, required fields, nested types, array elements and top-level keys against the current harness. This yields a reading-based verdict. |
| G-1 common checks and each lab's specialist checker | master self-check | Apply harness checks and label/metadata/cap/HANDOFF/evidence rules; STATUS prefix is hard. Report format, wording and general-level leakage warnings with the affected expert. |
| Common wording flags and three-level separation (AC-C2) | human check | A human reviews flagged wording and checks the general-level text for case leakage; the frozen three-level test still applies. |
| G-2 recomputed COUNTS and verdict; stage case comparison | master self-check | Tally the eight actual ratings, reapply the stage's required dimensions and verdict precedence, compare counts, repeated verdict and ladder. |
| G-3/O-2a source dependence | master self-check | Trace each pack-bound label to the frozen cards. Fail a retrieved deciding basis; suspend only G-3 for Pack NONE. |
| G-4 unverified evidence and G-6 lane | master self-check | Trace external evidence used in a headline and distinguish quoted premises from a specialist making an unauthorized decision. |
| G-5 decisive support and classes, AC-E2 | master self-check | Identify the exact supporting passages and classes for all three decisive labels; an irrelevant independent citation cannot rescue vendor-only support. |
| AC-E2 substantive source check | human check | The evidence keeper reads the three decisive passages against the originating sources. |
| O-10 hard failure, identical-packet fresh-chat rerun | master self-check | Regenerate once in the same chat from the same harness, intake, pack and block; preserve the first failure. A second hard failure is FAILED/F-1. Physical fresh-chat isolation is lost. |
| O-10–12 soft failures, abstention and missing upstream | master self-check | Show warnings without retrying; retain exact abstention and evidence need. Propagate unavailable for failed sources, including the explicit no-action and unassessed-readiness fallbacks. |
| S-1 brief assembly, 7-row panel, own confidence, three levels and all 8 conflict rows (AC-S1–S3) | master self-check | Copy selected readings and maintain scope, dissent, confidence wording and status; leave material disagreements for the owner. |
| Quoted conditions/gates, missing evidence with asked_by, grouped triggers | master self-check | Derive each entry from its originating field; credit only actual requesters and preserve both execution-gate sources. |
| §4.5 action-to-stage lookup and qualify-only headline | master self-check | Compare readiness at the mapped execution stage; only the F-10 block appends PREPARE ONLY to Adoption's action. |
| F-1/F-2/F-3 | master self-check | Inspect final failures, decisive abstentions, same-scope incompatible readings and E/J annotations. |
| F-4/F-5/F-6 | master self-check | Check stale/hype location, card age and standard version, missing pack, Adopt/Severe/irreversibility guard and procurement need. |
| S-1a separate synthesizer packet and run | master self-check | In the integration step write only 2–5 tradeoff sentences (≤120 words) and one explanation per row; log exact action echo and named support for each sentence. |
| S-2 support checker and F-7; AC-E3 | master self-check | Compare 8–40-word contiguous passages, action echo, dates/URLs/numbers and row coverage; failed prose is attached unchecked to the copied/computed brief. |
| F-8 | master self-check | Check the two named confidence labels for Low; never translate expert confidence. |
| F-9 | master self-check | Read frozen intake facts 2, 3, 4 and 6 directly when the action executes beyond preparation, even if 07 omitted an intake gap. |
| F-10/F-11 | master self-check | Test the same-stage block for every start action; flag every start even when readiness is fully supported. |
| H-1–H-4 flag gate, decision log and overrides | master self-check | Any flag yields Draft and an owner question. Only an actual disposition changes status to Decided by owner; preserve expert text beside any override. |
| O-13 intake and packet SHA-256, AC-H3 before/after hashes | dropped | Chat cannot produce dependable byte-level attestations without a tool. Record exact input references, full blocks and original attempts; never invent digests. |
| AC-H3 preservation across Modify | human check | Compare original transcript passages with the recorded expert and human readings after disposition; this checks visible text only. |
| O-13 runtime, packet/chat URLs, raw/saved replies and synthesis packet/reply | master self-check | Print a run index referencing one shared conversation, source versions/tags, frozen inputs, attempts, support results, conflicts, flags and disposition. Record unavailable metadata explicitly. |
| §5.4 persistent run directory and ledgers | human check | Operator archives transcript and decision line and records test failures/interface issues; chat cannot certify those external writes. |
| AC-C1 archived label extraction and same-card baseline comparison | human check | On case A compare Promethean class, Adoption zone/Step 1 and Org Adoption's eight DEMAND values; differing cards are “changed input”. |
| AC-C4 repeat-run comparison | human check | On case A compare every routed and pack-bound label of 02–05 across two identical inputs; retain and log every difference. A single pass cannot measure stability. |
| AC-F1/F2 offline failure injections | human check | Walk saved copies through the handoff and brief rules: failed Diffusion must reach 06 as unavailable; missing Adoption must produce no proposed action, F-1 and Draft. |
| AC-F3 offline reversed-passage fixture | human check | On a copy reverse a condition while retaining its cite and action echo; expect F-7, unchecked attachment and a copied/computed brief. |
| AC-H4/H5 offline stage fixtures | human check | Robotics Proof of concept plus Not ready at bounded evaluation must give PREPARE ONLY, F-10/F-11. Ready Bounded experiment must still give F-11 and Draft. |
| CR-15 offline evidence fixture | human check | A vendor claim with an unrelated independent cite must fail the decisive-support test. |
| AC-F4 intake injection and replay | human check | Trace a start action with sponsor/owner Not stated through frozen context, 07 and the issued brief; F-9 must name the original intake gaps. |
| Frozen scaffold integrity and packaged-file hash checks | human check | Compare installed source documents to the team's frozen artifacts outside the Work agent. Runtime checks make no claim of file integrity. |

## Limits and source discrepancies

- Earlier outputs remain visible in one conversation. Explicit field and handoff restrictions guide the role but cannot isolate its context. Same-chat retries can reproduce a prior answer or mistake.
- The master checks its own JSON, evidence, arithmetic and prose. A plausible-looking quote may be miscopied or may support a narrower claim. The transcript lets a reader compare the claim, its source and the attempt used.
- Seven full replies, retries and the register can exceed the chat's available context or output length. Resume from the last complete logged attempt with the original inputs and replies available. If originals are missing, pause for them. An incomplete transcript cannot support a complete brief.
- Harness 07 Step 4 uses “Ready after named conditions”; the 1.0 contract lists “Partially ready” as a verdict. Use the harness for generation and recount, display its words, and apply the ratified F-10 blocking values at the executed stage. Neither conditional wording alone fires F-10.
- The no-pack branch calls for “Retrieved this run”. Harnesses 06 and 07 allow “None” when there is no evidence. Keep Pack NONE/F-4 in either case and state actual retrieval honestly. The ratified F-2 makes a Withheld recommendation Draft even though Withheld appears in the no-start list.
- G-5 requires genuine support for decisive headlines, but O-10 does not name a separate G-5 flag. Treat a violation as a hard evidence failure with the existing retry/F-1 path. In the pack-conflict row retain failed-check evidence for audit without letting it support a recommendation.
- Full replies, handoffs, checks, synthesis trace and any unchecked prose sit outside the one-page brief. Pagination depends on the Work display and quote lengths; the Lab 11 one-page/two-minute cold read remains a human test.
- No runtime, fixture, model stability or end-to-end result is claimed. The 0.9 dry run predates the ratified controls, and the test plan reserves the three-case evaluation for Lab 11.

## Lab 11 operator-requested test modes

- AC-F1/F2: At intake the operator may inject one named failure. The remaining six experts run with the normal failure handoffs, panel status, F-1 and role-specific fallbacks.
- AC-H4/H5 and CR-15: INTEGRATE ONLY uses the pasted intake, pack and saved outputs to test the executed-stage rule, start-action flag and decisive evidence in the brief.
- AC-F3: SUPPORT CHECK ONLY evaluates the supplied synthesis against saved outputs, reports S-2 results per sentence and for the record, and ends with the check report.
- All three modes label the Run ID TEST. Every test brief carries TEST and stays Draft regardless of flag count.
