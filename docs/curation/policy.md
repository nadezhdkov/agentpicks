# Curation policy

Status: proposed. Implements principles 1–3 and 6 of the [charter](../../CHARTER.md).

## 1. What an entry must have

1. A reachable canonical upstream (the original author's repository, not a mirror) and an identifiable maintainer.
2. A description and a "why pick it" **written by us**, never pasted from upstream.
3. A license read **in the entry's own directory** at a recorded commit, or an explicit `none` / `unknown`.
4. Capabilities filled in after reading every script, hook and MCP configuration it ships (§4).
5. A compatibility status for each supported agent (§3).
6. Install instructions for at least one agent, tried at least once.
7. A review date and reviewer.

## 2. Scoring

| Criterion | Weight |
|---|---:|
| Practical usefulness | 25 |
| Reliability (tried, works as described) | 20 |
| Safety and transparency of what it does | 20 |
| Documentation and install experience | 15 |
| Maintenance | 10 |
| Portability across agents | 5 |
| License and provenance clarity | 5 |

90–100 **featured** · 80–89 **recommended** · 70–79 **listed** · below 70 not published.
A safety or provenance problem blocks publication whatever the score. Stars and downloads are shown as information
only and never count.

## 3. Compatibility

| Status | Meaning |
|---|---|
| `verified` | We ran it with this agent; the record has agent, version and date |
| `declared` | Upstream says it works; we have not run it |
| `partial` | Works with documented limits (e.g. hooks that only Claude Code understands) |
| `untested` | Plausible, neither tried nor claimed |
| `unsupported` | Needs something the agent lacks |

## 4. Capabilities

`shell`, `network`, `file_write`, `credentials`, `hooks`, `external_services`: each `true`, `false` or `unknown`.
Default `unknown`. `false` only after reading all of the entry's code and configuration.

## 5. Licenses: copy or link

| License (of that directory) | Copy into this repository? |
|---|---|
| MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, CC0-1.0 | Yes, with the original license/NOTICE, a `THIRD_PARTY.md` row and the commit SHA |
| ISC, Unlicense, 0BSD | Only after the owner adds them to this list |
| CC-BY-*, CC-BY-SA-*, CC-BY-NC-*, GPL family, proprietary or custom terms | Link only |
| No license, or unknown | Link only (no permission to redistribute) |

Copying is the exception even when allowed ([ADR 0003](../decisions/0003-link-first-selective-vendoring.md)): only for
reviewed bundles that need it.

## 6. Reasons to reject or retire

Misleading claims; undisclosed data sent elsewhere; unexplained binary downloads; credentials it does not need;
destructive defaults; obfuscated scripts; copied work under someone else's name; broken install; near-duplicate of an
entry already in; unresolved license conflict; upstream archived or superseded with a better successor.

## 7. Freshness (from M3)

| When | Check |
|---|---|
| Every pull request | Schema, duplicates, license allowlist for copied files, marketplace paths |
| Weekly | Upstream archived, moved, new commits since the reviewed one |
| Monthly | License files changed or removed; smoke install of featured entries in a sandbox |
| Quarterly | Editorial re-review of scores |

A changed upstream opens a review pull request; nothing upstream reaches the marketplace without a person approving it.
A stable entry is not retired merely for being quiet.
