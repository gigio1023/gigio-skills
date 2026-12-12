# Repository Structure

[The catalog](../README.md#skill-catalog) groups 49 packages by task. `skills/minimal/` contains eight general skills and four AI skills. Each group can be installed independently or together as the recommended default. `skills/additional/` contains 37 optional skills. The install set determines availability. Each skill's description and invocation settings determine when it runs.

The Skills CLI tracks source paths. When a package changes directories, follow the [migration notes](migration.md) to refresh the tracked source. A change to a catalog heading alone does not move a package. The diagrams in `docs/figures/readme/` show an earlier layout.

The [Skills CLI](https://github.com/vercel-labs/skills) discovers the pack, records remote-source metadata, and manages the destinations for explicitly selected agents. This repository does not carry per-harness installation adapters.

```mermaid
---
config:
  theme: base
  themeVariables:
    textColor: "#1f2937"
    edgeLabelBackground: "#f8fafc"
---
flowchart LR
  accTitle: gigio-skills catalog, source, and installation boundaries
  accDescr: The README groups skills by task. The two install sets flow through the Skills CLI into selected agents, while standalone repositories are referenced only.

  subgraph repo ["gigio-skills repository"]
    IDX["README catalog<br/>task categories"]
    SRC["Packaged skills<br/>minimal · additional"]
  end

  CLI["npx skills<br/>add · list · update"]

  subgraph agents ["Selected agents"]
    CX["Codex"]
    CC["Claude Code"]
    OT["Cursor · Gemini CLI · others"]
  end

  EXT["Standalone skill repositories<br/>referenced, not bundled"]

  IDX -->|indexes| SRC
  SRC -->|remote install| CLI
  CLI --> CX & CC & OT
  IDX -.->|links only| EXT

  classDef source fill:#BBCCEE,stroke:#336699,color:#1f2937;
  classDef installer fill:#CCDDAA,stroke:#228833,color:#1f2937;
  classDef outside fill:#DDDDDD,stroke:#555555,color:#1f2937;
  classDef index fill:#ffffff,stroke:#64748b,color:#1f2937;
  class IDX index;
  class SRC source;
  class CLI installer;
  class CX,CC,OT,EXT outside;
  linkStyle default stroke:#64748b,stroke-width:1.6px;
```

Blue is the packaged source, green is the installation and update path, gray is outside the pack, and white is the reader-facing index. The README tables are the source of truth for catalog membership.

## Boundaries

- `README.md` owns discovery, task categories, installation, and update guidance.
- `skills/<install-set>/<skill-name>/` owns each bundled skill and its colocated references, scripts, and assets.
- `tools/` holds standalone utilities that run directly from a checkout and are outside skill discovery.
- `npx skills` owns agent selection, installation destinations, lock metadata, and on-demand updates.
- Related standalone and external repositories are linked for discovery but are not copied into this pack.
