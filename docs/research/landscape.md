# Research: the landscape of agent extension collections

Written 2026-12-14. A survey made with Codex (web research) and re-checked by Claude through the GitHub API on the same
day: stars, last push and the license GitHub detects at the root come from the API; per-directory licenses were read
where this page says so. Reference, not a decision.

## Official sources

| Repository | Stars | Last push | Root license (GitHub) | What it holds |
|---|---:|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 208k | 2026-12-04 | none at root, **per skill** | Anthropic's Agent Skills: documents (pdf, docx, pptx, xlsx), design, testing, MCP building, skill authoring |
| [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official) | 49.9k | 2026-12-14 | Apache-2.0 (plugins may differ) | The official Claude Code marketplace: plugins, agents, commands, hooks, LSPs |
| [openai/plugins](https://github.com/openai/plugins) | 8.8k | 2026-12-14 | none at root, mixed | Current Codex plugin collection |
| [openai/skills](https://github.com/openai/skills) | 29.8k | 2026-10-28 | none at root, per skill | Codex skills; its README points to `openai/plugins` instead |
| [agentskills/agentskills](https://github.com/agentskills/agentskills) | 28.1k | 2026-11-04 | Apache-2.0 (docs CC-BY-4.0 per Codex) | The Agent Skills specification and reference tooling |
| [modelcontextprotocol/servers](https://github.com/modelcontextprotocol/servers) | 92.9k | 2026-12-13 | NOASSERTION (MIT→Apache transition) | MCP reference servers |
| [modelcontextprotocol/registry](https://github.com/modelcontextprotocol/registry) | 7.6k | 2026-12-14 | NOASSERTION | The official MCP Registry service |
| [github/awesome-copilot](https://github.com/github/awesome-copilot) | 42.1k | 2026-12-14 | MIT | Skills, agents, instructions, hooks and plugins for Copilot |
| [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | 35.9k | 2026-12-11 | none detected (README declares MIT) | React, Next.js, React Native and web design skills |
| [vercel-labs/skills](https://github.com/vercel-labs/skills) | 43.7k | 2026-12-14 | MIT | Cross-agent skill installer CLI (`npx skills add`) behind skills.sh |
| [microsoft/skills](https://github.com/microsoft/skills) | 3.3k | 2026-12-14 | MIT | SDK and Azure skills, MCP servers, agents |

Checked by hand: `anthropics/skills` ships an Apache-2.0 `LICENSE.txt` in `skills/pdf`, `skills/docx`,
`skills/skill-creator` and `skills/frontend-design` today. Older copies of the document skills carried a restrictive
license, which is why the catalog records the license **per directory and per commit**.

## Community collections

| Repository | Stars | Last push | Root license (GitHub) | Notes |
|---|---:|---|---|---|
| [obra/superpowers](https://github.com/obra/superpowers) | 337.8k | 2026-12-12 | MIT | A coherent development method as skills: brainstorming, plans, TDD, debugging, review, worktrees, subagents |
| [affaan-m/ECC](https://github.com/affaan-m/ECC) | 322.8k | 2026-12-14 | MIT | "Everything Claude Code": skills, agents, hooks, commands, rules; large configuration surface |
| [punkpeye/awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers) | 99.2k | 2026-12-14 | MIT | The main MCP discovery list |
| [ComposioHQ/awesome-claude-skills](https://github.com/ComposioHQ/awesome-claude-skills) | 81.6k | 2026-09-18 | none detected (README: Apache-2.0 with exceptions) | Workflow and app-integration skills; several need Composio |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 60k | 2026-12-14 | **CC-BY-NC-ND-4.0** (read) | Strong editorial list; **link only**, its text may not be adapted |
| [sickn33/agentic-awesome-skills](https://github.com/sickn33/agentic-awesome-skills) | 51.5k | 2026-12-14 | MIT (content CC-BY-4.0 per Codex) | 3,000+ skills mirrored, with a CLI |
| [wshobson/agents](https://github.com/wshobson/agents) | 43.6k | 2026-12-14 | MIT | Marketplace of agents, skills, commands; generates adapters for several agents |
| [VoltAgent/claude-code-skills](https://github.com/VoltAgent/claude-code-skills) | 38.1k | 2026-12-13 | MIT | 1,000+ skills across agents; the closest competitor in breadth |
| [travisvn/awesome-claude-skills](https://github.com/travisvn/awesome-claude-skills) | 16.1k | 2026-04-28 | none | Awesome list; quiet since April |
| [trailofbits/skills](https://github.com/trailofbits/skills) | 8.8k | 2026-12-10 | **CC-BY-SA-4.0** | Expert security and engineering workflows; link only |

## What this means for AgentPicks

- **Breadth is solved.** Several lists have thousands of entries. Competing on size is pointless.
- **What is missing**, across all of them: a reason to pick one entry over its look-alikes; whether it works outside the
  agent it was written for; what its scripts and hooks do; its license per directory; and whether it is still maintained.
  That is the gap the [charter](../../CHARTER.md) targets.
- **Licenses are a minefield.** Of the 21 repositories above, 6 have no license GitHub can detect at the root and 3 more
  have one it cannot classify; two use licenses that forbid adaptation or require share-alike. Hence link-first ([ADR 0003](../decisions/0003-link-first-selective-vendoring.md)).
- **Installers exist.** Claude Code's plugin marketplaces, Codex's marketplace and `vercel-labs/skills` cover
  installation; AgentPicks publishes into them instead of writing its own (charter, non-goals).
- **OpenAI moved from skills to plugins**; the schema must handle single skills and whole plugins alike.

## Candidate first entries (from the survey, not yet reviewed)

Each still needs the review the policy asks for. Licenses marked "read" were opened by Codex in that directory.

| Area | Candidates |
|---|---|
| Agent development | `anthropics/skills`: skill-creator, mcp-builder; `claude-plugins-official`: plugin-dev, hookify |
| Design and frontend | `anthropics/skills`: frontend-design, canvas-design; `vercel-labs/agent-skills`: react-best-practices, web-design-guidelines, composition-patterns, react-native-skills |
| Documents | `anthropics/skills`: pdf, docx, pptx, xlsx (Apache-2.0, read) |
| Method | `obra/superpowers`: brainstorming, writing-plans, test-driven-development, systematic-debugging, verification-before-completion, subagent-driven-development, using-git-worktrees, requesting-code-review |
| Review and git | `claude-plugins-official`: code-review, pr-review-toolkit, feature-dev, commit-commands |
| Testing and CI | `anthropics/skills`: webapp-testing; `openai/skills`: playwright, gh-fix-ci (legacy repo) |
| Link only | `trailofbits/skills`: modern-python, property-based-testing, devcontainer-setup, second-opinion; `openai/plugins`: figma (Figma terms), plugin-eval (no license found) |

The full Codex report (32 entries with paths, scoring and layout ideas) was the input for this page and for the
[curation policy](../curation/policy.md).
