# Workflow

From [ADR 0006](../decisions/0006-workflow-and-language.md).

1. Pick a task from the [roadmap](../roadmap.md) or an issue.
2. `git worktree add ../agentpicks-<slug> -b <type>/<slug> origin/main`; work only there.
3. Write the decision first if the task needs one (`docs/decisions/NNNN-<slug>.md`, status proposed).
4. Entries, tooling, docs. Before the pull request: `make verify` (from M1).
5. Conventional Commits; open the pull request with what changed, how it was verified, and the decisions it adds.
6. The owner reviews and merges. Remove the worktree and the branch after the merge.

Reviewing an entry: read the upstream directory's license file, every script, hook and MCP configuration it ships;
try it only in a throwaway sandbox (container or scratch VM, no credentials); record what you ran.

Changelog entries go in `changelog/<version>.md` from [the template](../../changelog/template.md) when a version is cut.
