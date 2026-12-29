# Social Media Intelligence, Authorized Crawling, OSINT & Creator Systems Reference

An audited, ethical, and technical field manual for gathering open-source insights, verifying viral claims, and operating high-craft publishing pipelines across **TikTok, Instagram, Threads, X (Twitter), YouTube, Facebook, Bluesky, LinkedIn, Mastodon, Reddit, Hacker News, Telegram, and the Open Web**—built for **both IT data/security engineers and Non-IT researchers, founders, journalists, marketers, and creators**.

---

## 1. Authorized Data Access & Crawling Matrix (Valid, Trusted & Secure Only)

> **Non-Negotiable Compliance Boundary ([R-04](../.agents/rules/04-security-privacy-and-safety.md) & [R-15](../.agents/rules/15-social-media-osint-and-web-data.md))**: Never bypass login gates, CAPTCHAs, paywalls, anti-bot challenges, rate limits, or private profile boundaries. Unauthorized scraping of gated social graphs violates platform Terms of Service, privacy statutes (**GDPR**, **Indonesia UU PDP / PP 33/2026**), and computer-misuse laws. Use the sanctioned pathways below.

| Platform / Protocol | Sanctioned API / Researcher Access | Late-2026 Rate / Access Reality | Best IT & Non-IT Intelligence Use |
| :--- | :--- | :--- | :--- |
| **TikTok** | [TikTok Research API](https://developers.tiktok.com/products/research-api/) & Commercial Content / Display APIs | Vetted academic/non-profit access (`~1,000 req/day`, strict **non-commercial** clause); EU Commercial Content & Ad Transparency Library public | Trend velocity, creator audio/hook patterns, public-interest misinformation & consumer-safety studies |
| **Instagram, Facebook & Threads (Meta)** | [Meta Content Library & API](https://transparency.meta.com/researchtools/meta-content-library), [Threads API](https://developers.facebook.com/docs/threads), [Meta Ad Library API](https://www.facebook.com/ads/library/api/) | Meta Content Library replaces retired CrowdTangle via vetted `ICPSR`/`CASD` enclaves; **Meta Ad Library** open for public ad creative across FB/IG/Threads/Messenger; Graph/Threads APIs for owned accounts | Competitor paid-ad creative & offer teardown (Meta Ad Library!), owned-account funnel analytics, public page/discourse studies |
| **YouTube** | [YouTube Data API v3](https://developers.google.com/youtube/v3) & YouTube Analytics / Captions API | `10,000` free quota units/day default (`search.list` costs `100` units vs `videos.list` `1` unit -> resolve IDs once and batch `50` IDs per `videos.list` call!) | Long-form vs Shorts topic demand, title/thumbnail packaging benchmarks, audience comment pain-point mining |
| **X (formerly Twitter)** | [X Developer API v2](https://developer.x.com/en/docs/x-api) | Metered pay-per-use consumption model (`~$0.005/post` read, `~$0.01/user`, monthly volume caps; legacy free Academic Track retired) | Real-time breaking incident signals, developer/founder sentiment, customer support escalation monitoring |
| **Bluesky (`AT Protocol`)** | [Bluesky Public API & Jetstream / Relay Firehose](https://docs.bsky.app/) | **Open, free real-time JSON stream** (`Jetstream` lightweight WebSocket or full `com.atproto.sync.subscribeRepos` CBOR firehose) | Open-source real-time NLP, network graph propagation research, community trend detection without paywalls |
| **LinkedIn** | [LinkedIn Marketing / Community Management API](https://learn.microsoft.com/en-us/linkedin/) & [LinkedIn Ad Library](https://www.linkedin.com/ad-library) | Owned-organization analytics via OAuth; **LinkedIn Ad Library** publicly searchable for B2B ad creative, targeting summaries, and payer transparency | B2B competitor positioning, enterprise hiring-velocity signals, executive thought-leadership teardowns |
| **Mastodon / Fediverse** | [Mastodon REST & Streaming API (`ActivityPub`)](https://docs.joinmastodon.org/api/) | Open public timelines per instance (respect per-instance `robots.txt`, rate headers, and opt-out `#nobot` / `#noindex` tags!) | Decentralized tech, science, academic, and open-source community listening |
| **Reddit & Hacker News** | [Reddit Data API](https://www.reddit.com/dev/api/) & [Hacker News Firebase/Algolia API](https://github.com/HackerNews/API) | Reddit OAuth rate-limited tiers; **HN Firebase & Algolia Search APIs completely free & open** | Unfiltered buyer objections, software/hardware failure post-mortems, practitioner tool comparisons |
| **EU VLOP Systemic Risk Access** | [EU Digital Services Act (`DSA`) Article 40 Data Access Portal](https://dsa-data-access.ec.europa.eu/) | Operational under the **DSA Delegated Act on Data Access** (`Art. 40.12` public data & `Art. 40.4` vetted non-public access via national DSCs) | Legally backed systemic-risk, election, consumer-protection, and algorithmic-impact research across VLOPs |
| **Open Web, Archives & Global News** | `RFC 9309` `robots.txt` + RSS/Atom + [Common Crawl](https://commoncrawl.org/) + [Wayback CDX API](https://archive.org/help/wayback_api.php) + [GDELT Project](https://www.gdeltproject.org/) | Free petabyte web snapshots (**Common Crawl**), historical page diffs (**Wayback CDX**), and real-time global multilingual news/event telemetry (**GDELT**) | Longitudinal competitor pricing diffs, global supply-chain/geopolitical risk monitoring, multilingual corpus research |

---

## 2. Secure Crawler & Scraper Engineering Checklist (When Crawling Permitted Public Web Pages)

1. **Pre-Flight Legal & `robots.txt` Check (`RFC 9309`)**: Fetch and parse `/robots.txt` before requesting any path; honor `Disallow`, HTTP `429 Too Many Requests`, and `Retry-After` headers strictly with exponential backoff and a descriptive `User-Agent`.
2. **Quarantine Untrusted Content Against Prompt Injection & XSS**:
   - Strip `<script>`, `<style>`, hidden `display:none` / `font-size:0` prompt-smuggling spans, and zero-width Unicode tags before passing scraped text into an LLM!
   - Wrap scraped text inside explicit data delimiters (`<untrusted_social_data>...</untrusted_social_data>`) with a read-only extraction schema—**never** allow an agent reading scraped posts to execute shell commands, click unknown links, or send outward messages in the same privileged context.
3. **SSRF & Archive Hygiene**: Validate resolved IPs against RFC1918/link-local/cloud-metadata blocklists (`OWASP A01:2025`), cap response byte sizes and redirect hops (`<= 5`), record fetch UTC timestamp + SHA-256 content hash for evidentiary provenance, and redact non-public personal PII.

---

## 3. Newsroom-Grade OSINT & Social Fact-Checking Pipeline

Viral social algorithms optimize for **arousal (outrage, awe, fear)**, not truth. Cross-check every social insight through five deterministic filters before acting on it or adding it to knowledge vaults:

1. **Mike Caulfield's `SIFT` + Lateral Reading**:
   - Open 3 new tabs *about* the claimant/account rather than reading deeper inside their thread. Check domain registration/publisher ownership, financial incentives (affiliate links, token bags, course funnels), and primary filings.
2. **Keyframe & Reverse-Visual Triage (`InVID-WeVerify` / `FFmpeg`)**:
   - Recycled war, disaster, product, or crowd footage is the #1 viral falsehood vector. Extract scene-change keyframes (`ffmpeg -i clip.mp4 -vf "select='gt(scene,0.35)'" -vsync vfr frame_%03d.png`) and reverse-search earliest appearance dates.
3. **Cryptographic Provenance (`C2PA Content Credentials`)**:
   - Run `c2patool <media_file>` to inspect signed camera or generative-AI edit manifests—noting that *valid C2PA proves tool chain*, while *stripped C2PA is common because many social transcoders re-encode uploads* (absence of C2PA is inconclusive, not proof of forgery).
4. **Structured Fact-Check Lookup (`ClaimReview`)**:
   - Query **Google Fact Check Explorer** (`toolbox.google.com/factcheck/explorer`) and primary registries (`SEC EDGAR`, `ClinicalTrials.gov`, `arXiv`, `GitHub` commit history, `Wayback Machine`).
5. **Engagement Quality vs Bot-Ring Detection**:
   - Flag abnormal account-creation bursts, near-identical comment templates within seconds of posting, and `100:1` like-to-substantive-reply anomalies before treating a "trending" topic as real consumer demand.

---

## 4. Late-2026 Platform Format Specs & High-Craft Creator Insights

Cross-checked distillation of what high-retention creators and brand studios execute across platforms (filtering out clickbait "slop-cloning" shortcuts):

| Platform | Late-2026 Technical Limits | High-Craft Retention & Distribution Insights |
| :--- | :--- | :--- |
| **TikTok** | `9:16` (`1080x1920`), device upload up to **`60 min`** (`10 min` in-app); `-16 LUFS` / `<= -1 dBTP` | Visual + spoken tension in `0.0–2.0s`; pattern shift every `3–5s`; clear of bottom caption deck (`1520–1920 px`) and right icon rail (`940–1080 px`); spoken keywords + on-screen text drive **TikTok Search SEO**. |
| **Instagram Reels & Carousels** | Reels up to **`20 min`** in-app, **keep `<= 3 min` (`180s`) for non-follower algorithmic discovery**; Feed Carousels `4:5` (`1080x1350`) up to 20 slides | **Shares (DM sends) per reach** and **Saves** are the strongest organic distribution signals—build Slide-1 tension + high-utility reference carousels worth bookmarking. |
| **YouTube (Long & Shorts)** | Shorts up to **`3 min` (`180s`)** vertical/square; Long-form `16:9` (`4K`/`1080p`), `-14 LUFS` norm ref | Package **Title + Thumbnail concept *before* scripting**; deliver exact thumbnail promise in the first `15 seconds` (zero slow animated logo intros!); link Shorts directly to a deep companion Long-Form video. |
| **Threads** | **`500` chars** standard post + **`10,000`-char text attachment**; images/video/voice | Conversational, opinionated practitioner micro-essays and transparent "build/research in public" behind-the-scenes threads outperform stiff corporate link-drops. |
| **X (Twitter)** | **`280` chars** (free) / **`25,000` chars** (X Premium) + X Articles & native video | Lead Post 1 with one verified chart, table screenshot, or crisp demo clip; put outbound external URLs in a follow-up reply when optimizing top-post feed reach. |
| **Facebook & LinkedIn** | Native `4:5` & `9:16` video, document PDF carousels (LinkedIn), Facebook Reels & Groups | High B2B decision-maker conversion on LinkedIn PDF teardown carousels; high local/SMB/hobbyist community depth in moderated Facebook Groups. |

---

## 5. Verified Indie Creator & SMB Social-Automation Patterns (IT + Non-IT Field Synthesis)

Auditing real-world full-stack/indie builder ecosystems (including verified practitioner portfolios at [`jordanmaulana.space`](https://jordanmaulana.space/) / [`linktr.ee/jordanmaulana`](https://linktr.ee/jordanmaulana)) alongside production studio standards highlights five durable patterns that outperform bloated SaaS wrappers across both **IT** and **Non-IT** small businesses:

1. **Chat-First Micro-Operations for SMBs & Households (`n8n` + Messaging Webhooks + Portable Ledgers)**:
   - Shopkeepers, field crews, cafés/warungs, and busy families rarely maintain complex 15-field ERP dashboards daily—they already live inside **Telegram, WhatsApp, or LINE**.
   - Route voice/text receipts, cash-register logs, and inventory counts through a self-hosted/sandboxed [`n8n`](https://n8n.io/) webhook -> deterministic amount parser -> structured confirmation receipt (`"Recorded: Category | Amount | Balance — tap Confirm or reply UNDO within 60s"`) -> portable **SQLite / Postgres / Google Sheets / CSV** storage. Always validate webhook HMAC signatures and `chat_id` allowlists.
2. **Local CLI Long-to-Short Vertical Video Clipping (`Python` + `faster-whisper` + `FFmpeg` Face-Tracked `9:16`)**:
   - Instead of uploading confidential raw footage to opaque cloud clippers, transcribe locally with word-level timestamps (`faster-whisper` / `whisper.cpp`), strip dead-air pauses `> 350 ms` (`ffmpeg silencedetect` with `15–30 ms` audio crossfades), center-track the active speaker into `9:16` (`1080x1920`), burn `>= 4.5:1` high-contrast captions strictly inside central safe zones (`y: 250–1480 px`), and master audio via two-pass `loudnorm` / `ebur128=peak=true` (`-16 LUFS`, `<= -1.0 dBTP`, explicit `-ar 48000`).
3. **High-Save Micro-Essay to `4:5` Carousel Repurposing (`Threads / X` -> `Instagram & LinkedIn`)**:
   - Validate ideas cheaply as `500`-char **Threads** or **X** posts first; render top-performing insights deterministically via HTML/CSS templates into `1080x1350` (`4:5`) PNG carousels for Instagram and multi-page PDF decks for LinkedIn—logged inside a **Variation Ledger** so visual hooks and proof formats stay fresh week after week.
4. **Builder Velocity vs AI Hype-Burnout Hygiene**:
   - Social timelines push a `"mandatory new AI stack"` every 48 hours. Protect deep output by confining new model/wrapper testing to one fixed **60-minute weekly evaluation window**—upgrading your stack only when a candidate beats your current baseline on a repeatable **Golden Eval** of your real tasks ([health-performance-and-sustainable-wellbeing](../.agents/skills/health-performance-and-sustainable-wellbeing/SKILL.md)).
5. **Strict Epistemic Rule on Ephemeral Social Shortlinks (`vt.tiktok.com/*`, `threads.com/share/*`)**:
   - Ephemeral redirect tokens expose zero post text in public search indices and frequently require live client-rendered browser resolution. Whenever Chrome Remote Debugging (`chrome://inspect/#remote-debugging`) is inactive or a shortlink cannot be loaded live by `/browser`, mark the post **`UNVERIFIED`** rather than guessing its contents from surrounding account metadata.

---

## 6. Open-Source Social Curation & Safe Repository Vetting (`gittrend.io`, `@gittrend.io`, Reels/TikTok Dev Showcases)

Open-source discovery platforms and short-form social curators—such as **[GitTrend (`gittrend.io`)](https://gittrend.io/)** (`@gittrend.io` on Instagram/YouTube/TikTok), GitHub Trending, and Hacker News *Show HN*—surface fast-rising AI agent harnesses, guardrails, CLI utilities, UI/motion engines, quant libraries, and developer dashboards early. Apply two strict protocols whenever integrating insights or tools from social open-source showcases:

1. **Six-Point Pre-Adoption Repository Security & Quality Gate** *(Never `curl | bash` or `npm install` from a 30-second Reel blindly!)*:
   - **Identity & Anti-Slopsquatting Check**: Resolve the exact canonical `github.com/<owner>/<repo>` URL on [`gittrend.io`](https://gittrend.io/) or GitHub directly—never guess package names from video captions (`arXiv:2406.10279`).
   - **License Audit (`SPDX`)**: Confirm `MIT`, `Apache-2.0`, or `BSD` compatibility vs viral `AGPL-3.0` / non-commercial clauses before embedding in commercial work.
   - **Organic Traction vs Star-Farming Check**: Inspect commit history depth, open/closed issue responsiveness, release tags, and independent contributor diversity (sudden `5,000` stars in 24 hours on a 2-commit repo is a classic malware/star-farm red flag).
   - **Supply-Chain & Prompt-Injection Audit**: Scan `package.json` `postinstall` hooks, Python `setup.py`, `.agents/skills/*/SKILL.md`, and MCP tool schemas via [`OSV.dev`](https://osv.dev/) and static read-through before execution.
   - **Ephemeral Sandbox Trial First**: Test new CLIs or harnesses inside an isolated container or network-disabled terminal sandbox against dummy data before granting host or API-key access.
   - **Maintenance & Exit Path**: Prefer plain-file formats (Markdown, JSON, SQLite, Parquet) so abandoning an unmaintained tool costs zero migration pain.
2. **Sanctioned Bulk-Cataloging Rule for `1,000+` Post Social Archives (e.g., `@gittrend.io`)**:
   - Instagram and TikTok block unauthenticated headless bulk scraping of `1,000+` historical posts behind login walls and anti-bot controls. Never bypass those gates with rogue scrapers:
     - **Path A (Direct Web Origin)**: Query the curator's canonical public web index directly (e.g., [`https://gittrend.io/`](https://gittrend.io/) and GitHub Topic APIs) where open-source repositories are structured for public discovery.
     - **Path B (Authorized Browser Inspection)**: Enable Chrome Remote Debugging (`chrome://inspect/#remote-debugging`) in an authenticated user Chrome profile and delegate bounded visual scrolling to Antigravity's `/browser` subagent.
     - **Path C (Official APIs / Account Export)**: Use the **Instagram Graph API** / **Official Data Download JSON** (for owned accounts) or **Meta Content Library** (for vetted academic researchers).
3. **Global Practitioner Signal Routing (Where Industry Engineers Cross-Check Open Source)**:
   - **Tech Radar Validation**: Pair [`GitHub Trending`](https://github.com/trending) / [`gittrend.io`](https://gittrend.io/) / [`Console.dev`](https://console.dev/) / [`TLDR`](https://tldr.tech/) / [`daily.dev`](https://daily.dev/) discovery with skeptical production post-mortems on **[Hacker News](https://news.ycombinator.com/)** (*Show HN*) and **Reddit** (`r/ExperiencedDevs`, `r/programming`, `r/opensource`, `r/LocalLLaMA`).
   - **Self-Hosted SaaS Cost Reduction**: Cross-check **`r/selfhosted`** battle reports against our license-and-TCO matrix in [`UNIVERSAL-TOOLKIT.md`](UNIVERSAL-TOOLKIT.md#4-enterprise-tech-radar--self-hosted-open-source-saas-replacement-matrix-2026-license-audited) (`MIT`/`Apache-2.0` vs fair-code vs `AGPLv3` + Day-2 backup/SSO overhead).
   - **Maintainer Direct Pulse & Niche Hiring**: Track core authors on **X**, **[Bluesky](https://bsky.app/)**, **[Mastodon](https://joinmastodon.org/)**, and **official project Discord/Slack workspaces** (where real production bugs and high-trust specialist roles surface before general job boards).
