# Silver-Milk MoE · Version Manifest (demo candidate 1.1.1, D-83/D-84)

- **System:** one ChatGPT work agent, project "Silver-Milk MoE 1.1.1" (Work mode, GPT-6.2 Sol, Light effort, Default memory).
- **Instructions field:** `work_agent_v1_1_1/master_instructions.md`, 6,966 characters.
- **Project sources:** 8 files, `00_moe_rules.md` (1.1.1) plus harnesses 01–07.
- **Previous version:** 1.1-design (D-81). It is kept unchanged as the record of the failed test.

| # | Specialist | Agent version | Harness file | SHA-256 | Changed in 1.1.1? |
|---|---|---|---|---|---|
| 01 | Creation | 1.0-team | `01_harness_team_creation_agent.md` | 6a7745eb3b2498426307d3d72b555cd38c1984741fc51ea038b5ddd2ab3a41d9 | No |
| 02 | Innovation Classification | 1.1-team | `02_harness_team_innovation_classification_agent.md` | 69b0083aaa2d990c70c6d80b9a866819c2cb8a205c36ac565b3457aa5347a41f | No |
| 03 | Promethean Classification | 1.0-team | `03_harness_team_promethean_classification_agent.md` | d5165963befa0870ae73cd810b4e89112b481952e6d2c6c969d792fa8512ddaf | No |
| 04 | Diffusion | 1.0-team | `04_harness_team_diffusion_agent.md` | 87e3b2d0eb7842eb098c6891e7f872d3eb2f45ac0bf1cae13edf3cdacf2887c3 | No (1.1.1 adds a hard factor-rule check) |
| 05 | Landscape | 1.1-team | `05_harness_team_landscape_agent.md` | 48f7e8282f077b1833336fdca004cf077548f0fe597456e2c739d3b6b6a1264c | No (1.1.1 makes CONDITION STATUS and MOVEMENT pack-bound) |
| 06 | Adoption | 1.0-team | `06_harness_team_adoption_agent.md` | a8945b464a2a2601edf5c5f589ab1c34b3c7bf2d2414b3120843de25942d51b6 | No |
| 07 | Organizational Adoption | 1.0-team | `07_harness_team_organizational_adoption_agent.md` | 0397896717a9c5a0901ffcf0c696e1b967e80556127eee06738f8ee0db3706ff | No |

| Orchestration file | 1.1 SHA-256 | 1.1.1 SHA-256 |
|---|---|---|
| master_instructions.md | b1775e1390655b8932a06907ee5d1462df6ca594ec5024afc393b40b87b79900 | 2d46d2fca029a6a53f2da27c965a62e829d678921ab30c94fcca39d876353a6c |
| 00_moe_rules.md | 802cc2d459773cd0bfdca69c47816d8378a8894c288d6c5c5f2cb9ac6753a853 | a6ca63ad007979a3a75ed818bfe27218abf30d1e5be547b61c63f7fe1c58898f |

**Version check at run time:** under 1.1.1 rule G-1, every specialist's check line prints both the harness version and the output version, and a mismatch is a hard failure. In all 13 1.1.1 runs, every printed version matched this table.

The harnesses are the team-approved agents from the scaffold's `agents/` at their tags, converted to harness files in Lab 10 (D-80). They are not edited in Lab 11.
