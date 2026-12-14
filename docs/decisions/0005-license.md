# 0005: MIT for our own material

Status: accepted (owner, 2026-12-14).

## Context

The project is public and meant to be reused by people, tools and other lists. Upstream material keeps its own
licenses ([ADR 0003](0003-link-first-selective-vendoring.md)).

## Decision

Descriptions, metadata, docs and tooling written for AgentPicks are under the MIT license. Copied material keeps its
license and is listed in `THIRD_PARTY.md`. The README states that listing grants no rights over upstream material and
that the project is not affiliated with any agent vendor.

## Alternatives

- **CC-BY-4.0 for the descriptions, MIT for code:** more precise for prose, but two licenses for one small repository.
- **Source-available, like Manta:** wrong for a catalog whose value is being reused.

## Consequences

- 🟢 Anyone may reuse the catalog data, including other lists and tools.
- 🟡 Others may republish our reviews without contributing back.
