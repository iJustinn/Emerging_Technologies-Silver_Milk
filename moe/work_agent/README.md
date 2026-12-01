# Silver-Milk MoE work agent (1.1-design)

This folder is the whole MoE system: one ChatGPT work agent made of one instructions text and eight source files. There is no Python and no local script.

| File | Goes where | Written by |
|---|---|---|
| `master_instructions.md` | The work agent's **Instructions** field (6,856 characters by `wc -m`; limit 8,000) | Codex (OpenAI GPT-6.2-Astra), from `codex_builder_brief.md`; test modes added from `codex_followup_prompt.md` |
| `sources/00_moe_rules.md` | Source file: upstream labels, evidence policy, checks, flags, conflict rows, brief template, dispositions, fallback, run log | Codex |
| `sources/01_harness_team_creation_agent.md` … `07_harness_team_organizational_adoption_agent.md` | Source files, one per expert, in run order | Assembled from the unedited team agents (below) |
| `codex_builder_brief.md` | Not uploaded. The brief Codex worked from | Claude Code, from the 1.0 records and the instructor's directive |
| `codex_followup_prompt.md` | Not uploaded. The follow-up request that added the operator-requested test modes | Claude Code |
| `codex_notes.md` | Not uploaded. How each 1.0 script rule is handled now (master self-check, human check, or dropped), with the new risks | Codex |

## How the harnesses were made
- **Layout:** each harness is the packet layout of `tools/build_prompt.py`:
  1. header
  2. `core/common_instructions.md`
  3. `agent_metadata.json`
  4. the agent's unedited `specialist_instructions.md`
  5. the `# CASE CONTEXT` section, left as a placeholder for the master
  6. `core/output_schema.json`
  7. the closing line
- **Check:** all seven match the Lab 10 dry-run packets byte for byte outside the case section.
- **Assembly:** the files were assembled by concatenating those files. No agent file was edited.
- **Not in the public repo:** the harnesses embed the frozen core, so they ship in the package only (D-12). To rebuild them, concatenate the files above in that order for each agent.

## Setting it up (Lab 11, work item W-L1)
1. Create the work agent and paste `master_instructions.md` into Instructions.
2. Upload the eight files in `sources/`.
3. Turn off Python, code interpreter and data analysis.
4. Record the mode, model and effort; the operator confirms them before each run.
5. Start a run by giving the intake (11 fields, ten org facts, decision owner, assessment date) and the frozen pack with its Pack ID.
6. Archive the full conversation in `records/moe_runs/` under its Run ID.

**Status:** designed, not yet run (spec W-6). Lab 11's smoke run (W-L4) is its first test.
