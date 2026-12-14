<h1 align="center">AgentPicks</h1>

<h3 align="center">Handpicked skills, plugins, MCP servers and tools for coding agents.<br>One place to find what is worth installing in Claude Code, Codex, Gemini CLI, Cursor and more.</h3>

<p align="center">
  <a href="#the-idea">The idea</a>&nbsp;·&nbsp;
  <a href="#where-things-stand">Status</a>&nbsp;·&nbsp;
  <a href="CHARTER.md">Charter</a>&nbsp;·&nbsp;
  <a href="docs/roadmap.md">Roadmap</a>&nbsp;·&nbsp;
  <a href="docs/decisions/">Decisions</a>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/status-M0%20design-a89af5" alt="Status: M0 design">
  <img src="https://img.shields.io/badge/agents-Claude%20Code%20·%20Codex%20·%20Gemini%20·%20Cursor-34d399" alt="Agents">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-7364cb" alt="License: MIT"></a>
</p>

Agent extensions are spread over hundreds of repositories: official ones from Anthropic and OpenAI, "awesome" lists with
thousands of links, plugin marketplaces and personal collections. Finding a good one means opening a dozen of them,
guessing which entries still work, and reading licenses nobody summarised.

AgentPicks is the short list. Every entry is **reviewed by a person**, says **why it is worth using**, links to its
**original author**, states its **license**, says **which agents it works with** (tested or only claimed), says **what it
can do on your machine** (shell, network, hooks, credentials), and shows **how to install it**.

> [!NOTE]
> **Only the design exists so far (M0).** This repository is the [charter](CHARTER.md), the [research](docs/research/),
> the [architecture](docs/architecture/overview.md) and the [decisions](docs/decisions/). The catalog itself starts in M1.

## The idea

- **Picks, not piles.** About 60 entries in v1, chosen against a written [curation policy](docs/curation/policy.md).
  Stars help us find candidates; they never score them.
- **Link first.** Every entry points to its upstream source. Only MIT, Apache-2.0, BSD and CC0 material is ever copied
  here, with its license and the exact commit it came from ([ADR 0003](docs/decisions/0003-link-first-selective-vendoring.md)).
- **One record per entry.** A small YAML file in `catalog/` is the source of truth; the README pages, a JSON index and
  the Claude Code marketplace are generated from it ([architecture](docs/architecture/overview.md)).
- **Installable.** Planned for M2: `/plugin marketplace add nadezhdkov/agentpicks`, then install reviewed bundles.

<details>
<summary><b>Why not just use an existing awesome list?</b></summary>

The big lists are excellent for discovery and we link to them ([research](docs/research/landscape.md)). They are also
large (one has over 3,000 skills), rarely say whether an entry works outside Claude Code, and seldom say what a plugin's
hooks or scripts will do. AgentPicks trades size for that information.

</details>

## Where things stand

| Piece | State |
|---|---|
| Survey of existing repositories and licenses | written ([docs/research/](docs/research/)) |
| Name | chosen: AgentPicks ([ADR 0002](docs/decisions/0002-name.md)) |
| Link-first, copy only permissive licenses | accepted ([ADR 0003](docs/decisions/0003-link-first-selective-vendoring.md)) |
| Charter, architecture, other decisions | proposed; MIT license accepted ([ADR 0005](docs/decisions/0005-license.md)); suggestions from others welcome from M1 ([CONTRIBUTING](CONTRIBUTING.md)) |
| Curation policy and entry schema | proposed ([policy](docs/curation/policy.md)) |
| Catalog, validator, marketplace | not started ([roadmap](docs/roadmap.md)) |

## License

The original material in this repository (descriptions, metadata, docs, tooling) is [MIT](LICENSE). Anything copied
from elsewhere keeps its own license, listed in [THIRD_PARTY.md](THIRD_PARTY.md). Being listed here grants no extra rights
over upstream material.

AgentPicks is an independent community project. It is not affiliated with or endorsed by Anthropic, OpenAI, Google,
Anysphere or any other provider whose agents it covers.
