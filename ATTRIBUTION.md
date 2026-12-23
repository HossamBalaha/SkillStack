# Attribution

SkillStack stands on the following open-source components; this file credits each one and states where it lives in the tree. The project's own skill content is © 2026 Hossam Magdy Balaha under [CC BY-NC 4.0](./LICENSE) with the terms of [`IP_NOTICE.md`](./IP_NOTICE.md); the project's own code and tooling are MIT-licensed; every component below keeps its original license and is credited by name and role.

## Python helper scripts (`scripts/`, used at development time — never bundled)

| Component | Role in SkillStack | Version constraint | License |
| --- | --- | --- | --- |
| [PyYAML](https://pyyaml.org/) | YAML frontmatter and manifest parsing for every `scripts/` utility | `>=6.0,<7` | MIT |
| [requests](https://requests.readthedocs.io/) | HTTP client for the URL link checker and the citation verifier | `>=2.32,<3` | Apache-2.0 |
| [rich](https://rich.readthedocs.io/) | Terminal tables and colored reports for the CLI tools | `>=13,<15` | MIT |
| [click](https://click.palletsprojects.com/) | CLI argument plumbing | `>=8.1,<9` | BSD-3-Clause |
| [graphviz](https://graphviz.readthedocs.io/) | Skill dependency-graph rendering (`GraphvizChains.py`) | `>=1.0` | MIT |
| [Jinja2](https://jinja.palletsprojects.com/) | HTML template rendering for the health dashboard (`SkillHealth.py`) | `>=3.1` | BSD-3-Clause |
| [Pillow](https://python-pillow.org/) | Favicon and Open Graph image generation (`GenerateFavicons.py`) | `>=10` | HPND (MIT-CMU) |

## Skill-adjacent tools referenced by skills but never bundled

| Tool | Integration | License |
| --- | --- | --- |
| [Streamlit](https://streamlit.io/) | The optional local skill browser (`scripts/SkillBrowser.py`) installs it on demand | Apache-2.0 |
| [Matplotlib](https://matplotlib.org/) | Referenced by visualization skills as the user's own environment | Matplotlib license (BSD-style) |
| [Graphviz](https://graphviz.org/) (the system binary) | Referenced by the chain graph generator when installed by the user | EPL-1.0 |

## MCP server (`mcp-server/`, runtime dependencies)

| Component | Role | Pinned version | License |
| --- | --- | --- | --- |
| [@modelcontextprotocol/sdk](https://github.com/modelcontextprotocol/typescript-sdk) | The Model Context Protocol server implementation | `^1.0.4` | MIT |
| [glob](https://github.com/isaacs/node-glob) | SKILL.md discovery at server startup | `^11.0.0` | BlueOak-1.0.0 |
| [js-yaml](https://github.com/nodeca/js-yaml) | YAML frontmatter parsing inside the server | `^4.1.0` | MIT |

## Documentation and site toolchain (build time only — never shipped)

| Tool | Role | License |
| --- | --- | --- |
| [Sphinx](https://www.sphinx-doc.org/) | Documentation build | BSD-2-Clause |
| [Furo](https://github.com/pradyunsg/furo) | Documentation theme | MIT |
| [MyST Parser](https://myst-parser.readthedocs.io/) | Markdown parsing for Sphinx | MIT |
| [sphinxcontrib-mermaid](https://github.com/mgaitan/sphinxcontrib-mermaid) | Mermaid diagram rendering in the docs | BSD-2-Clause |
| [Mermaid.js](https://mermaid.js.org/) | Client-side diagram renderer loaded from the docs pages | MIT |

## Assets and content

| Asset | Origin | License |
| --- | --- | --- |
| The SkillStack logo, favicon suite, and Open Graph card | Drawn programmatically from the repository's own `docs/assets/logo.svg` geometry by `scripts/GenerateFavicons.py` | Project license (skills CC BY-NC 4.0; tooling MIT) |
| The skill content (all `SKILL.md` and variants) | Written from scratch by the author with AI assistance and web research; no third-party skill text is reproduced verbatim | CC BY-NC 4.0 (see [`NOTICE`](./NOTICE)) |
| Third-party names inside skills (tools, papers, frameworks) | Referenced by name and URL only; the named works belong to their respective owners | See the trade-names section of `NOTICE` |

## Pre-delivery scan

This file was written from the repository's actual dependency metadata (`package-lock.json` license fields, installed distribution metadata, `requirements-scripts.txt`) and was scanned for other projects' names before shipping — a governance file that names anything SkillStack does not have is a defect.

If you believe a credit is missing or wrong, open an issue at `https://github.com/HossamBalaha/SkillStack/issues` or write to h3ossam@gmail.com.
