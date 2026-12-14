# Charter (draft 1)

Name: **AgentPicks**, chosen by the owner on 2026-12-14 from names proposed in the research
([ADR 0002](docs/decisions/0002-name.md)). Status: accepted for the direction; details in the ADRs.

## 1. Vision

AgentPicks is **the short list of agent extensions worth installing**, for any coding agent.

Today a developer who wants a good skill for, say, debugging or PDF handling has to search official repositories,
several "awesome" lists and many marketplaces, then guess which entries still work, whether they work outside the agent
they were written for, what their scripts and hooks do, and whether their license allows anything. AgentPicks answers
those questions once, per entry, and keeps the answers current.

**Thesis (one sentence):** a small catalog where every entry says why, where from, under what license, for which agents,
with what powers, and how to install, is more useful than another list of thousands of links.

## 2. Principles

1. **Curated.** An entry is in because a person reviewed it against the [curation policy](docs/curation/policy.md) and
   wrote why it is worth using. Stars, downloads and hype are signals for discovery, never part of the score.
2. **Upstream first.** The original author is the canonical source. We link, credit and pin; we copy only what a
   permissive license allows ([ADR 0003](docs/decisions/0003-link-first-selective-vendoring.md)).
3. **Honest about what we know.** Compatibility is `verified`, `declared`, `partial`, `untested` or `unsupported`.
   Capabilities (shell, network, file writes, credentials, hooks) are `true`, `false` or `unknown`; unknown is never
   shown as safe.
4. **Cross-agent.** Claude Code is the first target, and Codex, Gemini CLI, Cursor and GitHub Copilot are first-class
   citizens of the schema. The project's name and voice belong to no vendor.
5. **Generated, not hand-synced.** One YAML record per entry; every page, index and marketplace file is built from it.
6. **Safe to review.** Candidate scripts never run outside a throwaway sandbox; CI never runs contributed code with
   secrets or write access.

## 3. Scope

In scope: Agent Skills (`SKILL.md`), plugins and plugin marketplaces, MCP servers, subagents, hooks, slash commands, and
developer tools whose main purpose is extending a coding agent.

## 4. Non-goals

- Being the biggest list. Size is what the existing lists already do well.
- Writing our own installer in v1. Claude Code's marketplace and existing tools such as `vercel-labs/skills` cover it;
  a CLI is considered only if they prove insufficient.
- Hosting forks of upstream projects. A fix belongs upstream.
- Ranking vendors or models.

## 5. Milestones

| | Content | Exit |
|---|---|---|
| M0 | Design: charter, research, curation policy, schema, decisions | owner accepts the ADRs |
| M1 | Catalog: entry schema, validator, 60 reviewed entries, generated README pages, CI | `make verify` green, 60 entries published |
| M2 | Installable: Claude Code marketplace, three reviewed bundles, JSON index, install docs per agent | `/plugin marketplace add nadezhdkov/agentpicks` works on a clean machine |
| M3 | Trust: upstream freshness and license checks, sandboxed install smoke tests, first evaluations | weekly freshness job opens review PRs |
| M4 | Reach: static site with search and filters, comparisons, monthly digest | site published |

## 6. Open questions

1. ~~A GitHub organization~~ **Decided 2026-12-14: no organization for now**; the repository stays on the owner's account.
2. ~~Accept outside submissions~~ **Decided 2026-12-14: yes, from M1**, under the same curation policy; the owner merges every entry.
