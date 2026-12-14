# Architecture overview

Status: the record and the validator exist (M1 #1); pages, marketplace and `dist/` are not built yet ([ADR 0004](../decisions/0004-catalog-layout-and-entry-record.md)).

## Layout (target for M2)

```
catalog/<type>/<owner>--<name>.yaml   one record per entry, the source of truth
schemas/entry.schema.json             validates every record
bundles/<bundle>/                     reviewed Claude Code plugins we publish (M2)
  .claude-plugin/plugin.json
  skills/ ...                         copied material keeps its LICENSE + NOTICE
.claude-plugin/marketplace.json       generated: our bundles + pinned upstream plugins
dist/catalog.json                     generated: the whole catalog for tools and the site
docs/catalog/<category>.md            generated: human pages by task
scripts/                              validate, build, check upstream / licenses / links
```

`<type>` is one of `skills`, `plugins`, `marketplaces`, `mcp-servers`, `agents`, `hooks`, `commands`, `tools`.

## Entry record

```yaml
id: anthropics--frontend-design
type: skill
name: frontend-design            # as declared in its SKILL.md frontmatter
title: Frontend Design
summary: >                       # our words
  ...
why: >                           # our words: why this one over the alternatives
  ...
source:
  repository: https://github.com/anthropics/skills
  path: skills/frontend-design
  reviewed_commit: <40-char sha>
author: Anthropic
license:
  spdx: Apache-2.0
  file: skills/frontend-design/LICENSE.txt
  copy_allowed: true             # derived from the policy allowlist
distribution: upstream           # upstream | pinned | vendored
categories: [frontend, design]
compatibility:
  claude-code: { status: verified, version: "x.y.z", date: 2026-12-14 }
  codex: { status: untested }
  gemini-cli: { status: untested }
  cursor: { status: untested }
capabilities:
  shell: unknown
  network: unknown
  file_write: unknown
  credentials: unknown
  hooks: false
  external_services: []
install:
  claude-code: "/plugin install ..."
review:
  status: candidate              # candidate | listed | recommended | featured | retired
  score: null
  reviewer: null
  date: null
related: [vercel--web-design-guidelines]
```

## Build

`make verify` validates every record against the schema, rejects duplicates (same repository + path), refuses copied
files whose license is not on the allowlist or lacks a `THIRD_PARTY.md` row, and checks that the generated files are up
to date. `make build` writes `dist/`, `docs/catalog/` and `.claude-plugin/marketplace.json`. Generated files are
committed so the repository works as a marketplace straight from GitHub.

Upstream plugins in the marketplace are pinned to `reviewed_commit` (Claude Code's `sha` field for git sources), so an
upstream change never reaches users without a review.

## Tooling

Python 3 with `jsonschema` and `PyYAML`, pinned in `requirements.txt` (approved by the owner, 2026-12-14). CI
(`.github/workflows/ci.yml`) runs `scripts/validate.py` and the tests with read-only permissions; it never runs
contributed code.
