# Universal Cross-Domain Toolkit & Marketplace Catalog

A verified catalog of **official tools, CLIs, open-source engines, MCP integrations, and Google Antigravity Marketplace plugins** across every discipline in **Projects 39**.

> **Adoption Guardrail ([R-01](../.agents/rules/01-core-principles.md) & [R-04](../.agents/rules/04-security-privacy-and-safety.md))**: Inclusion here is a verified starting directory, not a mandate to add bloat. Prefer **built-in standard libraries and tools already in the user's workspace** first. Before adopting any new external package, SaaS, or MCP server, verify its exact registry/publisher identity (preventing slopsquatting), license compatibility, maintenance health, privacy/data-training terms, and clean exit/export path.

---

## 1. Google Antigravity Surfaces & Official/Partner Marketplace Plugins

Verified against the live **Google Antigravity Agent Marketplace** catalog (`Plugins -> Marketplace`):

| Domain Shelf | Verified Plugins & Catalog Identifiers | Primary Use Case |
| :--- | :--- | :--- |
| **Google Workspace** | **Google Drive** (`antigravity-plugins-official/plugin/gdrive`), **Google Docs** (`.../gdocs`), **Google Sheets** (`.../gsheets`), Gmail & Calendar integrations | Live document drafting, spreadsheet modeling, file search, and schedule ops |
| **Build with Google** | **Google Developer Knowledge** (`antigravity-plugins-official/plugin/google-developer-knowledge`), **Gemini API**, **Firebase**, **Flutter**, **Android CLI**, **Chrome DevTools** | Official upstream docs MCP, multimodal Gemini CLI/SDK, mobile/web builds, live DOM/a11y/perf debugging |
| **Design, UI & Creative** | **Stitch Design** (`antigravity-plugins-official/plugin/stitch`), **Figma** (`antigravity-plugins-partners/plugin/figma`), **Canva** (`.../canva`), **Mobbin** (`.../mobbin`), **Designkit** (`.../designkit`), **Wixel** (`.../wixel`) | Live prompt-to-canvas UI exploration, Figma Code Connect & tokens, 600k+ real app screen patterns, brand/social decks |
| **Editorial & Research** | **Deep Review** (`antigravity-plugins-official/plugin/deep-review`), **Tavily** (`antigravity-plugins-partners/plugin/tavily`), **Keenable** (`.../keenable`), **Keenable SELECT** (`.../keenable-select`), **Context7** (`.../context7`) | Interactive PDF/manuscript margin review & citation repair, deep web crawling into tables, up-to-date library docs |
| **Robotics & Hardware** | **CAD and Simulation** (`antigravity-plugins-official/plugin/cad`), **Robotics Hardware Design** (`.../robotics-hardware-design`), **Robotics Overview** (`.../robotics-overview`) | Parametric 3D CAD, PCBs, 2D DXF/DWG, FEA/CFD/SPICE simulation, 3D printing & MuJoCo robot fixtures with live 3D sidecar viewer |
| **Science & Discovery** | **Scientific Literature** (`dataset-curator`, `citation-checker`), **Structural Biology** (AlphaFold, PDB, Mol* 3D Viewer), **Genomics** (AlphaGenome, ClinVar, gnomAD), **Chemistry** (RDKit, ChEMBL, PubChem), **Mass Spectrometry** (`.../mass-spectrometry`), **Earth Science** (`.../earth-science`) | Peer-reviewed literature extraction, citation verification, 3D protein visualization, variant scoring, cheminformatics, geospatial analysis |
| **Marketing, Legal & Biz** | **Semrush** (`antigravity-plugins-partners/plugin/semrush`), **Stripe** (`.../stripe`), **Syntheia** (`.../syntheia`), **Midpage** (`.../midpage`), **Lawstronaut** (`.../lawstronaut`), **Legal Data Hunter** (`.../legal-data-hunter`), **Descrybe** (`.../descrybe-legal-engine`), **LegalZoom** (`.../legalzoom`), **Bird** (`.../bird`), **Zapier** (`.../zapier`) | Live SEO/PPC/competitor traffic, payments/billing ops, contract clause redlining, primary legal research across 230+ jurisdictions, omnichannel comms |
| **Data, Cloud & Security** | **GitHub** (`antigravity-plugins-official/plugin/github`), **Data Agent Kit** (`.../data-agent-kit-plugin`), **Databricks** (`antigravity-plugins-partners/plugin/databricks`), **Supabase** (`.../supabase`), **Cloudflare** (`.../cloudflare`), **Vercel** (`.../vercel-plugin`), **Netlify** (`.../netlify`), **Aiven** (`.../aiven`), **Neo4j** (`.../neo4j`), **Braintrust** (`.../braintrust`), **SonarQube** (`.../sonarqube`), **Orca Security** (`.../orca-security`), **Endor Labs** (`.../endor-labs-agent-kit`), **Auth0** (`.../auth0`), **Harness** (`.../harness-antigravity`) | PR/CI triage, cloud lakehouse & Postgres/GraphRAG ops, agent evals, SAST/SCA/cloud security posture, edge deployments |
| **Productivity & Notes** | **Notion** (`antigravity-plugins-partners/plugin/notion`), **Linear** (`.../linear`), **ClickUp** (`.../clickup`), **Obsidian** (`.../obsidian`), **Any.do** (`.../anydo`) | Specs, issue tracking, local Markdown Second-Brain vaults, and personal/team task management |

---

## 2. Headless CLI & Local Sandbox Power Tools (Zero-GUI Reproducibility)

Tools that AI agents can drive deterministically inside the terminal sandbox to verify real outputs:

| Domain | Verified CLI / Engine Tools |
| :--- | :--- |
| **Video, Audio & Loudness** | [FFmpeg & `ffprobe`](https://ffmpeg.org/) (`ebur128`, `loudnorm`, `astats`), [faster-whisper](https://github.com/SYSTRAN/faster-whisper) (local timestamped speech-to-text), [SoX](https://sourceforge.net/projects/sox/), [MediaInfo](https://mediaarea.net/en/MediaInfo), [Shaka Packager](https://github.com/shaka-project/shaka-packager), [c2patool](https://github.com/contentauth/c2patool) |
| **3D, Vector, Raster & Print** | [Blender (`blender --background`)](https://www.blender.org/), [Inkscape CLI](https://inkscape.org/), [sharp](https://sharp.pixelplumbing.com/), [ImageMagick (`magick`)](https://imagemagick.org/), [ExifTool](https://exiftool.org/), [Ghostscript (`gs`)](https://www.ghostscript.com/), [Poppler (`pdfinfo`, `pdftotext`, `pdftoppm`)](https://poppler.freedesktop.org/) |
| **Documents, Decks & Publishing** | [Pandoc](https://pandoc.org/), [Typst](https://typst.app/), [LaTeX / TeX Live](https://www.tug.org/texlive/), [LibreOffice (`--headless`)](https://www.libreoffice.org/), [Mermaid CLI](https://mermaid.js.org/), [Pagefind](https://pagefind.app/) |
| **Data, Math, Quantum & Automation** | [Python (`sqlite3`, `csv`, `decimal`, `statistics`)](https://docs.python.org/3/), [DuckDB](https://duckdb.org/), [Polars](https://pola.rs/), [pandas](https://pandas.pydata.org/), [SciPy](https://scipy.org/), [scikit-learn](https://scikit-learn.org/), [Qiskit](https://www.ibm.com/quantum/qiskit), [n8n](https://n8n.io/) (self-hostable workflow automation), [jq](https://jqlang.org/) |
| **Quant Markets & Work Dashboards** | [OpenBB Platform](https://openbb.co/) (open-source equities/FX/crypto/macro research), [TradingView Lightweight Charts](https://github.com/tradingview/lightweight-charts), [Evidence.dev](https://evidence.dev/) (Markdown + SQL dashboards), [Apache Superset](https://superset.apache.org/), [Metabase](https://www.metabase.com/), [GitTrend (`gittrend.io`)](https://gittrend.io/) (rising OSS discovery) |
| **Code, Network, Web3, A11y & Security** | [Node.js `node --test`](https://nodejs.org/api/test.html), [Biome](https://biomejs.dev/), [ESLint](https://eslint.org/), [Ruff](https://docs.astral.sh/ruff/), [uv](https://docs.astral.sh/uv/), [Playwright](https://playwright.dev/), [axe-core](https://github.com/dequelabs/axe-core), [Lighthouse CI](https://github.com/GoogleChrome/lighthouse-ci), [Foundry (`forge`)](https://book.getfoundry.sh/), [Wireshark / `tshark`](https://www.wireshark.org/), [gitleaks](https://github.com/gitleaks/gitleaks), [TruffleHog](https://github.com/trufflesecurity/trufflehog), [ShellCheck](https://www.shellcheck.net/), [actionlint](https://github.com/rhysd/actionlint), [zizmor](https://github.com/woodruffw/zizmor) |

---

## 3. Specialized Domain Platforms (When Dedicated Desktop / Cloud Tools Apply)

| Discipline | Industry-Standard Platforms |
| :--- | :--- |
| **UI/UX, Brand, Print & Motion** | [Figma](https://www.figma.com/), [Penpot](https://penpot.app/) (open source), [Affinity](https://www.affinity.studio/), [Adobe Creative Cloud](https://www.adobe.com/creativecloud.html), [Scribus](https://www.scribus.net/), [Rive](https://rive.app/), [LottieFiles](https://lottiefiles.com/), [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve), [OpenColorIO](https://opencolorio.org/), [Remotion](https://www.remotion.dev/), [Motion Canvas](https://motioncanvas.io/) |
| **Audio DAWs & Restoration** | [REAPER](https://www.reaper.fm/), [Audacity](https://www.audacityteam.org/), [Ardour](https://ardour.org/), [Logic Pro](https://www.apple.com/logic-pro/), [Ableton Live](https://www.ableton.com/), [Pro Tools](https://www.avid.com/pro-tools), [iZotope RX](https://www.izotope.com/en/products/rx.html), [Youlean Loudness Meter](https://youlean.co/youlean-loudness-meter/) |
| **Hardware, EDA, Firmware & CAD** | [KiCad](https://www.kicad.org/) (open-source PCB/schematic), [Altium](https://www.altium.com/), [LTspice](https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html), [ngspice](https://ngspice.sourceforge.io/), [FreeCAD](https://www.freecad.org/), [OpenSCAD](https://openscad.org/) (code-driven parametric CAD!), [Onshape](https://www.onshape.com/), [Zephyr RTOS](https://www.zephyrproject.org/), [PlatformIO](https://platformio.org/), [ROS 2](https://docs.ros.org/) |
| **Hard-Skill Spaced Repetition & Knowledge** | [Anki](https://apps.ankiweb.net/) (open-source FSRS spaced-repetition flashcards—agents can generate `.tsv`/`.apkg`-ready Q&A decks directly!), [roadmap.sh](https://roadmap.sh/) (interactive role/skill trees, graded project specs & question banks), [Obsidian](https://obsidian.md/) (plain-Markdown local vault), [Zotero](https://www.zotero.org/) (citation & PDF library) |

---

## 4. Enterprise Tech Radar & Self-Hosted Open-Source SaaS Replacement Matrix (`2026 License-Audited`)

Before adopting any trending repository or replacing commercial SaaS with self-hosted open source (`r/selfhosted`), run a **4-Check Tech Radar Gate (`Adopt / Trial / Assess / Hold`)**:
1. **License & Legal Fit (`SPDX`)**: Distinguish true OSI-permissive open source (`MIT`, `Apache-2.0`, `PostgreSQL`, `BSD`) from copyleft (`AGPLv3`) and source-available *fair-code* (`Sustainable Use License`—restricts commercial white-labeling/resale).
2. **Production Vitality & Security**: Verify recent commit/release cadence, maintainer bus-factor (`> 2` active maintainers), [`OSV.dev`](https://osv.dev/) vulnerability history, and unfiltered workplace failure reports on **[Hacker News](https://news.ycombinator.com/)** and **`r/ExperiencedDevs`**.
3. **Enterprise Governance**: Confirm `OIDC/SAML SSO`, `RBAC`, audit logs, and clean data export (`SQL`, `Parquet`, `Markdown`, `JSON`).
4. **Honest Day-2 Ops TCO**: Include VPS/cloud compute + automated encrypted off-site backups + patching/on-call hours before claiming `"free vs SaaS"`.

| Enterprise Need | Commercial SaaS Baseline | Audited Self-Hosted / Open-Source Alternatives | License Model | Key 2026 Architecture Trade-Off |
| :--- | :--- | :--- | :--- | :--- |
| **Observability & APM** | Datadog, New Relic, Grafana Cloud | **[OpenTelemetry](https://opentelemetry.io/)** + **[SigNoz](https://signoz.io/)**, **[Grafana](https://grafana.com/)** + **[Prometheus](https://prometheus.io/)**, **[Perses](https://perses.dev/)**, **[Vector](https://vector.dev/)** / **[Fluent Bit](https://fluentbit.io/)** | `Apache-2.0` / `MIT` core / `AGPLv3` | `SigNoz` unifies traces/metrics/logs on one ClickHouse store (simpler than 4-part LGTM); `Perses` enables GitOps dashboards-as-code |
| **Workflow & AI Automation** | Zapier, Make, Workato | **[Activepieces](https://www.activepieces.com/)**, **[Windmill](https://www.windmill.dev/)**, **[Kestra](https://kestra.io/)**, **[n8n](https://n8n.io/)** | `MIT` / `AGPLv3` / `Apache-2.0` / *Fair-Code* | `Activepieces` (`MIT`) & `n8n` excel at visual/chat ops; `Windmill` (`Python/TS/Go` + RBAC) & `Kestra` (YAML) win for code/GitOps teams |
| **Relational DB & BaaS** | Managed Cloud DBs, Firebase | **[PostgreSQL](https://www.postgresql.org/)**, **[Supabase](https://supabase.com/)**, **[PocketBase](https://pocketbase.io/)**, **[Appwrite](https://appwrite.io/)** | `PostgreSQL` / `Apache-2.0` / `MIT` / `BSD-3` | `PostgreSQL` (`+ pgvector`) is the gold standard; `PocketBase` packs SQLite+Auth+Realtime in 1 Go binary for lean internal/edge apps |
| **BI & Work Dashboards** | Tableau, Looker, PowerBI | **[Apache Superset](https://superset.apache.org/)**, **[Metabase](https://www.metabase.com/)**, **[Evidence.dev](https://evidence.dev/)** | `Apache-2.0` / `AGPLv3` / `MIT` | `Evidence.dev` versions dashboards as pure Markdown + SQL in Git; `Metabase` gives non-technical teams instant visual exploration |
| **Private LLM & AI Gateway** | Cloud-only Chat / API SaaS | **[vLLM](https://docs.vllm.ai/)**, **[llama.cpp](https://github.com/ggml-org/llama.cpp)**, **[Ollama](https://ollama.com/)**, **[Open WebUI](https://openwebui.com/)**, **[LiteLLM](https://www.litellm.ai/)** | `Apache-2.0` / `MIT` | `vLLM` maximizes multi-user GPU throughput; `llama.cpp`/`Ollama` dominate Apple Silicon/workstations; `LiteLLM` unifies budget caps |
| **Identity, SSO & Secrets** | Auth0, Okta, 1Password Teams | **[Keycloak](https://www.keycloak.org/)**, **[Vaultwarden](https://github.com/dani-garcia/vaultwarden)** / **[Bitwarden](https://bitwarden.com/)** | `Apache-2.0` / `GPL-3.0` | `Keycloak` provides full enterprise `OAuth 2.1`, `OIDC`, `SAML`, and `WebAuthn/Passkeys` without per-MAU pricing cliffs |
| **Self-Hosted PaaS & Proxy** | Heroku, Render, Vercel Pro | **[Coolify](https://coolify.io/)**, **[Dokploy](https://dokploy.com/)**, **[Caddy](https://caddyserver.com/)**, **[Traefik](https://traefik.io/)** | `Apache-2.0` | Git-push preview deployments, automatic Let's Encrypt TLS, and Docker/Compose rollbacks on commodity VPS/bare-metal |
| **Projects, Wiki & Docs** | Jira, Notion, Google Docs/Drive | **[Plane](https://plane.so/)**, **[Outline](https://www.getoutline.com/)**, **[Nextcloud](https://nextcloud.com/)**, **[Paperless-ngx](https://docs.paperless-ngx.com/)** | `AGPLv3` / `BSL` / `GPL-3.0` | Sovereign on-prem collaboration + OCR searchable invoice/contract archiving (`Paperless-ngx`) for strict privacy jurisdictions |
| **Search, Web Analytics & Errors** | Algolia, GA4, Sentry SaaS | **[Meilisearch](https://www.meilisearch.com/)**, **[Umami](https://umami.is/)**, **[Plausible](https://plausible.io/)**, **[GlitchTip](https://glitchtip.com/)** | `MIT` / `AGPLv3` | Cookie-free GDPR/UU-PDP-friendly analytics (`Umami`) and lightweight Sentry-SDK-compatible error tracking (`GlitchTip`) |

---

## 5. Late-2026 Critical Protocol & Toolchain Updates ("Current Needs Across All Tools")

1. **Model Context Protocol (`MCP 2026-07-28` Stateless & `OAuth 2.1` Baseline)**:
   - **Transports**: Use **`stdio`** for local subprocesses (env-scoped credentials) and **`Streamable HTTP`** (`/mcp`) for remote servers (legacy stateful HTTP+SSE is deprecated; core requests are stateless with mandatory server capability discovery & Multi Round-Trip Requests `MRTR`).
   - **Remote Security**: Remote HTTP MCP servers act strictly as **OAuth 2.1 Resource Servers** enforcing **`PKCE`**, **[`RFC 9728`](https://www.rfc-editor.org/rfc/rfc9728)** (*Protected Resource Metadata*), and **[`RFC 8707`](https://www.rfc-editor.org/rfc/rfc8707)** (*Resource Indicators* binding tokens to the exact target MCP endpoint).
   - **Interactive UI**: Pair tool outputs with **`SEP-1865` MCP Apps (`ui://`)** or Antigravity **Generative UI** when interactive visual inspection beats raw JSON dumps.
2. **The Open AI Context Triad (`AGENTS.md` + `SKILL.md` + `/llms.txt`)**:
   - **`AGENTS.md`**: Root workspace operating contract for internal coding & knowledge agents (`< 200` lines).
   - **`.agents/skills/<name>/SKILL.md`**: On-demand progressive-disclosure domain playbooks ([`agentskills.io`](https://agentskills.io/specification)).
   - **`/llms.txt` ([`llmstxt.org`](https://llmstxt.org/))**: Root website index exposing clean `.md` documentation URLs to external AI assistants and search agents without HTML nav noise.
3. **High-Velocity Default Toolchains (2026 Production Standard)**:
   - **Python**: `uv` (`uv run`, `uv.lock`, PEP 723 inline script metadata) + `Ruff` (lint + format).
   - **TypeScript / Web**: `Biome` (or `Oxlint`) + `Vite` (`Rolldown`) + native Node TypeScript execution & `node --test` + `Playwright`.
   - **Data Analytics**: Embedded `DuckDB` + `Polars` + `Parquet` / `Apache Iceberg` first before provisioning distributed Spark clusters on `< 100 GB` workloads.
