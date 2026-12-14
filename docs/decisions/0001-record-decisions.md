# 0001: Record decisions as ADRs

Status: proposed (2026-12-14).

## Context

A catalog lives on judgment calls: what goes in, what may be copied, how compatibility is claimed. Manta and Navarch
record every choice as a numbered decision, and that record lets a later session (human or agent) understand why.

## Decision

Every decision that changes the charter, the curation policy, the schema, a dependency or a user-visible rule is a file
`docs/decisions/NNNN-<slug>.md` with **Status** (proposed, accepted, superseded by NNNN), **Context**, **Decision**,
**Alternatives** and **Consequences**, written in the same pull request as the change. The owner accepts it by merging.
Single entries are not decisions; their review lives in the entry record.

## Alternatives

Decisions in pull request descriptions only: they get lost and cannot be linked from the docs.

## Consequences

A decision is never edited after it is accepted; a new one supersedes it.
