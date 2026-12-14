# Roadmap

Milestones are in [CHARTER.md](../CHARTER.md), section 5. Status:

| | Content | Status |
|---|---|---|
| M0 | Design: charter, research, curation policy, schema, decisions | **in progress** |
| M1 | Catalog: schema, validator, 60 entries, generated pages, CI | not started |
| M2 | Installable: Claude Code marketplace, bundles, JSON index, install docs per agent | not started |
| M3 | Trust: freshness and license checks, sandboxed smoke tests, evaluations | not started |
| M4 | Reach: static site, comparisons, digest | not started |

## M0 plan

| # | Task | Status |
|---|---|---|
| 1 | Survey of existing repositories, licenses and naming ([research/](research/)) | done (2026-12-14; with Codex, facts re-checked through the GitHub API) |
| 2 | Name | done: AgentPicks, owner's choice ([ADR 0002](decisions/0002-name.md)) |
| 3 | Charter, architecture, curation policy, ADRs 0001–0006 | ADRs 0002, 0003 and 0005 accepted by the owner; 0001, 0004, 0006 still proposed |
| 4 | Repository on GitHub (`nadezhdkov/agentpicks`, public), `.agents/` rules, templates | done with this commit |

## M1 plan (draft)

| # | Pull request | Notes |
|---|---|---|
| 1 | Entry JSON Schema + validator + `make verify` + CI | **done in code** (2026-12-14): `schemas/entry.schema.json`, `scripts/validate.py` (schema, folder, file name, licence allowlist, review consistency, duplicates), 15 tests, CI. Libraries approved by the owner: `jsonschema`, `PyYAML` ([ADR 0004](decisions/0004-catalog-layout-and-entry-record.md)) |
| 2 | First 20 entries: the official sources | `anthropics/skills`, `anthropics/claude-plugins-official`, `openai/plugins`, MCP reference servers |
| 3 | Generated README category pages and `dist/catalog.json` | |
| 4 | Next 40 entries: community picks | superpowers, vercel-labs, wshobson, github/awesome-copilot, MCP servers, tools |
| 5 | Submission flow open to outside suggestions (decided 2026-12-14, charter §6) | the issue form exists in `.github/ISSUE_TEMPLATE/submission.yml`; entries still go through the policy and the owner merges |

Exit: 60 reviewed entries, each with license, capabilities and compatibility filled in honestly, and `make verify` green.
