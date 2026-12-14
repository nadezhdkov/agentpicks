# 0003: Link first; copy only permissively licensed material

Status: accepted for its direction (owner, 2026-12-14: "link + selective copy"); the allowlist details are proposed.

## Context

The idea behind the project was to gather the best skills and plugins in one place. Much of the ecosystem cannot be
legally gathered: of 21 major repositories surveyed, 6 have no license GitHub detects at the root, 3 more have one it
cannot classify, one forbids adaptation (CC-BY-NC-ND) and one requires share-alike (CC-BY-SA)
([research](../research/landscape.md)). Licenses also differ per directory and change over time.

## Decision

1. Every entry links to its upstream at a recorded commit. That is the default distribution (`upstream`).
2. Upstream Claude Code plugins may be listed in our marketplace **pinned** to the reviewed commit (`pinned`), which
   copies nothing.
3. Material is **copied** (`vendored`) only into reviewed bundles, only under the allowlist in the
   [curation policy](../curation/policy.md) §5, with the original license/NOTICE, a `THIRD_PARTY.md` row and the commit.
4. No git submodules.

## Alternatives

- **Copy everything into one repository.** Simplest for users; illegal for much of the content and a maintenance fork
  of hundreds of projects.
- **Links only.** Safe, but nothing to install from us.
- **Submodules.** Pin exactly, but complicate cloning and do not solve licensing.

## Consequences

- 🟢 Every entry is legal to list; authors keep credit and traffic.
- 🟢 Pinning means upstream changes reach users only after review.
- 🟡 Entries can break when upstream moves; the freshness checks (M3) exist for that.
