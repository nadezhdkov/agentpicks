# 0006: Workflow and language

Status: proposed (2026-12-14).

## Context

The owner's other projects (Manta, Navarch) work with agents through branches, worktrees and pull requests, and keep
repositories in English while talking in Portuguese.

## Decision

Same workflow as Manta ([development/workflow.md](../development/workflow.md)): one task, one branch `<type>/<slug>`,
one worktree `../agentpicks-<slug>`, one pull request merged by the owner; Conventional Commits, with `catalog:` for entry
changes. Everything in the repository is in English. The only commit made directly on `main` is the M0 design commit.

## Alternatives

Working on `main`: faster at the start, but entry reviews deserve a pull request each.

## Consequences

- 🟢 Each entry or batch has a reviewable history.
- 🟡 More ceremony for one-line fixes.
