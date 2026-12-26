# aiz-infographic — merged reference docs

Every reference, style, palette, preset, prompt, snippet, README, and license file of the `aiz-infographic` module, other than its playbook (`references/aiz-infographic/playbook.md`), is concatenated below. Each original file is one section headed `## File: <path>`, where <path> is the file's path relative to `references/aiz-infographic/` (the module's original folder). To find a file a playbook mentions, search for `## File: ` followed by that path.

## Contents (98 files)

- `## File: README.md`
- `## File: references/_design-docs/new-templates-design-brief.md`
- `## File: references/_gallery.html`
- `## File: references/_standalone-extraction.md`
- `## File: references/actionable-frameworks.md`
- `## File: references/brand-extraction.md`
- `## File: references/canvases/bento-box.md`
- `## File: references/canvases/dashboard.md`
- `## File: references/canvases/editorial.md`
- `## File: references/canvases/poster.md`
- `## File: references/compact-mode.md`
- `## File: references/creator-tools.md`
- `## File: references/elements/annotation.md`
- `## File: references/elements/badges.md`
- `## File: references/elements/callout-card.md`
- `## File: references/elements/charts.md`
- `## File: references/elements/comparison.md`
- `## File: references/elements/connectors.md`
- `## File: references/elements/data-widgets.md`
- `## File: references/elements/decorative.md`
- `## File: references/elements/icons.md`
- `## File: references/elements/layout.md`
- `## File: references/elements/maps.md`
- `## File: references/elements/progress-bars.md`
- `## File: references/elements/sparklines.md`
- `## File: references/elements/tagged-header.md`
- `## File: references/elements/text.md`
- `## File: references/export/figma-import.md`
- `## File: references/export/png-export.md`
- `## File: references/infographic-web-based.md`
- `## File: references/snippets/anatomical.md`
- `## File: references/snippets/callout-grid.md`
- `## File: references/snippets/circular-flow.md`
- `## File: references/snippets/comparison.md`
- `## File: references/snippets/fishbone.md`
- `## File: references/snippets/flowchart.md`
- `## File: references/snippets/funnel.md`
- `## File: references/snippets/geographic.md`
- `## File: references/snippets/grid-cards.md`
- `## File: references/snippets/hierarchical.md`
- `## File: references/snippets/iceberg.md`
- `## File: references/snippets/journey-path.md`
- `## File: references/snippets/kpi-panel-grid.md`
- `## File: references/snippets/list.md`
- `## File: references/snippets/mind-map.md`
- `## File: references/snippets/network-graph.md`
- `## File: references/snippets/process-flow.md`
- `## File: references/snippets/pyramid.md`
- `## File: references/snippets/quadrant.md`
- `## File: references/snippets/roadmap.md`
- `## File: references/snippets/sankey-flow.md`
- `## File: references/snippets/stat-spotlight.md`
- `## File: references/snippets/statistical.md`
- `## File: references/snippets/step-connector.md`
- `## File: references/snippets/swimlane.md`
- `## File: references/snippets/timeline.md`
- `## File: references/snippets/venn.md`
- `## File: references/social-media-copy.md`
- `## File: references/styles/_custom-template.md`
- `## File: references/styles/aizfographics-style.md`
- `## File: references/styles/ash.md`
- `## File: references/styles/blueprint.md`
- `## File: references/styles/chalkboard.md`
- `## File: references/styles/claude-light.md`
- `## File: references/styles/clean-minimal.md`
- `## File: references/styles/corporate.md`
- `## File: references/styles/cyberpunk.md`
- `## File: references/styles/editorial.md`
- `## File: references/styles/forge.md`
- `## File: references/styles/glassmorphism.md`
- `## File: references/styles/glasspaper.md`
- `## File: references/styles/grok-dark.md`
- `## File: references/styles/growth-hacking.md`
- `## File: references/styles/hand-drawn.md`
- `## File: references/styles/hermes.md`
- `## File: references/styles/oakmont.md`
- `## File: references/styles/obsidian-ledger.md`
- `## File: references/styles/openai-dark.md`
- `## File: references/styles/openclaw.md`
- `## File: references/styles/retro.md`
- `## File: references/styles/scrapbook.md`
- `## File: references/styles/signal.md`
- `## File: references/styles/standard-reserve.md`
- `## File: references/styles/terminal.md`
- `## File: references/styles/vercel-dark.md`
- `## File: references/templates/_signals.md`
- `## File: references/templates/allocation-breakdown.md`
- `## File: references/templates/case-study.md`
- `## File: references/templates/cheatsheet.md`
- `## File: references/templates/collection-showcase.md`
- `## File: references/templates/concept-explainer.md`
- `## File: references/templates/distribution-guide.md`
- `## File: references/templates/ecosystem-overview.md`
- `## File: references/templates/game-mechanics.md`
- `## File: references/templates/game-overview.md`
- `## File: references/templates/how-it-works.md`
- `## File: references/templates/report.md`
- `## File: references/viewer-features.md`

## File: README.md

# aiz-infographic

An infographic skill for AI agents — works inside Claude Code, Codex, Hermes, OpenClaw, Cursor, and any agent host that loads skills. Turns data and text into polished, self-contained HTML infographics with reliable PNG export.

<br>

<p align="center">
  <img src="examples/showcase/readme-banner.png" width="100%" alt="aiz-infographic — skill banner">
</p>

<br>

<p align="center">
  <img src="examples/showcase/styles-showcase.png" width="100%" alt="Styles showcase">
</p>

<br>

---

## Install

### Full install (skill + PNG export)

```bash
curl -fsSL https://raw.githubusercontent.com/aizzaku/aiz-infographic/main/install.sh | bash
```

Requires Node.js and Python 3.9+ on your PATH. Installs the skill, Playwright, and Chromium for the quality gate and PNG export.

### Skill only

```bash
npx skills add https://github.com/aizzaku/aiz-infographic
```

### Quality gate + PNG export only (if you skipped it above)

```bash
pip install "playwright>=1.40.0" && playwright install chromium
```

---

## Updating

There is no auto-update. Re-run whichever command you originally used:

```bash
# Full installer — overwrites the skill with the latest from main
curl -fsSL https://raw.githubusercontent.com/aizzaku/aiz-infographic/main/install.sh | bash

# Skill only
npx skills add https://github.com/aizzaku/aiz-infographic

# If you cloned the repo
cd path/to/aiz-infographic && git pull origin main
```

Already-generated infographics (HTML and PNG) are self-contained and unaffected by updates — only future generations use the new logic.

See [Releases](https://github.com/aizzaku/aiz-infographic/releases) for what changed in each version.

---

## What you get

Paste in your data or describe what you want. The skill designs, codes, and exports a production-quality infographic in one conversation.

- **HTML output** — fully self-contained, opens in any browser
- **PNG export** — 2x DPR via Playwright, ready to share or publish
- **In-browser editing** — click any text to edit it, adjust accent colors, undo/redo — no code required
- **Quality gate** — every output is rendered and checked before delivery: no clipped or overlapping text, no unreadable type, no weak contrast, no emoji or AI-style dashes, numbers that add up
- **Signal sheet** — optional companion that surfaces derived insights and second-order implications from the same data
- **Social copy** — optional X/LinkedIn/Instagram post copy generated alongside the visual
- **Agent-portable** — runs inside Claude Code, Codex, Hermes, OpenClaw, Cursor, and other agent hosts

---

## How it works

The skill uses a 5-layer reference system to compose infographics. You never need to understand this to use it — but here's the model.

<p align="center">
  <img src="examples/showcase/mental-model.png" width="100%" alt="The 5-layer system: Canvas → Snippet → Style → Element → Template">
</p>

| Layer | Role | Count |
|---|---|---|
| **Canvas** | Where things go — page architecture | 4 |
| **Snippet** | What section — embeddable content pattern | 27 |
| **Style** | How it looks — visual identity | 26 |
| **Element** | Building blocks — atomic UI primitives | 15 |
| **Template** | The full preset — content-type bundle | 11 |

**TEMPLATE = CANVAS + SNIPPETS + STYLE + ELEMENTS**

---

## Canvases

A canvas is the page architecture. It declares the slots that snippets plug into. Pick one based on the shape of the read, not the content type.

<p align="center">
  <img src="examples/showcase/canvases-showcase.png" width="100%" alt="The 4 canvases — bento-box, editorial, dashboard, poster">
</p>

- **bento-box** — default. Mixed-span card grid for most content.
- **editorial** — long-form read with body column + sidebar.
- **dashboard** — KPI row + mixed-width panels for metric snapshots.
- **poster** — one big diagram with compact supports around it.

---

## Elements

Atomic UI primitives — the building blocks every snippet is assembled from. Pick a snippet; the elements it needs get loaded automatically.

<p align="center">
  <img src="examples/showcase/elements-showcase.png" width="100%" alt="15 elements — text, layout, charts, data-widgets, icons, connectors, decorative, maps, comparison, annotation, badges, progress-bars, sparklines, callout-card, tagged-header">
</p>

15 elements cover text, layout, charts, icons, connectors, badges, sparklines, callouts, and more. You compose snippets out of these; you rarely touch them directly.

---

## Snippets

Section patterns — the content shape with no page chrome. Ordered by category: linear → grid → tree → matrix → flow → cycle → diagnostic → spatial → stats.

<p align="center">
  <img src="examples/showcase/snippets-showcase.png" width="100%" alt="All 27 snippets at a glance">
</p>

27 snippets, each with declared slot fit and density cap. The data shape picks the snippets; you pick the canvas. Templates pick both for known content types.

---

## Styles

26 visual identities, from dark editorial to brand-specific to playful. Pick by aesthetic — every style works across every canvas and snippet.

<p align="center">
  <img src="examples/showcase/styles-showcase.png" width="100%" alt="Styles showcase">
</p>

**Default:** `aizfographics-style` — dark, Bebas Neue + Montserrat, amber accent pair.

**Brand styles** (`openclaw`, `hermes`, `openai-dark`, `grok-dark`, `vercel-dark`, `claude-light`, `oakmont`, `standard-reserve`) activate automatically when the subject matches the brand. **Themed styles** (`forge`, `terminal`, `signal`, `cyberpunk`, `retro`, `glassmorphism`, `obsidian-ledger`, and more) match the vibe of the content.

---

## Usage

Once installed, trigger it in your agent host (Claude Code, Codex, Hermes, OpenClaw, Cursor, etc.) with any natural language request:

```
state of AI agents infographic
how does CRISPR work — turn it into a visual
ecosystem overview for the longevity science space
AI funding landscape 2025 cheatsheet
comparison of humanoid robots — blueprint style
case study infographic: how Notion grew to 30M users
```

### One-shot vs guided

The skill auto-detects which mode fits:

- **One-shot** — if you provide the data and the type is clear, it generates immediately
- **Guided** — if the request is open-ended, it walks you through canvas, sections, style, and color with tappable menus

Force one-shot: `just make it`, `here's everything`, `quick`
Force guided: `help me choose`, `walk me through`, `what layout`

### Finishing and exporting

When you're happy with the result, say `done`, `export`, `looks good`, or `ship it`. The skill runs the quality gate, fixes what it flags, then exports the PNG automatically.

---

## Templates

| Template | What it's for |
|---|---|
| `ecosystem-overview` | Landscape maps — players, categories, relationships |
| `cheatsheet` | Dense reference grids — commands, shortcuts, comparisons |
| `how-it-works` | Step-by-step process explainers |
| `concept-explainer` | Abstract ideas made visual — frameworks, mental models |
| `case-study` | Growth stories with outcome + mechanism + how-to-apply steps |
| `report` | Data-heavy multi-section briefings with KPIs |
| `allocation-breakdown` | Supply splits, budget breakdowns, vesting schedules |
| `distribution-guide` | Eligibility, tiers, claim steps |
| `game-overview` | Game mechanics, economy, faction comparisons |
| `game-mechanics` | Loop diagrams, reward structures, progression trees |
| `collection-showcase` | Item galleries with rarity and trait breakdowns |

Unmapped content types still work — the skill picks the best canvas and section patterns for what you provide.

---

## Output structure

```
output/
├── <name>.html             # canonical source — edit this
├── <name>.png              # 2x DPR PNG via Playwright
├── <name>-signals.html     # optional: derived insight sheet
├── <name>-signals.png
└── <name>-posts.md         # optional: X/LinkedIn/Instagram copy
```

The HTML is always the canonical file. The PNG is a snapshot of it. The signal sheet is a separate infographic surfacing math, comparisons, and second-order consequences the main visual doesn't show.

---

## Scripts

The skill runs these for you. They also work by hand on any generated file:

```bash
python scripts/inject.py output/<name>.html   # add in-browser editing + viewer features
python scripts/check.py  output/<name>.html   # quality gate: exit 0 = pass, 1 = errors found
python scripts/export.py output/<name>.html   # 2x PNG next to the HTML
```

`check.py` renders the page and fails on clipped or overlapping text, type under 11px, contrast under 4.5:1, emoji, em or en dashes, single-sided accent bars, boxed icons, unloaded fonts, and parts of a whole that do not sum to 100.

---

## Credits

- Install pattern modeled after [baoyu-skills](https://github.com/jimliu/baoyu-skills) by Jim Liu
- Distributed via [skills.sh](https://skills.sh)

---

NOTE: If you liked this skill and it helped, I would appreciate a star on aiz-infographic Github. Thank you.

## File: references/_design-docs/new-templates-design-brief.md

# New Template Design Briefs

11 templates to design. Each section includes: what it is, canvas, snippets, style hint, and ready-to-use mock data you can drop straight into the infographic generator to test your layout.

---

## 1. `tutorial`

**What it is:** Numbered, hands-on step-by-step guide. More prescriptive than `how-it-works` — includes warnings, tips, and expected outcomes per step.

**Canvas:** `bento-box`
**Snippets:** `process-flow`, `list`, `annotation`
**Accent:** pair #5 (blue → purple) — instructional tone

**Mock data:**

```
TOPIC: How to set up a Solana wallet from scratch
STEPS:
1. Download Phantom wallet from phantom.app (Chrome/Firefox extension or iOS/Android app)
   TIP: Only download from the official site. Beware of fake extensions.
2. Click "Create a new wallet" and set a strong password
   WARNING: This password only protects local access. It does not recover your wallet.
3. Write down your 12-word Secret Recovery Phrase on paper
   WARNING: Never screenshot or store digitally. Anyone with this phrase owns your funds.
4. Confirm the phrase by selecting words in the correct order
5. Your wallet is ready. Copy your public address from the top of the app.
   TIP: Your public address is safe to share — it's like an email address.

EXPECTED OUTCOME: A funded, secure Solana wallet ready for transactions
TIME TO COMPLETE: ~5 minutes
DIFFICULTY: Beginner
```

---

## 2. `concept-map`

**What it is:** Topic broken into branches, subtopics, and relationships. Good for "everything about X" overviews, knowledge maps, and subject breakdowns.

**Canvas:** `poster`
**Snippets:** `mind-map`, `hierarchical`, `network-graph`
**Accent:** pair #3 (lime → gold) — knowledge/education

**Mock data:**

```
CENTRAL TOPIC: DeFi (Decentralized Finance)

BRANCHES:
- Lending & Borrowing
  - Protocols: Aave, Compound, Morpho
  - Mechanism: Collateralized loans, interest rate models
  - Risk: Liquidation if collateral drops below threshold

- Trading
  - Protocols: Uniswap, Curve, dYdX
  - Mechanism: AMM (Automated Market Maker), order book hybrids
  - Risk: Impermanent loss, slippage

- Yield
  - Protocols: Yearn, Convex, EigenLayer
  - Mechanism: Strategy vaults, restaking, points
  - Risk: Smart contract risk, protocol dependency

- Stablecoins
  - Types: Fiat-backed (USDC), Crypto-backed (DAI), Algorithmic (FRAX)
  - Risk: De-peg, regulatory, collateral failure

- Infrastructure
  - Oracles: Chainlink, Pyth
  - Cross-chain: Layerzero, Wormhole
  - Wallets: Metamask, Safe

CONNECTIONS:
- Lending requires Oracles for price feeds
- Yield strategies depend on Lending + Trading protocols
- Stablecoins underpin all DeFi activity
```

---

## 3. `swot-analysis`

**What it is:** Classic 4-quadrant SWOT (Strengths, Weaknesses, Opportunities, Threats). Works for any product, company, protocol, game, or project.

**Canvas:** `bento-box`
**Snippets:** `quadrant`, `comparison`, `grid-cards`
**Accent:** pair #6 (green → cyan) for strategy; pair #4 (red → pink) for competitive/defensive framing

**Mock data:**

```
SUBJECT: Solana blockchain (as of 2026)

STRENGTHS:
- Fastest L1: ~65,000 TPS theoretical; ~2,000 TPS sustained
- Sub-cent transaction fees ($0.00025 avg)
- Strong DeFi + NFT ecosystem (Phantom, Jupiter, Magic Eden)
- Firedancer client adds client diversity and throughput
- Developer growth: 2nd largest by GitHub commits

WEAKNESSES:
- History of network outages (2021-2022 incidents)
- High validator hardware requirements (~$10k+ setup)
- Single client until Firedancer launches fully
- VC-heavy initial token distribution perception

OPPORTUNITIES:
- Consumer apps (payments, gaming, social) gaining traction
- Institutional products: Solana ETF filings in progress
- Mobile-first with Saga/Seeker phones
- AI agent wallets trending toward Solana for speed/cost

THREATS:
- Ethereum L2s (Base, Arbitrum) closing speed/cost gap
- Regulatory uncertainty on PoS tokens as securities
- Firedancer launch risk (new code = new bugs)
- ETH brand recognition remains dominant with institutions
```

---

## 4. `stat-story`

**What it is:** Data-first narrative with big statistics as the hero. Heavier on numbers and charts than `report`. Reads like a "by the numbers" feature piece.

**Canvas:** `editorial`
**Snippets:** `statistical`, `kpi-panel-grid`, `timeline`
**Accent:** pair #1 (amber → orange) — data/finance energy

**Mock data:**

```
HEADLINE: The Solana DeFi Surge: By The Numbers (Q1 2026)

HERO STAT: $18.4B Total Value Locked — up 340% YoY

KEY STATISTICS:
- $18.4B TVL (Jan 2026), up from $4.2B (Jan 2025)
- 4.2M daily active wallets — highest ever on any chain
- $2.1B daily DEX volume — Jupiter accounts for 68%
- 1.1B transactions in Q1 2026 alone
- Average fee: $0.00021 per transaction
- Stablecoin supply on Solana: $9.8B (USDC: 71%, USDT: 22%)

TIMELINE:
- Jan 2025: TVL $4.2B, 900K daily wallets
- Apr 2025: Firedancer testnet launch — confidence spike
- Jul 2025: Solana ETF filing by Grayscale
- Oct 2025: TVL hits $10B for first time
- Jan 2026: $18.4B TVL, 4.2M daily wallets

BREAKDOWN BY CATEGORY:
- Liquid Staking: 38% of TVL ($7.0B) — Marinade, Jito
- DEX Liquidity: 29% ($5.3B) — Jupiter, Raydium, Orca
- Lending: 21% ($3.9B) — Kamino, Marginfi
- Other (Perps, RWA, etc.): 12% ($2.2B)

INSIGHT: Solana processed more transactions in Q1 2026 than Ethereum + all its L2s combined.
```

---

## 5. `research-findings`

**What it is:** Visual summary of a survey, study, or research report. Shows methodology, key findings, and takeaways. Good for industry reports and original research.

**Canvas:** `bento-box`
**Snippets:** `statistical`, `comparison`, `funnel`
**Accent:** pair #6 (green → cyan) — analytical/academic tone

**Mock data:**

```
STUDY: Developer Experience in Web3 — Annual Survey 2026
CONDUCTED BY: Electric Capital + Alchemy
SAMPLE: 3,847 active blockchain developers (GitHub commit activity in last 90 days)
DATE: February 2026

METHODOLOGY:
- Online survey, Jan 3–31 2026
- Respondents recruited via GitHub, Discord, X developer communities
- Verified by at least 1 on-chain transaction in past 6 months

KEY FINDINGS:
1. 68% of new devs in 2025 chose Solana as primary chain (up from 31% in 2023)
2. Ethereum still leads total active developers: 4,200 vs Solana's 2,800
3. Rust adoption: 52% of Solana devs previously had zero Rust experience
4. Average time to first deployed program: 3.2 weeks on Solana vs 5.8 weeks on Ethereum
5. Top barriers: tooling documentation (41%), wallet UX (33%), gas cost unpredictability (28%)

FUNNEL — DEVELOPER JOURNEY:
- Heard about web3 development: 100%
- Attempted a tutorial: 74%
- Deployed a test contract/program: 51%
- Shipped to mainnet: 29%
- Still active 6 months later: 18%

TOP TOOLS BY SATISFACTION (1-5 scale):
- Anchor Framework: 4.3
- Hardhat: 3.9
- Foundry: 4.1
- Remix IDE: 3.2
- Seahorse (Python-to-Rust): 3.7

CONCLUSION: Solana's developer growth is driven by new entrants (not migration). Retention is the next challenge.
```

---

## 6. `market-map`

**What it is:** Industry landscape showing categories, players, and competitive positioning. Good for ecosystem overviews, competitive maps, and category definitions.

**Canvas:** `poster`
**Snippets:** `geographic`, `quadrant`, `grid-cards`
**Accent:** pair #2 (gold → orange) — market/business energy

**Mock data:**

```
MARKET: AI Infrastructure (2026)

CATEGORIES & PLAYERS:

Training Infrastructure
  - NVIDIA (H100/B200 GPUs) — market leader
  - AMD (MI300X) — challenger
  - Google (TPU v5) — captive
  - Cerebras, Groq — specialized ASICs

Model Providers
  - OpenAI (GPT-5) — consumer + API leader
  - Anthropic (Claude 4) — enterprise/safety focus
  - Google DeepMind (Gemini Ultra) — multimodal
  - Meta (Llama 4) — open source
  - Mistral — European, open weight

Inference & Serving
  - Together AI, Fireworks AI, Groq — fast inference
  - Replicate — developer-friendly
  - Modal — serverless GPU

Application Layer
  - Cursor, GitHub Copilot — coding
  - Perplexity, You.com — search
  - Harvey, Clio — legal
  - Nabla, Suki — medical

Orchestration & Agents
  - LangChain, LlamaIndex — frameworks
  - Crew AI, AutoGen — multi-agent
  - Zapier, Make — no-code automation

POSITIONING NOTE:
- X-axis: Open vs Closed (model access)
- Y-axis: Consumer vs Enterprise focus
```

---

## 7. `org-profile`

**What it is:** Company, team, or project profile card. Mission, key people, stats, and timeline of milestones. Good for investor decks, team introductions, and project overviews.

**Canvas:** `bento-box`
**Snippets:** `grid-cards`, `timeline`, `statistical`
**Accent:** match brand — default pair #1 (amber) for startups

**Mock data:**

```
ORG: Aizaku Labs
TAGLINE: Infrastructure for AI-native applications
FOUNDED: 2024
HEADQUARTERS: San Francisco, CA
STAGE: Seed ($3.2M raised)
WEBSITE: aizaku.xyz

MISSION: Make it trivially easy for AI agents to read, write, and reason over structured data at scale.

KEY STATS:
- $3.2M raised (seed round, Dec 2024)
- 8 full-time team members
- 1,200+ GitHub stars across open-source repos
- 14 enterprise pilots in Q1 2026
- 99.97% API uptime since launch

TEAM:
- Aiz (CEO/Founder) — prev. Senior Staff Eng @ Stripe
- Kris Chen (CTO) — prev. ML Infra @ Anthropic
- Lena Park (Head of Product) — prev. PM @ Linear
- 5 engineers (Rust, Python, TypeScript)

TIMELINE:
- Jan 2024: Company founded, stealth mode
- Jun 2024: First enterprise pilot (Fortune 500 logistics co.)
- Dec 2024: $3.2M seed led by Benchmark
- Feb 2025: Public launch, 400 signups in 48h
- Q1 2026: 14 enterprise clients, first revenue positive month

INVESTORS: Benchmark (lead), Y Combinator (W24), angels from Stripe, Figma, Anthropic
```

---

## 8. `persona`

**What it is:** User persona or audience segment profile. Demographics, goals, frustrations, behaviors, and a representative quote. Good for product design, marketing, and UX research.

**Canvas:** `bento-box`
**Snippets:** `grid-cards`, `list`, `comparison`
**Accent:** pair #5 (blue → purple) — human/empathy tone

**Mock data:**

```
PERSONA NAME: "The Builder Dev"
ARCHETYPE: Solo indie developer shipping AI-powered tools

DEMOGRAPHICS:
- Age: 27-35
- Location: Remote (USA/EU/SEA)
- Role: Full-stack developer / solo founder
- Experience: 5-8 years coding, 1-2 years AI tooling

GOALS:
1. Ship fast — MVP in days, not weeks
2. Keep infrastructure costs under $500/mo
3. Build something users actually pay for
4. Learn new tech (AI, agents) on the job

FRUSTRATIONS:
1. AI SDKs break every 3 weeks with new model versions
2. Documentation that assumes you already know everything
3. Vendor lock-in disguised as "convenience"
4. Rate limits that kill demos at the worst moment

TOOLS THEY USE:
- Cursor / Claude Code (daily)
- Vercel / Railway for hosting
- Supabase or PlanetScale for DB
- Stripe for payments
- Linear for solo issue tracking

BEHAVIORS:
- Ships 6 days/week
- Reads Hacker News at 7am
- Follows 200+ developers on X
- Shares progress updates publicly (build in public)
- Joins 2-3 Discord servers per project

QUOTE: "I don't need enterprise features. I need it to just work at 2am when I'm trying to ship."

REPRESENTED BY: 34% of our current active users
```

---

## 9. `tech-stack`

**What it is:** Technology architecture overview showing layers, categories, and how systems connect. Good for engineering blogs, onboarding docs, and architecture showcases.

**Canvas:** `poster`
**Snippets:** `hierarchical`, `network-graph`, `grid-cards`
**Accent:** pair #6 (green → cyan) — technical/infrastructure

**Mock data:**

```
PRODUCT: Aizaku Data Platform
DESCRIPTION: End-to-end data pipeline for AI agent memory and retrieval

STACK LAYERS (top to bottom):

Client Layer
  - Claude Code (primary AI interface)
  - REST API (external integrations)
  - Dashboard (React + Vite, Tailwind CSS)

API Gateway
  - Language: TypeScript (Bun runtime)
  - Framework: Hono
  - Auth: JWT + API keys (Clerk)
  - Rate limiting: Upstash Redis

Core Services
  - Ingestion Service (Python, FastAPI) — parses and chunks incoming data
  - Embedding Service (Python) — text-embedding-3-large via OpenAI
  - Query Service (TypeScript) — semantic search + BM25 hybrid
  - Agent Memory Service (TypeScript) — session state, episodic memory

Data Layer
  - Primary DB: PostgreSQL (Supabase) — metadata, user accounts
  - Vector DB: Qdrant — embeddings at scale
  - Cache: Redis (Upstash) — query cache, sessions
  - Object Storage: R2 (Cloudflare) — raw files, exports

Infrastructure
  - Hosting: Railway (API), Cloudflare Workers (edge)
  - CI/CD: GitHub Actions
  - Observability: Axiom (logs), Sentry (errors)
  - IaC: Pulumi (TypeScript)

KEY CONNECTIONS:
- Claude Code → REST API → Query Service → Qdrant (main read path)
- Ingestion → Embedding → Qdrant (main write path)
- All services → PostgreSQL for audit trail
```

---

## 10. `event-recap`

**What it is:** Post-event summary with highlights, stats, and notable moments. Good for conferences, hackathons, product launches, game seasons, and community milestones.

**Canvas:** `bento-box`
**Snippets:** `timeline`, `statistical`, `grid-cards`
**Accent:** pair #2 (gold → orange) — celebratory/announcement

**Mock data:**

```
EVENT: Breakpoint 2025 — Solana's Annual Developer Conference
DATE: October 14-16, 2025
LOCATION: Amsterdam, Netherlands

BY THE NUMBERS:
- 8,400 attendees (largest Breakpoint ever, up 2.3x from 2024)
- 124 speakers across 6 stages
- 47 countries represented
- 82 sponsor companies
- 600+ hackathon submissions ($2.1M in prizes)
- 140,000+ livestream viewers (peak)

HACKATHON WINNERS:
- Grand Prize ($500K): SolanaOS — AI agent OS built on-chain
- DeFi Track ($200K): FluxFi — intent-based cross-chain DEX
- Consumer Track ($200K): PocketPay — NFC Solana payments for merchants
- Gaming Track ($150K): RealmForge — fully on-chain game engine

KEY ANNOUNCEMENTS:
- Firedancer 1.0 mainnet launch date confirmed: Q1 2026
- Solana Mobile Chapter 2 (Seeker) ships globally
- Solana Foundation $100M ecosystem fund for AI agents
- Visa announces Solana USDC settlement expansion to 12 new markets

NOTABLE TALKS:
- Anatoly Yakovenko: "The path to 1M TPS" (keynote)
- Lily Liu: "Solana as the internet's payment rail"
- Armani Ferrante: "Anchor v2 and the next 10K Solana devs"

VIBE: Amsterdam turned orange. The energy was different this year — less speculation, more builders.
```

---

## 11. `roadmap-visual`

**What it is:** Product or project roadmap with phases, milestones, owners, and status. Visual alternative to text-heavy roadmap docs.

**Canvas:** `bento-box`
**Snippets:** `roadmap`, `timeline`, `swimlane`
**Accent:** pair #3 (lime → gold) — progress/forward motion

**Mock data:**

```
PRODUCT: Aizaku Data Platform
PERIOD: Q1 2026 — Q4 2026

PHASES:

Phase 1 — Foundation (Q1 2026) [COMPLETE]
  Owner: Core Infra team
  - [x] Qdrant vector DB integration (shipped Jan 15)
  - [x] Hybrid search (BM25 + semantic, shipped Feb 2)
  - [x] Multi-tenant architecture (shipped Feb 28)
  - [x] Claude Code MCP connector v1 (shipped Mar 10)

Phase 2 — Intelligence (Q2 2026) [IN PROGRESS]
  Owner: ML + Product teams
  - [x] Re-ranking pipeline (shipped Apr 3)
  - [ ] Episodic memory (agent session persistence) — ETA May 30
  - [ ] Multi-modal ingestion (images, PDFs) — ETA Jun 15
  - [ ] Streaming search responses — ETA Jun 30

Phase 3 — Scale (Q3 2026) [PLANNED]
  Owner: Infra + Growth teams
  - [ ] Enterprise SSO (SAML, OIDC)
  - [ ] Dedicated cluster option (10x throughput)
  - [ ] Usage-based billing (pay-per-query)
  - [ ] EU data residency (GDPR)

Phase 4 — Ecosystem (Q4 2026) [PLANNED]
  Owner: DevRel + Partnerships
  - [ ] Public connector marketplace
  - [ ] Partner SDK (Python, TypeScript, Rust)
  - [ ] Aizaku Agents — pre-built AI agents powered by the platform
  - [ ] GA launch + pricing announcement

KEY MILESTONES:
- Mar 10: MCP connector live → developer onboarding begins
- May 30: Episodic memory → enables long-running agent workflows
- Sep 1: Scale release → enterprise sales kickoff
- Dec 1: GA launch → public pricing, growth motion
```

---

## Design Notes (applies to all 11)

- All use existing snippets — no new infrastructure needed
- Default canvas per template listed above — override in request if needed
- All should work with `aizfographics-style` as default; `clean-minimal` or `corporate` for professional/B2B content
- Width: 1920 default; 1080 for social-first layouts (persona, event-recap)
- Test each design by pasting the mock data block into the generator with the template name

## File: references/_gallery.html

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Canvas Gallery — aiz-infographic</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;600;700&display=swap">
<style>
  :root {
    --canvas:        #0F1115;
    --panel:         #161A20;
    --elevated:      #1C2028;
    --text-primary:   #E6E6E6;
    --text-secondary: #A0A0A8;
    --text-muted:     #606068;
    --accent-1: #F3A950;
    --accent-2: #F38150;
    --radius-card: 10px;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    background: var(--canvas);
    color: var(--text-primary);
    font: 400 14px/1.5 'Montserrat', sans-serif;
    min-height: 100vh;
    padding: 48px 32px;
  }
  .gallery-header {
    max-width: 1200px;
    margin: 0 auto 40px;
    text-align: left;
    padding-bottom: 24px;
    border-bottom: 1px solid color-mix(in srgb, var(--text-muted) 25%, transparent);
  }
  .gallery-eyebrow {
    font: 700 11px/1 'Montserrat', sans-serif;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--accent-1);
  }
  .gallery-title {
    font: 400 56px/1 'Bebas Neue', sans-serif;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin: 8px 0 4px;
    background: linear-gradient(30deg, var(--accent-1), var(--accent-2));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
  }
  .gallery-sub {
    font: 400 16px/1.5 'Montserrat', sans-serif;
    color: var(--text-secondary);
    margin: 0;
    max-width: 64ch;
  }

  .gallery-grid {
    max-width: 1200px;
    margin: 0 auto;
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 24px;
  }
  .canvas-card {
    padding: 28px;
    background:
      linear-gradient(var(--panel), var(--panel)) padding-box,
      linear-gradient(135deg,
        color-mix(in srgb, var(--accent-1) 22%, transparent),
        color-mix(in srgb, var(--accent-1) 44%, transparent)) border-box;
    border: 1px solid transparent;
    border-radius: var(--radius-card);
    box-shadow: 0 0 32px color-mix(in srgb, var(--accent-1) 6%, transparent);
    display: flex; flex-direction: column;
    gap: 16px;
  }
  .canvas-name {
    font: 400 32px/1 'Bebas Neue', sans-serif;
    text-transform: uppercase;
    letter-spacing: 0.04em;
    margin: 0;
    background: linear-gradient(30deg, var(--accent-1), var(--accent-2));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
  }
  .canvas-pitch {
    font: 400 13px/1.5 'Montserrat', sans-serif;
    color: var(--text-secondary);
    margin: 0;
    min-height: 40px;
  }
  .canvas-mock {
    background: var(--canvas);
    border: 1px solid color-mix(in srgb, var(--text-muted) 25%, transparent);
    border-radius: 6px;
    padding: 14px;
    height: 220px;
    display: grid;
    gap: 8px;
  }
  .canvas-meta {
    display: flex; justify-content: space-between; align-items: baseline;
    font: 600 10px/1 'Montserrat', sans-serif;
    text-transform: uppercase;
    letter-spacing: 0.08em;
    color: var(--text-muted);
  }
  .canvas-meta strong {
    color: var(--accent-1);
    font-weight: 700;
  }

  /* mock cell base */
  .m {
    background: color-mix(in srgb, var(--accent-1) 10%, transparent);
    border: 1px solid color-mix(in srgb, var(--accent-1) 30%, transparent);
    border-radius: 3px;
  }
  .m-hero {
    background: linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 24%, transparent),
      color-mix(in srgb, var(--accent-2) 24%, transparent));
    border-color: color-mix(in srgb, var(--accent-1) 50%, transparent);
  }
  .m-text {
    background: color-mix(in srgb, var(--text-muted) 22%, transparent);
    border-color: color-mix(in srgb, var(--text-muted) 35%, transparent);
  }

  /* === BENTO mock === */
  .mock-bento {
    grid-template-columns: repeat(4, 1fr);
    grid-template-rows: 32px 1fr 1fr 1fr;
  }
  .mock-bento .b1 { grid-column: 1 / -1; grid-row: 1; }
  .mock-bento .b2 { grid-column: 1 / 3;  grid-row: 2; }
  .mock-bento .b3 { grid-column: 3;       grid-row: 2; }
  .mock-bento .b4 { grid-column: 4;       grid-row: 2; }
  .mock-bento .b5 { grid-column: 1;       grid-row: 3; }
  .mock-bento .b6 { grid-column: 2 / 4;   grid-row: 3; }
  .mock-bento .b7 { grid-column: 4;       grid-row: 3 / 5; }
  .mock-bento .b8 { grid-column: 1;       grid-row: 4; }
  .mock-bento .b9 { grid-column: 2;       grid-row: 4; }
  .mock-bento .b10 { grid-column: 3;      grid-row: 4; }

  /* === EDITORIAL mock === */
  .mock-editorial {
    grid-template-columns: 1fr 60px;
    grid-template-rows: 14px 28px 18px 1fr 1fr 14px;
    gap: 6px;
    padding: 14px 16px;
  }
  .mock-editorial .e-eyebrow { grid-column: 1 / -1; grid-row: 1; height: 8px; width: 60%; }
  .mock-editorial .e-headline { grid-column: 1 / -1; grid-row: 2; }
  .mock-editorial .e-lede     { grid-column: 1 / 2; grid-row: 3; }
  .mock-editorial .e-body1    { grid-column: 1 / 2; grid-row: 4; }
  .mock-editorial .e-body2    { grid-column: 1 / 2; grid-row: 5; }
  .mock-editorial .e-side     { grid-column: 2 / 3; grid-row: 4 / 6; }
  .mock-editorial .e-footer   { grid-column: 1 / -1; grid-row: 6; height: 6px; width: 40%; }

  /* === DASHBOARD mock === */
  .mock-dashboard {
    grid-template-columns: repeat(12, 1fr);
    grid-template-rows: 28px repeat(2, 1fr);
  }
  .mock-dashboard .d-header { grid-column: 1 / -1; grid-row: 1; }
  .mock-dashboard .d-k1 { grid-column: 1 / 4;  grid-row: 2; }
  .mock-dashboard .d-k2 { grid-column: 4 / 7;  grid-row: 2; }
  .mock-dashboard .d-k3 { grid-column: 7 / 10; grid-row: 2; }
  .mock-dashboard .d-k4 { grid-column: 10 / 13; grid-row: 2; }
  .mock-dashboard .d-p1 { grid-column: 1 / 9;  grid-row: 3; }
  .mock-dashboard .d-p2 { grid-column: 9 / 13; grid-row: 3; }

  /* === POSTER mock === */
  .mock-poster {
    grid-template-columns: 1fr 70px;
    grid-template-rows: 28px 1fr 14px;
  }
  .mock-poster .p-header { grid-column: 1 / -1; grid-row: 1; }
  .mock-poster .p-center {
    grid-column: 1 / 2; grid-row: 2;
    display: flex; align-items: center; justify-content: center;
    background: linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 16%, transparent),
      color-mix(in srgb, var(--accent-2) 16%, transparent));
    border: 1px solid color-mix(in srgb, var(--accent-1) 40%, transparent);
    border-radius: 4px;
    position: relative;
  }
  .mock-poster .p-center::before {
    content: '';
    width: 60%; height: 60%;
    border: 2px dashed color-mix(in srgb, var(--accent-1) 60%, transparent);
    border-radius: 50%;
  }
  .mock-poster .p-center::after {
    content: '';
    position: absolute;
    width: 28%; height: 28%;
    background: color-mix(in srgb, var(--accent-1) 40%, transparent);
    border: 1px solid color-mix(in srgb, var(--accent-1) 70%, transparent);
    border-radius: 4px;
  }
  .mock-poster .p-supports {
    grid-column: 2 / -1; grid-row: 2;
    display: flex; flex-direction: column;
    gap: 6px;
  }
  .mock-poster .p-supports .m { flex: 1; }
  .mock-poster .p-legend { grid-column: 1 / -1; grid-row: 3; height: 8px; }

  .gallery-footer {
    max-width: 1200px;
    margin: 32px auto 0;
    text-align: center;
    padding: 20px;
    background: var(--elevated);
    border: 1px dashed color-mix(in srgb, var(--accent-1) 35%, transparent);
    border-radius: 6px;
    color: var(--text-secondary);
    font: 400 13px/1.4 'Montserrat', sans-serif;
  }
  .gallery-footer strong {
    color: var(--accent-1);
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.06em;
    font-size: 11px;
  }
</style>
</head>
<body>

  <header class="gallery-header">
    <span class="gallery-eyebrow">aiz-infographic · canvas gallery</span>
    <h1 class="gallery-title">Pick a canvas</h1>
    <p class="gallery-sub">The canvas is the page architecture. Snippets (timeline, fishbone, statistical, etc.) plug into the canvas's slots. Pick the canvas in the chat prompt below.</p>
  </header>

  <div class="gallery-grid">

    <article class="canvas-card">
      <div class="canvas-meta"><span>Canvas</span><strong>Default</strong></div>
      <h2 class="canvas-name">Bento-Box</h2>
      <p class="canvas-pitch">Mixed-span grid. Hero strip + cards of varying sizes weighted to content density. Best for posters, release recaps, product overviews.</p>
      <div class="canvas-mock mock-bento">
        <div class="m m-hero b1"></div>
        <div class="m b2"></div><div class="m b3"></div><div class="m b4"></div>
        <div class="m b5"></div><div class="m b6"></div><div class="m b7"></div>
        <div class="m b8"></div><div class="m b9"></div><div class="m b10"></div>
      </div>
    </article>

    <article class="canvas-card">
      <div class="canvas-meta"><span>Canvas</span><strong>Long-form</strong></div>
      <h2 class="canvas-name">Editorial / Magazine</h2>
      <p class="canvas-pitch">Headline + body + sidebar. Storytelling format. Snippets break up prose every few paragraphs. Best for deep-dives, "how it really works".</p>
      <div class="canvas-mock mock-editorial">
        <div class="m m-text e-eyebrow"></div>
        <div class="m m-hero e-headline"></div>
        <div class="m m-text e-lede"></div>
        <div class="m e-body1"></div>
        <div class="m e-body2"></div>
        <div class="m e-side"></div>
        <div class="m m-text e-footer"></div>
      </div>
    </article>

    <article class="canvas-card">
      <div class="canvas-meta"><span>Canvas</span><strong>Metrics</strong></div>
      <h2 class="canvas-name">Dashboard</h2>
      <p class="canvas-pitch">KPI strip on top, chart panels below. 12-col grid with mixed widget widths. Best for weekly stats, protocol health, season recaps.</p>
      <div class="canvas-mock mock-dashboard">
        <div class="m m-text d-header"></div>
        <div class="m m-hero d-k1"></div>
        <div class="m m-hero d-k2"></div>
        <div class="m m-hero d-k3"></div>
        <div class="m m-hero d-k4"></div>
        <div class="m d-p1"></div>
        <div class="m d-p2"></div>
      </div>
    </article>

    <article class="canvas-card">
      <div class="canvas-meta"><span>Canvas</span><strong>Single subject</strong></div>
      <h2 class="canvas-name">Poster / Hero-led</h2>
      <p class="canvas-pitch">One big diagram in the center, support panels around it. Best for "anatomy of X", framework explainers, mechanism breakdowns.</p>
      <div class="canvas-mock mock-poster">
        <div class="m m-text p-header"></div>
        <div class="p-center"></div>
        <div class="p-supports">
          <div class="m"></div>
          <div class="m"></div>
          <div class="m"></div>
          <div class="m"></div>
        </div>
        <div class="m m-text p-legend"></div>
      </div>
    </article>

  </div>

  <div class="gallery-footer">
    <strong>Next step</strong><br>
    Tap the canvas name in the chat prompt to apply it. The skill will continue with snippet selection in your chosen canvas.
  </div>

</body>
</html>

## File: references/_standalone-extraction.md

# Standalone Section Extraction

Loaded only when §8.5 fires. Walks the user through extracting each section of a finished infographic into its own self-contained HTML + PNG.

## Trigger and prompt

Fire `AskUserQuestion`:

- Question: *"Extract each section as its own standalone infographic?"*
- Header: `Extract sections`
- Options:
  1. `Yes — extract all sections`
  2. `Pick specific sections`
  3. `No, I'm done`

On **Pick specific**, follow up with a `multiSelect: true` `AskUserQuestion` listing every section in the final infographic (using the existing `data-section-id` attributes from `references/creator-tools.md`). The user picks which to extract.

## What each standalone file contains

For every selected section, write a new self-contained HTML to:

```
./output/<kebab-name>-<section-id>.html
```

Each standalone is a full, independent infographic. Required properties:

- **Same style + accent pair + width + fonts + viewer features as the parent.** Reuse the exact design tokens from §6 — do not re-ask any §5 questions.
- **All of that section's content, full-detail.** No truncation, no summarization — every data point, sub-element, caption, annotation, and chart label that was in the parent section is preserved. Supporting details that lived alongside the section in the parent (legends, footnotes, axis labels) travel with it.
- **Header → hero.** The section's own header becomes the hero title of the standalone. The parent infographic's title becomes a small uppercase eyebrow label above the hero.
- **Creator-tools per §9 inclusion policy** (Claude Code = yes, agent / clean export = no).
- **Canvas sizing per §6.** Width fixed to the parent's width, height content-driven.

## Export each standalone

For every file written, run:

```bash
python scripts/export.py --png output/<kebab-name>-<section-id>.html
```

Same export chain as §8 — HTML always, PNG via Playwright.

## Consolidated recap

After every selected section has been written and exported, print one single recap listing all the produced paths:

```
Standalone sections:
  output/aiz-tokenomics-allocation.html       +  .png
  output/aiz-tokenomics-vesting.html          +  .png
  output/aiz-tokenomics-utility.html          +  .png
```

## Section IDs

Section IDs are taken from the `data-section-id` attributes already stamped onto section elements by the creator-tools block (see `references/creator-tools.md`). **Do not invent a new tagging scheme.**

## When to skip

- Agent contexts where no follow-up turn is possible (per §11).
- The user's completion signal already included `no extras`, `just the main one`, `skip extraction`, or similar.

## File: references/actionable-frameworks.md

# Actionable Framework Examples

Use these as templates for the "Application" card or `list` snippet (numbered variant) in `case-study` infographics. Each framework distills a case study into a reproducible 4–5 step procedure.

---

## 1. Presale Validation Framework

**Tactic:** Sell before you build. Validate with buyer commitment, not survey interest.

**Steps:**
1. Identify a specific audience with a recurring pain (niche = less competition)
2. Build a waitlist landing page with clear LTD offer (price = 2–3× annual subscription)
3. Drive 200–500 targeted visitors via community posts (Reddit/Indie Hackers/X, no ads)
4. Close first 20–50 buyers manually via DM/Calendly — collect payment
5. Use collected revenue to fund MVP build; partner to accelerate (50% revenue bump)

**Search keywords:** "presell lifetime deals before building", "Indie Hackers presale validation", "LTD validation playbook"

---

## 2. Event-Based Pricing Pivot

**Tactic:** Align price to customer behavior, not traditional subscription tiers.

**Steps:**
1. Audit current usage patterns — are customers charging per event, not per seat?
2. If >60% of usage is event-driven, calculate event-to-subscription ratio (typical: subscription = 4–6× event price)
3. Design event-based pricing tier (volume discounts for 10+ events)
4. Keep subscription as secondary option to avoid alienating existing base
5. A/B test with 20 existing customers before full migration; monitor churn

**Search keywords:** "event-based pricing SaaS case study", "usage-based vs subscription pricing", "Stagetimer pricing experiment"

---

## 3. LLM Integration Quick-Sprint

**Tactic:** Use LLMs to automate high-friction workflows, measure impact with 30-day sprint.

**Steps:**
1. List all repetitive text/code/user communication tasks in your product
2. Pick one highest-friction workflow (onboarding emails, support replies, code suggestions)
3. Integrate GPT-4/Claude via API; maintain human review loop (no full autonomy)
4. Track time saved, satisfaction scores, churn impact pre- and post-integration
5. Budget $500–$1000 in API credits for 30-day sprint; if ROI positive, expand to next workflow

**Search keywords:** "Indie Hackers LLM integration case study", "B2B SaaS AI automation", "reducing churn with LLMs"

---

## 4. Growth Experiment Engine

**Tactic:** Treat growth as an engineering discipline with owned outcomes and automated data science.

**Steps:**
1. Hire 1 growth engineer per 3–4 product engineers; give outcome-based OKRs (signups, activation, revenue)
2. Equip team with Python + Claude Code + analytics DB read access
3. Generate 2–3 experiment ideas per week per engineer; run rigorous A/B tests
4. Automate experiment analysis with LLM data-science scripts (data cleaning, statistical significance)
5. Package successful patterns as reusable MCP/skills; accumulate to playbook (benchmark: 90 experiments/engineer/year)

**Search keywords:** "AI-native growth team framework", "growth engineer vs product engineer", "running 100 experiments per year"

---

## 5. AI Search (AEO) Template Optimization

**Tactic:** Optimize landing/template pages to appear in AI-generated answers, not just Google SERPs.

**Steps:**
1. Audit high-traffic landing/template pages — pick top 5 by impression volume
2. For each page, rewrite above-the-fold copy with 4-element AEO formula:
   a. Head question matching exact user query
   b. Branded money term (your product name)
   c. Specific target user segment
   d. Pain-point solution (your differentiator)
3. Create dedicated pages for long-tail "best [category] for [use case]" queries
4. Engage Reddit non-promotionally on relevant threads with value-first comments
5. Measure LLM signup traffic share and CVR (target: >20% CVR from AI vs <5% from Google)

**Search keywords:** "AEO copy formula head question brand user pain", "Webflow AI search optimization", "template page SEO 2026"

---

## 6. Speed-Based Validation Sprint

**Tactic:** Validate demand before coding with a mocked demo that books real calls.

**Steps:**
1. Pick one problem space per sprint (weekly/bi-weekly cadence)
2. Build a no-code mock demo (Figma, Notion, Carrd) showing core workflow
3. Share in relevant communities (Indie Hackers, niche Discord, Twitter/X)
4. Measure interest via Calendly bookings or waitlist signups — threshold: 20+ qualified calls in 2 weeks
5. If threshold hit, proceed to code; if not, pivot next sprint. Speed beats perfection.

**Search keywords:** "12 startups in 12 months framework", "validation with mock demo", "speed over perfection startup"

---

## 7. Bootstrapped Quality-First Growth

**Tactic:** Optimize for product quality and retention, not vanity metrics. Revenue compounds at 2–3 year lag.

**Steps:**
1. Niche down to a specific user segment; ignore broad market opportunity
2. Ship updates monthly, not weekly — deep work over reactive velocity
3. Source every support request into a public roadmap; let users vote
4. Prioritize bug fixes and polish features over new features
5. Track NPS and retention religiously; let metrics drive roadmap, not competitor moves

**Search keywords:** "bootstrapped SaaS quality over growth", "slow sustainable SaaS growth", "product quality compounding revenue"

---

## 8. Low-Budget Ad Validation

**Tactic:** Validate paid ads cheaply before scaling: outcome headlines > feature copy.

**Steps:**
1. Create 3 ad creatives with benefit-driven headlines (one-line outcome promise, not feature list)
2. Run $20/day on Twitter/LinkedIn for 5 days per creative (total budget $300)
3. Pause any creative with <5 signups in that window
4. Once total conversions hit 15+ (95% statistical confidence threshold), scale to $100–$200/day
5. Ensure landing page headline exactly matches ad promise; test new headline every 50 conversions

**Search keywords:** "Evil Martians validation playbook", "$2000 product validation framework", "A/B testing ad creatives before scaling"

---

## 9. Founder Brand → Launch Sequence

**Tactic:** Leverage open-source credibility and founder brand for exponential launch amplification.

**Steps:**
1. Build in public on GitHub for 6–12 months pre-monetization — aim for 10K+ stars solving real pain
2. Document journey weekly on Twitter/X; build audience of 5K+ engaged followers
3. Secure podcast/guest slots 30 days pre-launch; tease problems your product solves
4. Execute triple-channel launch day: Product Hunt + Hacker News + Twitter/X thread (coordinated)
5. Offer lifetime deals or heavy discounts in first week; convert early adopters to monthly after 30 days

**Search keywords:** "open source to Product Hunt launch strategy", "GitHub stars to revenue playbook", "founder brand building pre-launch"

---

## Usage Notes

- Each framework runs 4–5 steps; use `list` snippet (numbered variant) or `process-flow` depending on card orientation preference
- Fit mechanism tactics in 2–3 `grid-cards` before the Application section
- Search keywords table goes last as narrow 2-column `comparison` snippet
- Derive from source material conservatively; don't invent metrics, but extrapolate steps from documented mechanisms

## File: references/brand-extraction.md

# Brand Color Extraction

Loaded only when §5 Step 4 brand-color option 2 (`Pick brand color (auto-search)`) or option 3 (`Match a brand URL (extract)`) is chosen.

## Option 2 — auto-search

1. Run a web search for `"<brand name from content> brand guidelines"` and `"<brand name> primary color hex"`.
2. Extract the primary pair from results (brand-guidelines page, design-system docs, official press kit).
3. Apply as `--accent-1` / `--accent-2`.
4. Cite the source domain in the §5 Step 6 generation recap under an "Accent source" line.
5. If search yields nothing usable, fall back to option 1 (style default) and note the fallback.

## Option 3 — extract from a URL

The user gives a site URL. Run this 5-step flow:

### 1. Fetch

Use `WebFetch` on the URL. Keep only the `<head>` + first `<body>` screen worth of content (enough to catch brand CSS vars, logo, hero).

### 2. Extract colors

Scan in priority order:

1. CSS custom properties on `:root` / `html` / `body` starting with `--color-`, `--brand-`, `--primary`, `--accent`.
2. Inline `style="background/color: #…"` on hero-level elements.
3. Computed swatches from `<meta name="theme-color">` and SVG logo `fill=` attrs.
4. As a last resort, run a coarse frequency count of hex colors in the returned CSS and take the two most common non-neutral, non-`#000/#fff`, non-grayscale ones.

### 3. Map to accent pair

Pick the two strongest saturated colors as `--accent-1` (primary/brand) and `--accent-2` (complement/secondary). If only one strong color is found, auto-generate the second by rotating hue +20–40° toward warm or cool based on the first's temperature — stay within the 60-30-10 aesthetic, don't introduce a third color just because the site has one.

### 4. Diff-propose

Before committing, show the user a one-line proposal: *"Extracted `#F3A950` / `#F38150` from acme.xyz — apply as accent pair?"* via `AskUserQuestion` with options:

- `Apply`
- `Swap primary/secondary`
- `Try different colors`
- `Cancel — use style default`

### 5. Cite

Cite the source URL in the §5 Step 6 generation recap under an "Accent source" line.

## Fallback behavior

If any step fails (fetch blocked, no colors found, extracted colors fail basic contrast against `--canvas`), fall back to option 1 (style default) and note which step failed in the recap. **Never silently ship a broken extraction** — either the user sees the proposed pair, or they see the fallback.

## File: references/canvases/bento-box.md

# Bento-Box Canvas

Mixed-span grid. One full-width hero strip, then 2-4 rows of cards with varying widths. Cards differ in size, weighted to content density. The default canvas — best for posters, release recaps, product overviews, ecosystem snapshots, anything with 6-12 heterogeneous sections.

## Slots

| Slot | Purpose | Snippets that fit | Density cap |
|---|---|---|---|
| `hero` | Title + meta + 3-4 inline KPIs (full bleed) | hero-strip (built into canvas) | 1 |
| `card-wide` | A column-spanning section, usually `1/3` or `2/4` | Any snippet: `statistical`, `comparison`, `list`, `grid-cards`, `kpi-panel-grid`, `process-flow`, `timeline`, etc. Plus chart variants from `charts.md` and KPI / progress widgets from `data-widgets.md`. | up to 5 wide cards |
| `card-medium` | Single-column card (~25% width on 4-col base) | Compact snippets: `stat-spotlight`, `list`. Plus single chart from `charts.md`. | up to 6 medium cards |
| `card-tall` | Vertical sidebar spanning two rows on the right edge | Lookup tables, top-N lists, ranked items, vertical timeline, mini-roadmap | up to 2 tall cards |
| `footer` | Optional full-bleed close | Source / version / CTA strip | 1 |

Total cells cap: **12** (1 hero + 11 secondary). Past 12, split into a second bento infographic — never shrink cards below readable.

## Page skeleton

```html
<div class="infographic-canvas">
  <div class="bento-grid">

    <section class="section bento-card s1" data-section-id="hero">
      <!-- snippet: hero-strip with eyebrow + title + tagline + kpi-strip -->
    </section>

    <!-- 2-4 rows of mixed-span cards. Each .s<N> class declares its grid placement. -->
    <section class="section bento-card s2" data-section-id="<id>"><!-- snippet --></section>
    <section class="section bento-card s3" data-section-id="<id>"><!-- snippet --></section>
    <section class="section bento-card s4" data-section-id="<id>"><!-- snippet --></section>

    <section class="section bento-card s5" data-section-id="<id>"><!-- snippet --></section>
    <section class="section bento-card s6" data-section-id="<id>"><!-- snippet --></section>
    <section class="section bento-card s7" data-section-id="<id>"><!-- snippet --></section>

    <footer class="section bento-card s8" data-section-id="footer"><!-- snippet --></footer>
  </div>
</div>
```

## Grid recipe

```css
.bento-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: auto;
  gap: 16px;
  padding: 32px;
}
.bento-card {
  padding: 28px;
  border-radius: var(--radius-card);
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 22%, transparent),
      color-mix(in srgb, var(--accent-1) 44%, transparent)) border-box;
  border: 1px solid transparent;
  box-shadow: 0 0 32px color-mix(in srgb, var(--accent-1) 6%, transparent);
  display: flex; flex-direction: column;
  gap: var(--gap-element);
}
```

For very dense layouts, switch base to `repeat(6, 1fr)` and let cards span 2/3/4/6.

### Span recipes

| Pattern | Placement |
|---|---|
| Hero / footer (full bleed) | `grid-column: 1 / -1` |
| Two-up row (50/50) | `1 / 3` + `3 / 5` |
| Wide + two small (50/25/25) | `1 / 3` + `3` + `4` |
| Small + wide + small (25/50/25) | `1` + `2 / 4` + `4` |
| Four KPIs | `span 1` × 4 |
| Tall sidebar (spans two rows) | `grid-column: 4; grid-row: N / N+2` |
| Wide + tall sidebar | `1 / 4` (wide) + `4 / -1, row N / N+2` (tall) |

Place each card with explicit `grid-column` / `grid-row` declarations on per-section classes (`.s1`, `.s2`, ...). Never rely on auto-flow — content order rarely matches visual order.

## Sizing

Width-only. **1920w default** — bento collapses below that. Custom widths must stay ≥ 1440. Height grows with content; no fixed aspect ratio.

| Use case | Width |
|---|---|
| Wide / presentation / poster | 1920 |
| Custom wide | 1440-2400 |
| **Never** | < 1440 |

If the user asks for a 1080w bento, reroute to a different canvas (poster or dashboard).

## Composition rules

- **One hero, always.** Full-bleed first row carries title, eyebrow, 2-4 inline KPIs.
- **Vary card sizes by content weight.** A card with 8 features deserves more columns than a card with 1 stat. If every card is the same size, the user wants a different canvas (poster or a snippet-only grid).
- **No cross-card connectors.** Bento is fluid grid — arrows/leaders between cells will desync. If the content needs connectors, switch canvas.
- **Group adjacent rows by theme.** KPI row → feature row → ecosystem row. The grid is heterogeneous; the reading flow shouldn't be.
- **Accent emphasis cap: 3.** No more than 3 cards (hero counts) get gradient-text titles or accent-fill. Past that, hierarchy collapses.
- **Pixel-locked sections live elsewhere.** If a single card needs internal pixel-locked geometry (e.g., a flowchart snippet inside one card), that snippet handles its own pixel lock — the card is just its container.

## Style inheritance

Inherits `aizfographics-style` by default. Other styles work but bento was designed for the gradient-border + dark-canvas aesthetic — clean-minimal looks under-decorated, blueprint over-decorated.

## When NOT to use bento

- Long-form storytelling → Editorial canvas
- Single subject deep-dive → Poster canvas
- Metrics-only snapshot → Dashboard canvas
- Sequential read-through (timeline, process) → use a single timeline/process snippet inside a poster canvas, or pick a different canvas entirely
- Side-by-side comparison of two options → Poster canvas with a comparison snippet, or a custom split

## Anti-patterns

- 12 identical cells with no hero → that's a grid, not bento. Pick poster + grid-cards snippet.
- Cards spanning random rows without column-edge alignment → reads as broken.
- Mixed card padding (some 16px, some 32px) → keep `--pad-card` consistent.
- Hero card without inline KPIs → wastes the hero slot. Either add the KPIs or shrink the hero to a regular wide card.

## File: references/canvases/dashboard.md

# Dashboard Canvas

KPI strip on top, panel grid below. Static snapshot shaped like an interactive dashboard. Best for weekly/monthly stats summaries, protocol health reports, season recaps, executive analytics summaries — anything where multiple simultaneous metrics each tell a small slice of the story.

## Slots

| Slot | Purpose | Snippets that fit | Density cap |
|---|---|---|---|
| `header-strip` | Period + title + last-updated meta | (built into canvas) | 1 |
| `kpi-row` | Top headline KPIs (3-6 big numbers across) | `stat-spotlight` snippets or `statistical` KPI strip | 3-6 |
| `panel-large` | A wide chart panel (8/12 width) | `kpi-panel-grid`, `comparison`, `list` (top-N variant). Plus chart variants from `charts.md`. | up to 4 across the body |
| `panel-medium` | Half-width panel (6/12) | `kpi-panel-grid`, `comparison`, `list`. Plus chart variants (donut + legend, ranked list) from `charts.md`. | up to 6 |
| `panel-small` | Quarter-width panel (3/12) | `stat-spotlight` (with sparkline). Plus single chart or mini-bar from `charts.md`. | up to 8 |
| `footer` | Source / period note / data freshness | (built into canvas) | 1 |

Total widget cap by canvas size:

| Canvas width | Ideal widget count |
|---|---|
| 1080 (square / portrait) | 4-6 widgets |
| 1440 (landscape medium) | 8-10 widgets |
| 1920 (landscape wide) | 10-14 widgets |

Past the cap → split by category into multiple dashboards (e.g., "Protocol Health" + "User Growth").

## Page skeleton

```html
<div class="infographic-canvas dashboard-canvas">

  <header class="dash-header" data-section-id="header">
    <div>
      <span class="dash-period">{Q1 2026 · Week 14}</span>
      <h1 class="dash-title">{Project} Health Snapshot</h1>
    </div>
    <span class="dash-updated">Last updated {date}</span>
  </header>

  <div class="dashboard-grid">

    <!-- KPI row: 3-6 cells, each w-3 or w-4 -->
    <div class="widget kpi-widget w-3" data-section-id="kpi-tvl">
      <span class="widget-title">TVL</span>
      <div class="big-number-value">$42M</div>
      <div class="trend trend-up"><i class="ph-bold ph-trend-up"></i>+12%</div>
    </div>
    <!-- ...repeat for other KPIs... -->

    <!-- Body panels: mix of large/medium/small -->
    <div class="widget w-8" data-section-id="volume">
      <div class="widget-header"><span class="widget-title">Volume · 30d</span></div>
      <!-- snippet: line/area chart -->
    </div>
    <div class="widget w-4" data-section-id="top-chains">
      <div class="widget-header"><span class="widget-title">Top chains</span></div>
      <!-- snippet: horizontal bar chart -->
    </div>

    <div class="widget w-6" data-section-id="users"><!-- snippet --></div>
    <div class="widget w-6" data-section-id="assets"><!-- snippet --></div>

  </div>

  <footer class="dash-footer" data-section-id="footer">
    <span class="caption">Source: {data origin} · Refreshed {cadence}</span>
  </footer>
</div>
```

## Grid recipe

12-column base. Widget widths use `w-3 / w-4 / w-6 / w-8 / w-12` span classes.

```css
.dashboard-canvas {
  display: flex; flex-direction: column;
  gap: var(--gap-section);
  padding: 32px;
}
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: var(--gap-card);
}
.w-3  { grid-column: span 3; }
.w-4  { grid-column: span 4; }
.w-6  { grid-column: span 6; }
.w-8  { grid-column: span 8; }
.w-12 { grid-column: span 12; }

.widget {
  padding: 16px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 18%, transparent),
      color-mix(in srgb, var(--accent-1) 36%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  min-height: 120px;
}
.widget-header {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 10px;
}
.widget-title {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-muted);
}
.kpi-widget .big-number-value {
  font: 400 48px/1 var(--font-display);
  color: var(--text-primary);
  margin: 4px 0 6px;
}
.trend {
  font: 700 11px/1 var(--font-body);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  display: inline-flex; align-items: center; gap: 4px;
}
.trend-up   { color: var(--positive); }
.trend-down { color: var(--negative); }

.dash-header {
  display: flex; justify-content: space-between; align-items: flex-end;
  padding-bottom: 16px;
  border-bottom: 1px solid color-mix(in srgb, var(--text-muted) 25%, transparent);
}
.dash-period {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--accent-1);
}
.dash-title {
  font: 400 36px/1 var(--font-display);
  text-transform: uppercase; letter-spacing: 0.04em;
  color: var(--text-primary);
  margin: 4px 0 0;
}
.dash-updated {
  font: 400 11px/1 var(--font-body);
  color: var(--text-muted);
}
```

## Sizing

Dashboards shine in landscape — 12-col grid has breathing room.

| Use case | Width |
|---|---|
| Wide / TV display | 1920 |
| Standard | 1440 |
| Compact | 1080 (drop to 4-6 widgets) |
| **Never** | < 900 (12-col grid collapses to unreadable) |

## Composition rules

- **Visual rhythm: alternate sizes.** All-equal widgets feel flat. Mix `w-3 / w-6 / w-8`.
- **Top row = headline KPIs.** The 3-6 most important numbers. Always the first row, always span 3 (or 4 if 3 metrics).
- **Charts in the middle band.** Reading flow: headline → detail → breakdown.
- **Every widget has a tiny title** in `--text-muted` uppercase. The number does the talking.
- **Trend indicators on KPIs** (up/down with %) when a time dimension matters.
- **12-col grid only, never 3-col.** 12 divides cleanly into 2, 3, 4, 6 — gives layout flexibility.
- **One legend at the bottom, not per-widget.** If chart colors are consistent across widgets, render one legend strip in a `w-12` row near the footer.
- **Empty widgets are forbidden.** If a metric isn't available, drop the widget. Don't ship "TVL: --".

## Style inheritance

Default: `aizfographics-style`. Works well with `corporate` style (more restrained, less gradient) when the audience is exec/finance. Avoid `cyberpunk` / `chalkboard` / `hand-drawn` here — dashboards demand precision aesthetic.

## Anti-patterns

- Dashboard layout for 3 widgets → that's just a KPI strip. Use poster canvas.
- Mixing widget border treatments (some outlined, some filled) → consistency matters.
- Adding decorative dividers between widgets → the gap and gradient borders are the divider.
- Widget titles in primary text color (not muted) → competes with the number.
- Charts with no axis labels or units → numbers without context aren't snapshots.

## File: references/canvases/editorial.md

# Editorial / Magazine Canvas

Long-form columnar reading. Big headline, optional drop cap, body text in 1-2 columns, pull quotes, sidebar callouts, inline visuals. Best for storytelling — research deep-dives, opinion pieces, narrative product reveals, "how it really works" explainers, post-mortems.

## Slots

| Slot | Purpose | Snippets that fit | Density cap |
|---|---|---|---|
| `masthead` | Eyebrow / category / date strip above the headline | (built into canvas) | 1 |
| `headline` | Massive display-font title + subdeck | (built into canvas) | 1 |
| `lede` | Opening paragraph with optional drop cap | (built into canvas) | 1 |
| `body-column` | Main reading column. Sequential prose paragraphs interleaved with snippets. | Narrative-fitting snippets: `statistical`, `stat-spotlight`, `comparison`, `list`, `timeline`. Plus element patterns from `charts.md` (mini chart), `callout-card.md`, `decorative.md` (image figure). | unlimited (governed by reading time) |
| `sidebar` | Optional right-rail for asides, definitions, related-links, mini-stats | Compact snippets: `stat-spotlight`, `list` (definition variant). Plus element patterns: `callout-card.md`, KPI card and big-number from `data-widgets.md`. | up to 4 sidebar items |
| `pull-quote` | Inset large-text quote pulled from the body | (built into canvas) | up to 3 across the piece |
| `byline-footer` | Author / date / source attribution at the close | (built into canvas) | 1 |

No total cell cap — editorial is governed by **reading time** (target 3-7 minutes / ~600-1500 words). Past that, split into a multi-part series.

## Page skeleton

```html
<div class="infographic-canvas editorial-canvas">

  <header class="editorial-masthead" data-section-id="masthead">
    <span class="ed-eyebrow">{CATEGORY}</span>
    <span class="ed-meta">{DATE} · {AUTHOR}</span>
  </header>

  <h1 class="editorial-headline" data-section-id="headline">
    {Headline} <span class="ed-subdeck">{One-line subdeck}</span>
  </h1>

  <p class="editorial-lede" data-section-id="lede">
    <span class="dropcap">{F}</span>{irst paragraph that hooks the reader and frames the piece.}
  </p>

  <div class="editorial-body" data-section-id="body">
    <p>...prose paragraph...</p>
    <p>...prose paragraph...</p>
    <!-- inline snippet -->
    <figure class="ed-figure" data-section-id="<id>"><!-- snippet --></figure>
    <p>...prose continues...</p>
    <blockquote class="ed-pull-quote">{Pull quote text}</blockquote>
    <p>...more prose...</p>
  </div>

  <aside class="editorial-sidebar" data-section-id="sidebar">
    <!-- 1-4 compact snippets stacked -->
  </aside>

  <footer class="editorial-byline" data-section-id="byline">
    <span>{Author} · {Source} · {Date}</span>
  </footer>
</div>
```

## Grid recipe

Two-column at wide widths, single-column at narrow widths.

```css
.editorial-canvas {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 280px;
  grid-template-areas:
    "masthead masthead"
    "headline headline"
    "lede     lede"
    "body     sidebar"
    "byline   byline";
  gap: 32px 40px;
  padding: 64px 72px;
  max-width: 1280px;
  margin: 0 auto;
}
.editorial-masthead { grid-area: masthead; }
.editorial-headline { grid-area: headline; }
.editorial-lede     { grid-area: lede; }
.editorial-body     { grid-area: body; }
.editorial-sidebar  { grid-area: sidebar; align-self: start; position: sticky; top: 32px; }
.editorial-byline   { grid-area: byline; }

.editorial-headline {
  font: 400 88px/0.95 var(--font-display);
  letter-spacing: 0.02em;
  text-transform: uppercase;
  margin: 0;
  background: linear-gradient(30deg, var(--accent-1), var(--accent-2));
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.ed-subdeck {
  display: block;
  font: 400 24px/1.3 var(--font-body);
  letter-spacing: normal;
  text-transform: none;
  color: var(--text-secondary);
  margin-top: 12px;
  -webkit-text-fill-color: var(--text-secondary);
}
.editorial-lede {
  font: 400 19px/1.55 var(--font-body);
  color: var(--text-primary);
  max-width: 64ch;
}
.dropcap {
  float: left;
  font: 400 84px/0.85 var(--font-display);
  color: var(--accent-1);
  margin: 4px 12px 0 0;
  text-transform: uppercase;
}
.editorial-body { font: 400 16px/1.65 var(--font-body); color: var(--text-primary); }
.editorial-body p { margin: 0 0 18px; max-width: 64ch; }
.ed-pull-quote {
  border-left: 3px solid var(--accent-1);
  padding: 8px 0 8px 24px;
  margin: 28px 0;
  font: 700 22px/1.4 var(--font-body);
  color: var(--text-primary);
  text-transform: uppercase;
  letter-spacing: 0.03em;
  max-width: 56ch;
}
.ed-figure {
  margin: 28px 0;
  padding: 20px;
  background: var(--panel);
  border-radius: var(--radius-card);
  border: 1px solid color-mix(in srgb, var(--accent-1) 18%, transparent);
}
.editorial-sidebar { display: flex; flex-direction: column; gap: 20px; }
```

At narrow widths (< 900px), drop sidebar into single-column flow:

```css
@media (max-width: 900px) {
  .editorial-canvas {
    grid-template-columns: 1fr;
    grid-template-areas: "masthead" "headline" "lede" "body" "sidebar" "byline";
  }
  .editorial-sidebar { position: static; }
}
```

## Sizing

Editorial is portrait-leaning, content-driven height.

| Use case | Width |
|---|---|
| Default / desktop reading | 1280 (max-width) |
| Tablet | 900 |
| Mobile | 720 (sidebar collapses) |
| **Never** | < 720 (text becomes cramped) |

## Composition rules

- **Headline does the work.** Bebas Neue at 88px+, gradient text. The headline carries the visual weight; everything else is supporting.
- **Lede ≤ 60 words.** It's a hook, not a summary.
- **Body in one column at narrow widths, two-column reading is anti-pattern for infographics.** The sidebar is a separate column — that's not "two-column body".
- **Snippets break up prose.** Aim for one inline snippet (chart, comparison, etc.) every 2-3 paragraphs of body. Long unbroken text walls fail the visual brief.
- **Pull quotes punctuate, don't repeat.** A pull quote highlights a different sentence than the surrounding paragraph already says.
- **Sidebar is supplementary.** Critical info goes in the body. Sidebar = related-links, definitions, side-stats.
- **Drop cap once, on the lede only.** Never per-paragraph.
- **Reading flow is top-to-bottom, left-to-right.** Sidebar reads as parallel context, not as a path.

## Style inheritance

Default: `aizfographics-style` (dark canvas, Bebas Neue + Montserrat). The `editorial` style file (`references/styles/editorial.md`) is a cleaner light-mode variant designed specifically for this canvas — recommend it when the user picks Editorial canvas without specifying a style.

## Anti-patterns

- Headline shorter than 4 words → not a headline, it's a tag. Either expand or pick a different canvas.
- More than 3 pull quotes → quotes lose impact when they're everywhere.
- Sidebar with > 4 items → break into two infographics or move some content into the body.
- Putting a flowchart / mind-map / fishbone snippet in the body → those are non-narrative. Use poster canvas instead.
- Dropcap on every paragraph → reads as decoration, not typography.

## File: references/canvases/poster.md

# Poster / Hero-Led Canvas

One big visual centerpiece + a ring of smaller support panels around it. The centerpiece is the *thing*: a flowchart, a fishbone, a quadrant matrix, a single timeline, an anatomical diagram, a mind-map, a venn — anything that wants the whole canvas's attention. Support panels add context (the legend, the takeaway, the source, related stats).

Best for single-subject deep-dives, "anatomy of X" pieces, framework explainers, mechanism breakdowns.

## Slots

| Slot | Purpose | Snippets that fit | Density cap |
|---|---|---|---|
| `header-strip` | Eyebrow + title + tagline (full bleed top) | (built into canvas) | 1 |
| `centerpiece` | The hero diagram. Owns 60-70% of vertical space. | Any complex snippet: `process-flow`, `flowchart`, `fishbone`, `swimlane`, `mind-map`, `anatomical`, `quadrant`, `venn`, `iceberg`, `journey-path`, `circular-flow`, `geographic`, `hierarchical`, `pyramid`, `funnel`, `network-graph`, `sankey-flow`. | 1 |
| `support-card` | Small contextual panel around the centerpiece. | Compact snippets: `statistical`, `stat-spotlight`, `list` (definition variant), `comparison` (mini variant). Plus element patterns: `callout-card.md`, legend-strip from `layout.md`. | up to 4 |
| `legend-strip` | Horizontal legend explaining centerpiece colors / roles | (built into canvas) | 1 |
| `footer` | Source + takeaway + attribution | (built into canvas) | 1 |

The centerpiece always owns the visual hierarchy. Support panels are visually quieter.

## Page skeleton

```html
<div class="infographic-canvas poster-canvas">

  <header class="poster-header" data-section-id="header">
    <span class="poster-eyebrow">{CATEGORY · TYPE}</span>
    <h1 class="poster-title gradient-text">{TITLE}</h1>
    <p class="poster-tagline">{One-line tagline that primes the centerpiece}</p>
  </header>

  <div class="poster-stage">

    <main class="poster-centerpiece" data-section-id="centerpiece">
      <!-- snippet: fishbone | flowchart | mind-map | anatomical | quadrant | etc. -->
    </main>

    <aside class="poster-supports">
      <div class="support-card" data-section-id="<id>"><!-- snippet --></div>
      <div class="support-card" data-section-id="<id>"><!-- snippet --></div>
      <div class="support-card" data-section-id="<id>"><!-- snippet --></div>
      <div class="support-card" data-section-id="<id>"><!-- snippet --></div>
    </aside>

  </div>

  <div class="poster-legend" data-section-id="legend">
    <!-- legend-strip snippet, horizontal -->
  </div>

  <footer class="poster-footer" data-section-id="footer">
    <span class="caption">{takeaway}</span>
    <span class="caption">{source} · {date}</span>
  </footer>
</div>
```

## Grid recipe

Centerpiece + right-side support column. At square/portrait widths, supports drop below.

```css
.poster-canvas {
  display: flex; flex-direction: column;
  gap: var(--gap-section);
  padding: 48px;
  min-height: 100vh;
}
.poster-header {
  text-align: left;
  border-bottom: 1px solid color-mix(in srgb, var(--text-muted) 25%, transparent);
  padding-bottom: 20px;
}
.poster-eyebrow {
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.12em;
  color: var(--accent-1);
}
.poster-title {
  font: 400 80px/1 var(--font-display);
  letter-spacing: 0.03em;
  text-transform: uppercase;
  margin: 8px 0;
}
.poster-tagline {
  font: 400 18px/1.5 var(--font-body);
  color: var(--text-secondary);
  max-width: 72ch;
  margin: 0;
}

.poster-stage {
  display: grid;
  grid-template-columns: minmax(0, 1fr) 320px;
  gap: 32px;
  flex: 1;
}
.poster-centerpiece {
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 22%, transparent),
      color-mix(in srgb, var(--accent-1) 44%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  padding: 32px;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: 600px;
}
.poster-supports {
  display: flex; flex-direction: column;
  gap: var(--gap-card);
}
.support-card {
  padding: 16px 18px;
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--text-muted) 30%, transparent);
  border-radius: var(--radius-card);
}

.poster-legend {
  border-top: 1px solid color-mix(in srgb, var(--text-muted) 25%, transparent);
  padding-top: 12px;
}
.poster-footer {
  display: flex; justify-content: space-between;
  font: 400 11px/1 var(--font-body);
  color: var(--text-muted);
}

@media (max-width: 1100px) {
  .poster-stage {
    grid-template-columns: 1fr;
  }
  .poster-supports {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
  }
}
```

## Sizing

Poster is canvas-shape-flexible — it adapts to its centerpiece's natural aspect.

| Use case | Width |
|---|---|
| Landscape (default) | 1600 |
| Square (anatomical diagrams, quadrants) | 1080 (supports below) |
| Portrait (vertical centerpiece like iceberg, pyramid) | 1080 |
| Wide (geographic, swimlane) | 1920 |
| **Never** | < 900 |

The centerpiece dictates aspect. A pyramid wants portrait, a swimlane wants wide.

## Composition rules

- **One centerpiece. One.** This canvas is built around exactly one hero diagram. If the content needs two, it's not a poster — switch to bento.
- **Centerpiece needs ≥ 60% of vertical space.** Anything less and it stops being the hero.
- **Supports are quieter.** No gradient borders on support cards (use plain 1px borders), no gradient text in support card titles. Hierarchy demands the centerpiece dominate.
- **Legend goes below the stage, full width.** Inside the centerpiece is anti-pattern (it competes with the diagram).
- **Pixel-locked centerpiece is fine.** If the centerpiece snippet uses pixel-locked geometry (flowchart, fishbone, swimlane), the canvas doesn't fight it — it just hosts it. The poster canvas itself is fluid; the centerpiece can be pixel-locked inside its container.
- **Tagline primes the centerpiece.** ≤ 18 words. It tells the reader what they're about to see.
- **Footer carries the takeaway.** One line. The "so what" of the diagram.

## Style inheritance

Default: `aizfographics-style`. The centerpiece's snippet may impose its own role-based palette (e.g., focal/primary/secondary nodes) — those are pulled from the style's role tokens, not invented.

## Anti-patterns

- Two centerpieces side-by-side → that's a comparison or split layout, not a poster. Use bento with two large cards.
- Centerpiece smaller than the supports combined → kills the hierarchy. Make it bigger or pick bento.
- Support cards with gradient borders → they shouldn't compete with the centerpiece visually.
- Title shorter than the tagline → headline should always be the largest text on the page.
- Forgetting the legend → if the centerpiece uses color/role coding, the legend is mandatory. Without it, the poster fails its job.

## File: references/compact-mode.md

# Compact Mode (user override)

Use when the user asks for compact output, max 3 insights, or one row. This overrides ALL template conventions, section counts, and standard density rules.

## Rules

- **ONE bento row max.** Hero headline + 2-3 cards. Source attribution small at bottom-right. Nothing else.
- **Maximum 50 words total on canvas.** Every pixel must earn its place.
- **Each card: max 12 words of copy.** Force brevity.
- **No filler sections.** Remove "about this infographic", decorative elements, any text that doesn't drive action.
- **Readability target: 5 seconds.** If the viewer can't grasp the point in 5 seconds, it's too dense.
- **Actionable or dead.** Every element must tell the reader to DO something differently.
- **No template loading required.** Skip the canvas/snippet/element load sequence. Build the single-row HTML directly from the skeleton below.
- **Style: always glassmorphism for growth hacking content.** Load `references/styles/glassmorphism.md`, NOT `references/styles/growth-hacking.md` (a different gold-serif style). For other content, use the style the user named, else `aizfographics-style`.
- The universal output rules in SKILL.md §6 and the quality gate in §7.5 still apply.

## Layout

```
┌─────────────────────────────────────────────────────┐
│  HOOK (one line, surprising stat or question)       │
├─────────────────────────────────────────────────────┤
│  [Card 1]     [Card 2]     [Card 3]                 │
├─────────────────────────────────────────────────────┤
│  Source attribution (small, bottom-right)           │
└─────────────────────────────────────────────────────┘
```

## Skeleton

```html
<div class="infographic-canvas compact">
  <h1 class="compact-hook">{one-line hook}</h1>
  <div class="compact-row">
    <article class="compact-card"><h3>{title}</h3><p>{max 12 words}</p></article>
    <article class="compact-card"><h3>{title}</h3><p>{max 12 words}</p></article>
    <article class="compact-card"><h3>{title}</h3><p>{max 12 words}</p></article>
  </div>
  <p class="compact-source">{source}</p>
</div>
```

```css
.infographic-canvas.compact { max-width: 1080px; display: flex; flex-direction: column; gap: var(--gap-section); }
.compact-row { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: var(--gap-card); }
.compact-row:has(> :nth-child(2):last-child) { grid-template-columns: repeat(2, minmax(0, 1fr)); }
.compact-source { align-self: flex-end; color: var(--text-secondary); font-size: 12px; }
```

## File: references/creator-tools.md

# Creator Tools

Authoring aids shown in the generated HTML during iteration: a floating toolbar, inline text editing, and an accent color editor. They are stripped from PNG exports automatically.

**Do not write this code by hand.** It lives in `assets/creator-tools.html` and is inserted by:

```bash
python "<skill-base-dir>/scripts/inject.py" output/<name>.html
```

The command also inserts the viewer features (`references/viewer-features.md`) and adds the Phosphor Icons link if the page lacks it. Re-running it replaces the earlier block, so it is safe after every regeneration. Use `--no-creator-tools` for agent or embed output and `--strip` to remove everything.

## What the user gets

| Surface | Behaviour |
|---|---|
| Toolbar (bottom-right) | Edit, Color, Save, Revert, Copy, Clean HTML. Every button shows icon and label. |
| Inline text editing | Pencil button or `e`. Text inside `.infographic-canvas` becomes editable. Emoji are removed and em/en dashes become hyphens as the user types. |
| Accent color editor | Palette button. Two inputs bound to `--accent-1` and `--accent-2`, eight preset pairs, reset link. |
| Undo / redo | `Ctrl+Z` / `Ctrl+Shift+Z`, 100 steps. |
| Autosave | Edits persist in localStorage per infographic and restore on reload with a toast. |
| Save (`Ctrl+S`) | Writes the cleaned HTML over the file (File System Access API in Chromium, download elsewhere). |
| Revert | Discards edits and reloads what was last generated. |

## What the generated HTML must provide

The tools depend on three things in the page. Get these right and everything works:

1. The root element has class `infographic-canvas`. Text outside it is not editable.
2. The accent pair is defined as `--accent-1` and `--accent-2` on `:root`, inside the first `<style>` block, and every accent use derives from those two variables. Other names (`--a1`, `--brand`) leave the color editor with nothing to change.
3. Editable text sits in `h1`-`h6`, `p`, `li`, `span`, `td`, `th`, `figcaption`, `label`, `dt` or `dd`. Text placed directly in a bare `div` cannot be edited.

## Known limits

- Save writes a clean file with the tools removed. To keep editing after a Save, run `inject.py` again.
- An inline edit replaces the element's content with plain text, so a styled `<span>` or `<em>` inside an edited element is lost. Keep emphasis in its own element.
- No in-browser PNG button. In-browser rasterizers cannot render `color-mix`, layered gradient borders or `backdrop-filter` reliably. After a Save, export with `scripts/export.py`.

## When to include

- **Include** for iteration HTML in Claude Code (the default).
- **Omit** (`--no-creator-tools`) for agent workflows with no interactive step, for embeds, and when the user asks for a clean or final file.

## File: references/elements/annotation.md

# Annotation — Margin Callouts with Leaders

A callout that lives **outside** the primary visualization bounds and points at something inside via a dashed leader line + landing dot. Use sparingly — annotations are for adding context the visualization cannot carry on its own, never for duplicating a label that's already there.

Direct adaptation of the "margin annotation" primitive from technical-diagram conventions, translated into the aizfographics dark-mode visual language (Montserrat sans, no serifs, no italic) so it matches the rest of the skill's output.

## When to use

- A data point needs a caveat or citation ("based on Q3 '25 snapshot", "excludes airdrop").
- A node's behaviour deserves a one-line explanation that would bloat the card if inlined.
- A section needs a "why" callout pointing at a specific element, not the whole section.

## When NOT to use

- To add decoration. Every annotation must carry information, not atmosphere.
- As a substitute for a missing label. Label the thing directly instead.
- Inside the canvas. Callouts live in the **margin** — outside card bounds, between sections, or in reserved right/left gutters. Never overlapping primary content.
- More than **2 per infographic.** Past that, the design is doing too little and the annotations are doing too much.

## Pattern (DOM)

Two parts: a `.callout` (the text block) and a `.callout-leader` (the dashed line + landing dot, drawn as SVG so it can bend). The callout is anchored via `position: absolute` to a relatively-positioned section container.

```html
<div class="callout-wrap" style="top: 120px; left: 16px;">
  <p class="callout">
    Vesting restarts at month 6 if the cliff is missed — this is the one edge
    case that breaks the linear unlock curve.
  </p>
  <svg class="callout-leader" viewBox="0 0 120 40" preserveAspectRatio="none">
    <path d="M 0 20 C 40 20, 60 30, 115 35"
          fill="none"
          stroke="color-mix(in srgb, var(--text-muted) 60%, transparent)"
          stroke-width="1"
          stroke-dasharray="3 3"/>
    <circle cx="115" cy="35" r="2.5"
            fill="color-mix(in srgb, var(--accent-1) 70%, transparent)"/>
  </svg>
</div>

<style>
.callout-wrap {
  position: absolute;
  width: 220px;
  pointer-events: none;
}
.callout {
  font: 400 11px/1.4 var(--font-body);
  color: var(--text-secondary);
  letter-spacing: 0;
  text-transform: none;
  margin: 0 0 4px 0;
}
.callout-leader {
  display: block;
  width: 120px;
  height: 40px;
  margin-top: 2px;
}
</style>
```

## Rules

- **Font**: Montserrat 400, 11px. Sentence case, never uppercase. Never italic (conflicts with the style's two-font rule — italic would read as a third typographic treatment).
- **Max 2 per infographic.** One is usually enough.
- **Leader is always dashed.** Solid leaders read as "this is a real connector" (see `connectors.md`). Dashed = "annotation, not structure".
- **Leader color**: `color-mix(in srgb, var(--text-muted) 60%, transparent)`. Never the full accent — the annotation supports the visualization, it doesn't compete with it.
- **Landing dot** uses accent-1 at 70% so the eye can trace the leader back to its target. 2.5px radius.
- **Position the text in the margin.** Never overlap cards, charts, or tables. If you can't find margin room, the infographic is too dense — increase width or cut content, don't cram the annotation inside.
- **One idea per callout.** A callout with two sentences of different points should be two callouts, or more likely a footnote strip.
- **Never annotate an annotation.** Callouts can only point at primary content.

## SVG variant (for annotations inside SVG diagrams)

If the visualization is an inline SVG (e.g. flowchart, circular-flow), render the callout inside the SVG as a `<g>` so it scales with the diagram:

```html
<g class="callout-g" transform="translate(24, 180)">
  <path d="M 0 0 C 40 0, 70 15, 110 20"
        fill="none"
        stroke="color-mix(in srgb, var(--text-muted) 60%, transparent)"
        stroke-width="1"
        stroke-dasharray="3 3"/>
  <circle cx="110" cy="20" r="2.5"
          fill="color-mix(in srgb, var(--accent-1) 70%, transparent)"/>
  <foreignObject x="-200" y="-28" width="200" height="52">
    <p xmlns="http://www.w3.org/1999/xhtml"
       style="font: 400 11px/1.4 var(--font-body);
              color: var(--text-secondary); margin: 0; text-align: right;">
      Claims queue drains lazily — expect 2–5 block latency under load.
    </p>
  </foreignObject>
</g>
```

Same rules apply. `foreignObject` keeps the text as real HTML so typography stays consistent with the rest of the infographic.

## File: references/elements/badges.md

# Badges — Status Pills and State Tags

Status indicators used across terminal, signal, forge, glasspaper, ash, and obsidian-ledger themes. Three variants; choose by theme.

## Variant 1: status-pill

4px border-radius rectangle. Used by default, forge, obsidian-ledger, and ash themes.

```html
<span class="badge-pill badge-active">NOMINAL</span>
<span class="badge-pill badge-warning">PENDING</span>
<span class="badge-pill badge-error">CRITICAL</span>
<span class="badge-pill badge-offline">OFFLINE</span>
<span class="badge-pill badge-neutral">INFO</span>

<style>
.badge-pill {
  display: inline-block;
  padding: 4px 8px;
  border-radius: 4px;
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  border: 1px solid transparent;
}
.badge-active {
  color: var(--positive, #00D018);
  background: color-mix(in srgb, var(--positive, #00D018) 12%, transparent);
  border-color: color-mix(in srgb, var(--positive, #00D018) 35%, transparent);
}
.badge-warning {
  color: #F3A950;
  background: color-mix(in srgb, #F3A950 12%, transparent);
  border-color: color-mix(in srgb, #F3A950 35%, transparent);
}
.badge-error {
  color: var(--negative, #D0002D);
  background: color-mix(in srgb, var(--negative, #D0002D) 12%, transparent);
  border-color: color-mix(in srgb, var(--negative, #D0002D) 35%, transparent);
}
.badge-offline {
  color: var(--text-muted, #606068);
  background: color-mix(in srgb, var(--text-muted, #606068) 12%, transparent);
  border-color: color-mix(in srgb, var(--text-muted, #606068) 35%, transparent);
}
.badge-neutral {
  color: var(--text-secondary, #A0A0A8);
  background: color-mix(in srgb, var(--text-secondary, #A0A0A8) 10%, transparent);
  border-color: color-mix(in srgb, var(--text-secondary, #A0A0A8) 25%, transparent);
}
</style>
```

## Variant 2: dot-label

Live indicator dot + text label. Used by signal and forge themes. The single dot `box-shadow` glow is permitted in signal theme only.

```html
<div class="dot-label dot-active">
  <span class="dot"></span>
  <span class="dot-text">ACTIVE</span>
</div>
<div class="dot-label dot-error">
  <span class="dot"></span>
  <span class="dot-text">BREACH</span>
</div>
<div class="dot-label dot-offline">
  <span class="dot"></span>
  <span class="dot-text">OFFLINE</span>
</div>

<style>
.dot-label {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font: 700 10px/1 monospace;
  text-transform: uppercase;
  letter-spacing: 0.10em;
}
.dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  flex-shrink: 0;
}
.dot-active .dot  { background: var(--positive, #00D018); }
.dot-active .dot-text { color: var(--positive, #00D018); }

.dot-error .dot   { background: var(--negative, #D0002D); }
.dot-error .dot-text  { color: var(--negative, #D0002D); }

.dot-offline .dot { background: var(--text-muted, #606068); }
.dot-offline .dot-text { color: var(--text-muted, #606068); }

/* Signal theme only: permitted glow on the dot */
.signal-theme .dot-active .dot {
  box-shadow: 0 0 4px #FF4500;
}
</style>
```

## Variant 3: inline-tag

Flat chip, no border, opacity-based depth. Used by glasspaper theme.

```html
<span class="inline-tag tag-active">Active</span>
<span class="inline-tag tag-muted">Pending</span>

<style>
.inline-tag {
  display: inline-block;
  padding: 3px 8px;
  border-radius: 4px;
  font: 600 11px/1 sans-serif;
  letter-spacing: 0.02em;
}
.tag-active {
  background: rgba(255,255,255,0.10);
  color: var(--text-primary, #C9B8F0);
}
.tag-muted {
  background: rgba(255,255,255,0.05);
  color: var(--text-secondary, #8AB4D4);
}
</style>
```

## Semantic color map

| State | Color | CSS var |
|---|---|---|
| Active / nominal / success | Green | `--positive` |
| Warning / pending | Amber | `#F3A950` (or theme amber) |
| Error / critical / breach | Red | `--negative` |
| Offline / inactive / dim | Muted gray | `--text-muted` |
| Neutral / info | Secondary gray | `--text-secondary` |

## Theme overrides

**Forge:** badge text in ALL CAPS (`NOMINAL`, `CRITICAL`, `OFFLINE`), monospace font, no pill — use `status-pill` variant with 0 border-radius override.

**Terminal:** no background fill; colored text only using terminal syntax colors (`#3FB950` active, `#F78166` error, `#8B949E` offline). Still use `status-pill` variant but strip bg and border.

**Signal:** ALL CAPS text, monospace, tight `letter-spacing: 0.10em`. Use `dot-label` variant; signal-theme glow class permitted on active dot only.

**Ash:** grayscale only — no color on badges. Use `#D0D0D0` for active, `#888888` for warning, `#555555` for error/offline, small-caps style.

## Step-connector badge override

When used as step-number badges in `step-connector` snippet, override to circle (default and glasspaper themes) or hard square (terminal/forge/ash themes):

```css
/* Circle number badge */
.step-badge {
  width: 32px;
  height: 32px;
  border-radius: 50%;   /* circle */
  background: var(--accent-1);
  color: var(--on-accent, #0F1115);
  display: flex; align-items: center; justify-content: center;
  font: 700 14px/1 var(--font-body);
  flex-shrink: 0;
}

/* Square number badge (terminal/forge/ash) */
.step-badge-square {
  width: 32px;
  height: 32px;
  border-radius: 0;     /* hard square */
  background: var(--accent-1);
  color: var(--on-accent, #0F1115);
  display: flex; align-items: center; justify-content: center;
  font: 700 14px/1 monospace;
  flex-shrink: 0;
}
```

## Variant 4: numbered-step badge

Small numbered chip used in card corners or step-flow nodes. Pure number, no label.

```html
<span class="badge-num">01</span>
<span class="badge-num badge-num--filled">02</span>

<style>
.badge-num {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 28px;
  height: 28px;
  padding: 0 8px;
  border-radius: 999px;
  border: 1px solid color-mix(in srgb, var(--accent-1) 45%, transparent);
  background: transparent;
  color: var(--accent-1);
  font: 700 14px/1 var(--font-display);
  letter-spacing: 0.05em;
  font-variant-numeric: tabular-nums;
}
.badge-num--filled {
  background: var(--accent-1);
  color: var(--on-accent);
  border-color: var(--accent-1);
}

/* Corner-mounted on a card: */
.card { position: relative; }
.card .badge-num--corner {
  position: absolute;
  top: -14px;
  right: 14px;
}
</style>
```

Use cases:
- Top-right corner of cards in a numbered grid (1, 2, 3, 4).
- Inline at the start of step-connector nodes.
- Paired with `tagged-header` for "01 — DISCOVERY" style labels.

Rules:
- Always tabular numerals (`font-variant-numeric: tabular-nums`) so 01/10 stay the same width.
- Use 2-digit zero-padded format (`01`, `02` … `09`) for ≤ 9 steps. Drop the zero only when count exceeds 9.
- Mix filled + outlined only when there's a "current step" — filled = current/active, outlined = upcoming. Otherwise pick one variant per infographic.

## Rules

- Never add a container div or circular bg behind a Phosphor icon — that is a separate icon rule from `icons.md`. Badge backgrounds here are for text-based status labels only.
- Use exactly one badge variant per infographic — do not mix pill + dot-label.
- Numbered-step badges may co-exist with one other badge variant since they serve different semantics (sequence vs status).
- In Ash theme: no color. Use only the 4 defined gray stops.

## File: references/elements/callout-card.md

# Callout Card — Folded-corner Container

A card with a notched / folded bottom-right corner, used for emphasis callouts, "note" panels, and quoted insights. Distinct from `.card` (clean rectangle) because the folded corner signals "look here, this is annotated."

Use sparingly — max 2 per infographic. If everything has a folded corner, nothing does.

## When to use

- Pull-quote or insight callout that needs more weight than a regular card.
- Annotation panel sitting next to a chart or metric.
- "Note" / "caveat" / "key takeaway" boxes.

## When NOT to use

- Normal grid cards — use `.card` (in `decorative.md` / inline).
- Status pills or badges — use `badges.md`.
- Multi-card grids — folded corners stack badly when repeated.

## HTML / CSS

```html
<div class="callout-card">
  <div class="callout-card__body">
    <div class="card-title">Key insight</div>
    <p class="body">Community supply unlocks 4× faster than team supply over the first 24 months.</p>
  </div>
</div>

<style>
.callout-card {
  --fold: 22px;
  position: relative;
  padding: 24px;
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-1) 35%, transparent);
  border-radius: var(--radius-card);
  /* CSS clip-path notches the bottom-right corner */
  clip-path: polygon(
    0 0,
    100% 0,
    100% calc(100% - var(--fold)),
    calc(100% - var(--fold)) 100%,
    0 100%
  );
}

/* Fold triangle — sits inside the notch */
.callout-card::after {
  content: "";
  position: absolute;
  right: 0;
  bottom: 0;
  width: var(--fold);
  height: var(--fold);
  background: color-mix(in srgb, var(--accent-1) 25%, var(--panel));
  clip-path: polygon(100% 0, 100% 100%, 0 100%);
}
</style>
```

## Variants

**Accent-tinted (default):** subtle accent wash background.
```css
.callout-card { background: color-mix(in srgb, var(--accent-1) 6%, var(--panel)); }
```

**Bordered-only:** transparent fill, dashed border.
```css
.callout-card {
  background: transparent;
  border-style: dashed;
}
```

**Tab + fold combined:** add a `.tagged-header` strip (see `tagged-header.md`) on top of the card for a banner-headed callout.

## Rules

- Fold size: 16-28px. Smaller looks like a render bug; larger eats content.
- Never place text inside the fold area — leave at least `var(--fold) + 8px` of padding on the bottom-right.
- Fold direction is always bottom-right. Don't mirror to other corners — readers expect the bottom-right convention.
- Use `--accent-1` border at 30-40% opacity. Never solid accent border.
- Cap: 2 per infographic. Over that, demote extras to plain `.card`.

## File: references/elements/charts.md

# Charts — SVG + CSS + Canvas

Static charts use pure SVG and CSS (no library). Canvas charts (radar, bubble, treemap, waffle) require an external library — load it conditionally, only when that chart type is used.

## When to use each

| Data shape | Chart | Renderer |
|-----------|-------|----------|
| Parts of a whole, 3–5 segments | **pie** (default) — donut only on explicit request | SVG |
| Parts of a whole, 2 segments, or 6–8 segments, or any segment over 75% | horizontal segmented bar | CSS |
| Comparing ≤10 discrete values | horizontal bar | CSS |
| A trend over time, 4-24 points | **line** or **area** | SVG (generated) |
| Discrete periods or categories, 3-12 values | **column** | SVG (generated) |
| Progress toward a goal | progress ring or progress bar | SVG / CSS |
| Multi-attribute comparison across 5–8 axes | **radar / spider** | Chart.js (canvas) |
| 3-variable scatter (x, y, bubble size) | **bubble** | Chart.js (canvas) |
| Hierarchical parts of a whole, 6+ segments | **treemap** | D3 (SVG) |
| Holder / allocation distribution at a glance | **waffle** | raw canvas |
| Hierarchical levels by magnitude, 3–6 tiers | **pyramid** | SVG |
| Ranked horizontal bar with emphasis flag on value | **arrow-flag bar** | CSS |
| Cyclical / oscillating values over time with peak callouts | **wave (multi-line sine)** | SVG |
| Multi-category radial spread, 3–7 categories | **rainbow arc** | SVG |
| Target vs actual / goal vs progress per category | **bullet bar** | CSS |

This table is the single source for chart choice; templates and snippets defer to it. Past 8 segments, or 6+ of similar size, use a treemap. Fold every segment under 3% into one "Other" segment and list its parts in the legend.

## CDN loading (canvas charts only)

Add to `<head>` **only** when the output includes a canvas chart. Never add globally.

```html
<!-- Chart.js: radar and bubble charts -->
<script src="https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js"></script>

<!-- D3: treemap (and sankey-flow / network-graph snippets) -->
<script src="https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js"></script>
```

## Color resolution helper

CSS variables (including `color-mix()`) cannot be passed directly to Chart.js or canvas APIs. Use this helper at the top of every canvas chart script block:

```js
function resolveColor(v) {
  const c = document.createElement('canvas');
  c.width = c.height = 1;
  const x = c.getContext('2d');
  x.fillStyle = v; x.fillRect(0,0,1,1);
  const [r,g,b] = x.getImageData(0,0,1,1).data;
  return { rgb: `rgb(${r},${g},${b})`, rgba: a => `rgba(${r},${g},${b},${a})` };
}
const root = getComputedStyle(document.documentElement);
const c1 = resolveColor(root.getPropertyValue('--accent-1').trim());
const c2 = resolveColor(root.getPropertyValue('--accent-2').trim());
const tp = resolveColor(root.getPropertyValue('--text-primary').trim());
const tm = resolveColor(root.getPropertyValue('--text-muted').trim());
```

## Playwright export rule

All canvas charts must set `data-canvas-ready="true"` on the element after drawing completes. Chart.js: add it after `new Chart(...)`. D3: add it after layout computation. Raw canvas: add it at the end of the draw function. No `async`/`await` — draw synchronously on `DOMContentLoaded`.

## Pie chart (default)

Solid pie. No center hole. Segments are filled with **shades of `--accent-1` only** — never `--accent-2`, never any other accent, never any other hex. The shade ladder is fixed (below). Apply darkest → lightest, biggest → smallest segment, so the eye reads weight before label.

```html
<!-- Pie via stroked circle: r=50, stroke-width=100 fills center → edge.
     Circumference = 2 * π * 50 ≈ 314.159. -->
<svg class="pie" viewBox="0 0 200 200" width="200" height="200">
  <!-- background disc (negative space, very faint) -->
  <circle cx="100" cy="100" r="50" fill="none"
          stroke="color-mix(in srgb, var(--text-primary) 6%, transparent)"
          stroke-width="100"/>
  <!-- Segment 1 — 40% — shade 100 (pure accent-1) -->
  <circle cx="100" cy="100" r="50" fill="none"
          stroke="var(--accent-1)"
          stroke-width="100"
          stroke-dasharray="125.66 314.16"
          stroke-dashoffset="0"
          transform="rotate(-90 100 100)"/>
  <!-- Segment 2 — 25% — shade 75 -->
  <circle cx="100" cy="100" r="50" fill="none"
          stroke="color-mix(in srgb, var(--accent-1) 75%, var(--canvas))"
          stroke-width="100"
          stroke-dasharray="78.54 314.16"
          stroke-dashoffset="-125.66"
          transform="rotate(-90 100 100)"/>
  <!-- Segment 3 — 20% — shade 55 -->
  <circle cx="100" cy="100" r="50" fill="none"
          stroke="color-mix(in srgb, var(--accent-1) 55%, var(--canvas))"
          stroke-width="100"
          stroke-dasharray="62.83 314.16"
          stroke-dashoffset="-204.20"
          transform="rotate(-90 100 100)"/>
  <!-- Segment 4 — 15% — shade 35 -->
  <circle cx="100" cy="100" r="50" fill="none"
          stroke="color-mix(in srgb, var(--accent-1) 35%, var(--canvas))"
          stroke-width="100"
          stroke-dasharray="47.12 314.16"
          stroke-dashoffset="-267.03"
          transform="rotate(-90 100 100)"/>
  <!-- … additional segments … -->
  <!-- Hairline divider ring on top for segment edges (optional, recommended) -->
  <circle cx="100" cy="100" r="100" fill="none"
          stroke="color-mix(in srgb, var(--canvas) 100%, transparent)"
          stroke-width="0"/>
</svg>
```

**Formula:** `stroke-dasharray = [percent × 314.16, 314.16]`. `stroke-dashoffset = -cumulative_percent × 314.16`. Each segment rotates -90° so 0% starts at 12 o'clock. Labels go OUTSIDE the pie (legend strip or leader lines), never inside — solid fills leave no room for centered text.

### Mono-accent shade ladder (binding for all parts-of-a-whole charts)

Pies, segmented bars, treemaps, waffles, and any other parts-of-a-whole chart use **only these shades of `--accent-1`** — in this order, largest → smallest segment:

| Order | Shade | CSS |
|---|---|---|
| 1 | 100 | `var(--accent-1)` |
| 2 | 75  | `color-mix(in srgb, var(--accent-1) 75%, var(--canvas))` |
| 3 | 55  | `color-mix(in srgb, var(--accent-1) 55%, var(--canvas))` |
| 4 | 35  | `color-mix(in srgb, var(--accent-1) 35%, var(--canvas))` |
| 5 | 22  | `color-mix(in srgb, var(--accent-1) 22%, var(--canvas))` |
| 6 | 14  | `color-mix(in srgb, var(--accent-1) 14%, var(--canvas))` |
| 7 | 8   | `color-mix(in srgb, var(--accent-1) 8%,  var(--canvas))` |
| 8 | 5   | `color-mix(in srgb, var(--accent-1) 5%,  var(--canvas))` |

Rules:
- Never use `--accent-2`, `--positive`, `--negative`, or any other hex in a parts-of-a-whole chart. Hue stays constant; only luminosity varies.
- If a chart needs more than 8 segments, you've exceeded the cap — split into two charts or switch to treemap.
- Legend dots use the exact same shade mix as the corresponding segment.
- Semantic colors (`--positive` for gains, `--negative` for losses) are still allowed in non-chart contexts (status pills, deltas, KPI trend arrows) — the mono-accent rule applies to part-of-whole geometry only.

### Donut variant (only on explicit user request)

If the user explicitly asks for a donut, switch to `r=80, stroke-width=28` (circumference 502.65) and keep the same mono-accent shade ladder. Otherwise, default to pie.

## Horizontal segmented bar (tokenomics-friendly)

```html
<div class="hseg-bar">
  <div class="hseg" style="--pct: 40; background: var(--accent-1);">
    <span class="hseg-label">Community</span>
    <span class="hseg-value">40%</span>
  </div>
  <div class="hseg" style="--pct: 25; background: color-mix(in srgb, var(--accent-1) 75%, var(--canvas));">
    <span class="hseg-label">Ecosystem</span>
    <span class="hseg-value">25%</span>
  </div>
  <div class="hseg" style="--pct: 20; background: color-mix(in srgb, var(--accent-1) 55%, var(--canvas));">
    <span class="hseg-label">Team</span>
    <span class="hseg-value">20%</span>
  </div>
  <div class="hseg" style="--pct: 15; background: color-mix(in srgb, var(--accent-1) 35%, var(--canvas));">
    <span class="hseg-label">Investors</span>
    <span class="hseg-value">15%</span>
  </div>
</div>

<style>
.hseg-bar {
  display: flex;
  width: 100%;
  height: 56px;
  border-radius: var(--radius-card);
  overflow: hidden;
}
.hseg {
  flex: var(--pct);
  position: relative;
  display: flex;
  flex-direction: column;
  justify-content: center;
  padding: 0 12px;
  color: var(--on-accent);
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.hseg-value {
  font: 400 18px/1 var(--font-display);
  letter-spacing: 0.04em;
  margin-top: 4px;
}
</style>
```

## Horizontal bar (ranked comparison)

```html
<div class="hbar-chart">
  <div class="hbar-row">
    <span class="hbar-label">Relay</span>
    <div class="hbar-track">
      <div class="hbar-fill" style="--pct: 82;"></div>
    </div>
    <span class="hbar-value">82%</span>
  </div>
  <!-- repeat -->
</div>

<style>
.hbar-chart { display: flex; flex-direction: column; gap: 8px; }
.hbar-row {
  display: grid;
  grid-template-columns: 120px 1fr 48px;
  align-items: center;
  gap: 12px;
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
.hbar-track {
  height: 14px;
  background: color-mix(in srgb, var(--text-primary) 6%, transparent);
  border-radius: 7px;
  overflow: hidden;
}
.hbar-fill {
  width: calc(var(--pct) * 1%);
  height: 100%;
  background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
}
.hbar-value {
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
  text-align: right;
}
</style>
```

## Progress ring

```html
<svg class="progress-ring" viewBox="0 0 120 120" width="120" height="120">
  <circle cx="60" cy="60" r="50" fill="none"
          stroke="color-mix(in srgb, var(--text-primary) 8%, transparent)"
          stroke-width="10"/>
  <circle cx="60" cy="60" r="50" fill="none" stroke="var(--accent-1)"
          stroke-width="10"
          stroke-linecap="round"
          stroke-dasharray="219.9 314.16"
          stroke-dashoffset="0"
          transform="rotate(-90 60 60)"/>
  <text x="60" y="66" text-anchor="middle"
        font-family="Bebas Neue" font-size="28"
        fill="var(--accent-1)">70%</text>
</svg>
```

`dasharray = percent * 2 * π * r`. For r=50, circumference ≈ 314.16.

## Legend pattern

```html
<ul class="chart-legend">
  <li><span class="swatch" style="background: var(--accent-1);"></span>Community <strong>40%</strong></li>
  <li><span class="swatch" style="background: color-mix(in srgb, var(--accent-1) 75%, var(--canvas));"></span>Ecosystem <strong>25%</strong></li>
</ul>

<style>
.chart-legend { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 8px; }
.chart-legend li {
  display: flex; align-items: center; gap: 10px;
  font: 400 14px/1.2 var(--font-body);
  color: var(--text-secondary);
}
.chart-legend li strong {
  margin-left: auto;
  font-weight: 700;
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
}
.swatch {
  width: 12px; height: 12px;
  border-radius: 2px;
  flex-shrink: 0;
}
</style>
```

## Radar / Spider chart (Chart.js)

**Use case:** Compare 2 protocols or options across 5–8 labelled dimensions (security, decentralization, fees, speed, UX). The polygon shape makes relative strengths/weaknesses immediately legible.

**Max datasets:** 3 (beyond that, fill areas overlap illegibly).

```html
<!-- Requires Chart.js in <head> -->
<div style="max-width: 400px; margin: 0 auto;">
  <canvas id="radar-1" width="400" height="400"></canvas>
</div>
<script>
document.addEventListener('DOMContentLoaded', function() {
  function resolveColor(v) {
    const c = document.createElement('canvas'); c.width = c.height = 1;
    const x = c.getContext('2d'); x.fillStyle = v; x.fillRect(0,0,1,1);
    const [r,g,b] = x.getImageData(0,0,1,1).data;
    return { rgb: `rgb(${r},${g},${b})`, rgba: a => `rgba(${r},${g},${b},${a})` };
  }
  const root = getComputedStyle(document.documentElement);
  const c1 = resolveColor(root.getPropertyValue('--accent-1').trim());
  const c2 = resolveColor(root.getPropertyValue('--accent-2').trim());
  const tp = resolveColor(root.getPropertyValue('--text-primary').trim());
  const tm = resolveColor(root.getPropertyValue('--text-muted').trim());

  const el = document.getElementById('radar-1');
  new Chart(el, {
    type: 'radar',
    data: {
      labels: ['Security', 'Decentralization', 'Speed', 'Fees', 'UX', 'Liquidity'],
      datasets: [
        {
          label: 'Protocol A',
          data: [85, 70, 60, 90, 75, 80],
          borderColor: c1.rgb, backgroundColor: c1.rgba(0.2),
          borderWidth: 2, pointBackgroundColor: c1.rgb, pointRadius: 4,
        },
        {
          label: 'Protocol B',
          data: [60, 90, 80, 65, 55, 70],
          borderColor: c2.rgb, backgroundColor: c2.rgba(0.2),
          borderWidth: 2, pointBackgroundColor: c2.rgb, pointRadius: 4,
        }
      ]
    },
    options: {
      animation: false,
      responsive: false,
      scales: {
        r: {
          min: 0, max: 100,
          ticks: { display: false },
          grid: { color: tm.rgba(0.25) },
          pointLabels: {
            color: tp.rgb,
            font: { family: "'Montserrat', sans-serif", size: 11, weight: '700' },
          },
          angleLines: { color: tm.rgba(0.25) },
        }
      },
      plugins: {
        legend: {
          position: 'bottom',
          labels: {
            color: tp.rgb,
            font: { family: "'Montserrat', sans-serif", size: 11 },
            boxWidth: 12, padding: 16,
          }
        }
      }
    }
  });
  el.dataset.canvasReady = 'true';
});
</script>
```

---

## Bubble chart (Chart.js)

**Use case:** 3-variable comparison — x-axis, y-axis, and bubble radius each encode a different metric (e.g. TVL × APY × market cap). Shows outliers and clusters across 3 dimensions at once.

**Max bubbles per dataset:** 12 (beyond that, labels and circles overlap).

```html
<!-- Requires Chart.js in <head> -->
<div style="width: 100%;">
  <canvas id="bubble-1" width="560" height="320"></canvas>
</div>
<script>
document.addEventListener('DOMContentLoaded', function() {
  function resolveColor(v) {
    const c = document.createElement('canvas'); c.width = c.height = 1;
    const x = c.getContext('2d'); x.fillStyle = v; x.fillRect(0,0,1,1);
    const [r,g,b] = x.getImageData(0,0,1,1).data;
    return { rgb: `rgb(${r},${g},${b})`, rgba: a => `rgba(${r},${g},${b},${a})` };
  }
  const root = getComputedStyle(document.documentElement);
  const c1 = resolveColor(root.getPropertyValue('--accent-1').trim());
  const c2 = resolveColor(root.getPropertyValue('--accent-2').trim());
  const tp = resolveColor(root.getPropertyValue('--text-primary').trim());
  const tm = resolveColor(root.getPropertyValue('--text-muted').trim());

  const el = document.getElementById('bubble-1');
  new Chart(el, {
    type: 'bubble',
    data: {
      datasets: [
        {
          label: 'Protocol A',
          // x = TVL (Bn), y = APY (%), r = bubble radius (scale to market cap)
          data: [{ x: 2.4, y: 18, r: 24 }, { x: 4.1, y: 12, r: 16 }],
          backgroundColor: c1.rgba(0.7), borderColor: c1.rgb, borderWidth: 2,
        },
        {
          label: 'Protocol B',
          data: [{ x: 1.2, y: 28, r: 20 }, { x: 3.6, y: 9, r: 12 }],
          backgroundColor: c2.rgba(0.7), borderColor: c2.rgb, borderWidth: 2,
        }
      ]
    },
    options: {
      animation: false,
      responsive: false,
      scales: {
        x: {
          title: { display: true, text: 'TVL (Bn)', color: tm.rgb, font: { family: "'Montserrat', sans-serif", size: 11 } },
          ticks: { color: tm.rgb, font: { family: "'Montserrat', sans-serif", size: 10 } },
          grid: { color: tm.rgba(0.15) },
        },
        y: {
          title: { display: true, text: 'APY %', color: tm.rgb, font: { family: "'Montserrat', sans-serif", size: 11 } },
          ticks: { color: tm.rgb, font: { family: "'Montserrat', sans-serif", size: 10 } },
          grid: { color: tm.rgba(0.15) },
        }
      },
      plugins: {
        legend: {
          position: 'bottom',
          labels: { color: tp.rgb, font: { family: "'Montserrat', sans-serif", size: 11 }, boxWidth: 12 }
        },
        tooltip: {
          callbacks: { label: ctx => `${ctx.dataset.label}: TVL ${ctx.raw.x}B · APY ${ctx.raw.y}% · Mkt ${ctx.raw.r}` }
        }
      }
    }
  });
  el.dataset.canvasReady = 'true';
});
</script>
```

---

## Treemap (D3, SVG)

**Use case:** Hierarchical allocation where area encodes magnitude — more expressive than a donut when there are 6+ categories or when relative size matters more than exact angles.

**Max leaves:** 16. Beyond that, small cells become illegible.

```html
<!-- Requires D3 in <head> -->
<div id="treemap-1" style="width: 100%; aspect-ratio: 16 / 9;"></div>
<script>
document.addEventListener('DOMContentLoaded', function() {
  function resolveColor(v) {
    const c = document.createElement('canvas'); c.width = c.height = 1;
    const x = c.getContext('2d'); x.fillStyle = v; x.fillRect(0,0,1,1);
    const [r,g,b] = x.getImageData(0,0,1,1).data;
    return `rgb(${r},${g},${b})`;
  }
  const root = getComputedStyle(document.documentElement);
  const c1 = resolveColor(root.getPropertyValue('--accent-1').trim());
  const c2 = resolveColor(root.getPropertyValue('--accent-2').trim());
  const tp = root.getPropertyValue('--text-primary').trim();

  const data = {
    name: 'root',
    children: [
      { name: 'Community', value: 40 },
      { name: 'Ecosystem', value: 25 },
      { name: 'Team',      value: 20 },
      { name: 'Investors', value: 15 },
    ]
  };

  const wrap = document.getElementById('treemap-1');
  const W = wrap.clientWidth || 640;
  const H = Math.round(W * 9 / 16);

  const colorScale = d3.scaleOrdinal()
    .range([c1, c2, d3.interpolateRgb(c1, c2)(0.33), d3.interpolateRgb(c1, c2)(0.66)]);

  const hierarchy = d3.hierarchy(data).sum(d => d.value);
  d3.treemap().size([W, H]).padding(4).round(true)(hierarchy);

  const svg = d3.select(wrap).append('svg')
    .attr('width', W).attr('height', H).style('display', 'block');

  const cell = svg.selectAll('g')
    .data(hierarchy.leaves()).join('g')
    .attr('transform', d => `translate(${d.x0},${d.y0})`);

  cell.append('rect')
    .attr('width',  d => d.x1 - d.x0)
    .attr('height', d => d.y1 - d.y0)
    .attr('rx', 6)
    .attr('fill', d => colorScale(d.data.name))
    .attr('fill-opacity', 0.88);

  cell.filter(d => (d.x1 - d.x0) > 64 && (d.y1 - d.y0) > 40)
    .append('text')
    .attr('x', 12).attr('y', 28)
    .attr('fill', '#ffffff')
    .attr('font-family', "'Montserrat', sans-serif")
    .attr('font-weight', '700').attr('font-size', '13')
    .text(d => d.data.name);

  cell.filter(d => (d.x1 - d.x0) > 64 && (d.y1 - d.y0) > 56)
    .append('text')
    .attr('x', 12).attr('y', 50)
    .attr('fill', 'rgba(255,255,255,0.8)')
    .attr('font-family', "'Bebas Neue', sans-serif")
    .attr('font-size', '22')
    .text(d => `${d.data.value}%`);

  wrap.dataset.canvasReady = 'true';
});
</script>
```

---

## Waffle chart (raw canvas)

**Use case:** Show a distribution across 2–5 segments as a 10×10 grid of 100 colored cells. Better than a donut when exact counts matter (each cell = 1%) or when the aesthetic calls for a grid-based, data-dense look.

**Constraint:** Values must sum to 100. Round before rendering — any remainder fills as the last segment.

```html
<div style="display: flex; gap: 32px; align-items: center; flex-wrap: wrap;">
  <canvas id="waffle-1" width="352" height="352"></canvas>
  <ul class="chart-legend">
    <li><span class="swatch" style="background: var(--accent-1);"></span>Community <strong>40%</strong></li>
    <li><span class="swatch" style="background: color-mix(in srgb, var(--accent-1) 75%, var(--canvas));"></span>Ecosystem <strong>25%</strong></li>
    <li><span class="swatch" style="background: color-mix(in srgb, var(--accent-1) 45%, transparent);"></span>Team <strong>20%</strong></li>
    <li><span class="swatch" style="background: color-mix(in srgb, var(--text-muted) 60%, transparent);"></span>Investors <strong>15%</strong></li>
  </ul>
</div>
<script>
document.addEventListener('DOMContentLoaded', function() {
  function resolveColor(v) {
    const c = document.createElement('canvas'); c.width = c.height = 1;
    const x = c.getContext('2d'); x.fillStyle = v; x.fillRect(0,0,1,1);
    const [r,g,b] = x.getImageData(0,0,1,1).data;
    return { rgb: `rgb(${r},${g},${b})`, rgba: a => `rgba(${r},${g},${b},${a})` };
  }
  const root = getComputedStyle(document.documentElement);
  const c1 = resolveColor(root.getPropertyValue('--accent-1').trim());
  const c2 = resolveColor(root.getPropertyValue('--accent-2').trim());
  const tm = resolveColor(root.getPropertyValue('--text-muted').trim());

  const segments = [
    { value: 40, color: c1.rgb },
    { value: 25, color: c2.rgb },
    { value: 20, color: c1.rgba(0.45) },
    { value: 15, color: tm.rgba(0.55) },
  ];

  const canvas = document.getElementById('waffle-1');
  const ctx = canvas.getContext('2d');
  const cellSize = 32, gap = 3.5, cols = 10, radius = 5;

  let cell = 0;
  segments.forEach(seg => {
    for (let i = 0; i < Math.round(seg.value); i++, cell++) {
      const col = cell % cols;
      const row = Math.floor(cell / cols);
      const x = col * (cellSize + gap);
      const y = row * (cellSize + gap);
      ctx.fillStyle = seg.color;
      ctx.beginPath();
      ctx.roundRect(x, y, cellSize, cellSize, radius);
      ctx.fill();
    }
  });
  canvas.dataset.canvasReady = 'true';
});
</script>
```

---

## Rules

- Values are always labeled on or next to the chart. Never require viewers to guess.
- Parts-of-a-whole charts use the mono-accent shade ladder only. Multi-series charts use at most 4 series drawn from the accent pair.
- Never use rainbow/cross-hue palettes unless the data requires maximum distinction (then pull from the 6-pair primaries).
- Never animate proportions — chart values are static. (Number counters animate via `data-counter-to`, see `viewer-features.md`.)
- When a donut is requested, its center text carries the primary metric.
- **Bars and columns start at zero.** A truncated axis exaggerates differences. Bar length is `value / max * 100%`, never an eyeballed width.
- **Geometry comes from the numbers.** Pie arcs, bar widths, funnel and pyramid tiers are computed from the data with the formula in each section. A tier or segment that computes to under 4% of the width is drawn at 4% and labeled with its true value.
- **Raw `<canvas>` charts scale by `devicePixelRatio`**: set `canvas.width = cssWidth * devicePixelRatio`, same for height, then `ctx.scale(devicePixelRatio, devicePixelRatio)`. Otherwise the 2x PNG is blurry.
- **Fonts in chart scripts come from the style**, not a literal: `getComputedStyle(document.documentElement).getPropertyValue('--font-body').trim()` (or `--font-display`). The literals in the script examples below are the default style's.

### Number formatting (binding everywhere, not only charts)

| Value | Write | Not |
|---|---|---|
| 1,000 to 999,999 | `12.4K` or `12,400` | `12400` |
| Millions / billions | `$1.2B`, `340M` | `$1,200,000,000` in a KPI |
| Percent | `12.4%` (one decimal at most) | `12.38%` |
| Parts of a whole | Round so the displayed values sum to exactly 100 (adjust the largest) | `33% + 33% + 33%` |
| Ranges | `3-6 mo` with a hyphen | an en dash |
| Same quantity twice | Same unit and precision both times | `$28B` here, `$28.4 billion` there |
- Canvas charts: always `animation: false` (Chart.js) or synchronous layout (D3). Never rely on requestAnimationFrame for the initial render — Playwright screenshots immediately after page load.

---

## Line, area and column charts (SVG, generated)

For values over time or across categories. Never hand-write the path or bar coordinates: the helper below computes them from the data, starts the value axis at zero, and picks round gridline values.

```html
<figure class="xy-chart" data-type="line"
        data-values="12,18,15,24,31,29,38"
        data-labels="Jan,Feb,Mar,Apr,May,Jun,Jul"
        data-prefix="$" data-unit="M"
        aria-label="Monthly revenue, January to July"></figure>
```

`data-type` is `line`, `area` or `column`. `data-prefix` and `data-unit` are optional. `data-height` overrides the height in px.

| Shape | Use | Points |
|---|---|---|
| line | A trend over time | 4-24 |
| area | A trend where the volume matters | 4-24 |
| column | Comparing discrete periods or categories | 3-12 |

```css
.xy-chart { margin: 0; width: 100%; }
.xy-chart svg { display: block; width: 100%; height: auto; overflow: visible; }
.xy-chart .xy-grid { stroke: var(--border); stroke-width: 1; }
.xy-chart .xy-tick,
.xy-chart .xy-label { fill: var(--text-secondary); font: 600 12px var(--font-body); }
.xy-chart .xy-value { fill: var(--text-primary); font: 700 12px var(--font-body); }
.xy-chart .xy-line { fill: none; stroke: var(--accent-1); stroke-width: 3; stroke-linejoin: round; stroke-linecap: round; }
.xy-chart .xy-area { fill: color-mix(in srgb, var(--accent-1) 16%, transparent); }
.xy-chart .xy-bar { fill: var(--accent-1); }
.xy-chart .xy-dot { fill: var(--canvas); stroke: var(--accent-1); stroke-width: 3; }
```

```html
<script>
(function () {
  const NS = 'http://www.w3.org/2000/svg';
  const niceStep = (raw) => {
    const pow = Math.pow(10, Math.floor(Math.log10(raw)));
    const n = raw / pow;
    return (n <= 1 ? 1 : n <= 2 ? 2 : n <= 2.5 ? 2.5 : n <= 5 ? 5 : 10) * pow;
  };
  const trim = (v) => String(Math.round(v * 100) / 100);
  const node = (name, attrs, text) => {
    const el = document.createElementNS(NS, name);
    Object.entries(attrs).forEach(([k, v]) => el.setAttribute(k, v));
    if (text !== undefined) el.textContent = text;
    return el;
  };

  const draw = (fig) => {
    const values = fig.dataset.values.split(',').map(Number);
    const labels = (fig.dataset.labels || '').split(',').map((s) => s.trim());
    const type = fig.dataset.type || 'line';
    const prefix = fig.dataset.prefix || '';
    const unit = fig.dataset.unit || '';
    const show = (v) => prefix + trim(v) + unit;

    const W = Math.max(fig.clientWidth, 320);
    const H = Number(fig.dataset.height) || Math.min(420, Math.max(200, Math.round(W * 0.4)));
    const m = { top: 28, right: 20, bottom: 36, left: 64 };
    const plotW = W - m.left - m.right;
    const plotH = H - m.top - m.bottom;

    const top = Math.max(...values, 0);
    const bottom = Math.min(...values, 0);
    const step = niceStep((top - bottom || 1) / 4);
    const yMax = Math.ceil(top / step) * step || step;
    const yMin = Math.floor(bottom / step) * step;
    const y = (v) => m.top + plotH * (1 - (v - yMin) / (yMax - yMin));
    const n = values.length;
    const band = plotW / n;
    const x = (i) => (type === 'column' ? m.left + band * (i + 0.5)
      : m.left + (n === 1 ? plotW / 2 : (plotW * i) / (n - 1)));

    const svg = node('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img' });
    for (let t = yMin; t <= yMax + step / 2; t += step) {
      svg.append(node('line', { class: 'xy-grid', x1: m.left, x2: W - m.right, y1: y(t), y2: y(t) }));
      svg.append(node('text', { class: 'xy-tick', x: m.left - 12, y: y(t) + 4, 'text-anchor': 'end' }, show(t)));
    }

    if (type === 'column') {
      const barW = Math.min(band * 0.6, 72);
      values.forEach((v, i) => {
        const y0 = y(Math.max(v, 0));
        svg.append(node('rect', { class: 'xy-bar', x: x(i) - barW / 2, y: y0, width: barW,
          height: Math.max(Math.abs(y(v) - y(0)), 1), rx: 2 }));
      });
    } else {
      const points = values.map((v, i) => `${x(i)},${y(v)}`);
      if (type === 'area') {
        svg.append(node('path', { class: 'xy-area',
          d: `M${x(0)},${y(0)} L${points.join(' L')} L${x(n - 1)},${y(0)} Z` }));
      }
      svg.append(node('polyline', { class: 'xy-line', points: points.join(' ') }));
      values.forEach((v, i) => svg.append(node('circle', { class: 'xy-dot', cx: x(i), cy: y(v), r: 4 })));
    }

    const peak = values.indexOf(Math.max(...values));
    const labelAll = n <= (type === 'column' ? 12 : 8);
    values.forEach((v, i) => {
      if (!labelAll && i !== 0 && i !== n - 1 && i !== peak) return;
      const anchor = type === 'column' || n === 1 ? 'middle' : i === 0 ? 'start' : i === n - 1 ? 'end' : 'middle';
      svg.append(node('text', { class: 'xy-value', x: x(i), y: y(Math.max(v, 0)) - 12, 'text-anchor': anchor }, show(v)));
    });

    const every = Math.ceil(n / 12);
    labels.forEach((label, i) => {
      if (!label || i % every !== 0) return;
      const anchor = type === 'column' || n === 1 ? 'middle' : i === 0 ? 'start' : i === n - 1 ? 'end' : 'middle';
      svg.append(node('text', { class: 'xy-label', x: x(i), y: H - 12, 'text-anchor': anchor }, label));
    });

    fig.replaceChildren(svg);
    fig.dataset.canvasReady = 'true';
  };

  const run = () => document.querySelectorAll('.xy-chart').forEach(draw);
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run);
  else run();
})();
</script>
```

One series per chart. To compare two series, place two charts side by side on the same scale rather than overlaying lines.

---

## Pyramid chart

Hierarchical levels by magnitude — apex = smallest/most-exclusive, base = largest/foundation. Use for hierarchies, funnels with named tiers, or layered concepts.

**Always render labels OUTSIDE the bands** on a side rail. Inside-band labels get clipped by the slanted edges and become illegible — especially the apex (a true triangle has no usable inner width).

```html
<div class="pyramid-wrap">
  <div class="pyramid">
    <div class="pyramid-row" style="--w: 30%; --shade: 100%;"></div>
    <div class="pyramid-row" style="--w: 50%; --shade: 75%;"></div>
    <div class="pyramid-row" style="--w: 70%; --shade: 55%;"></div>
    <div class="pyramid-row" style="--w: 90%; --shade: 35%;"></div>
  </div>
  <div class="pyramid-side">
    <div class="pyramid-side-row" style="--shade: 100%;">
      <span class="pyramid-side-name">Founders</span>
      <span class="pyramid-pct">2%</span>
    </div>
    <div class="pyramid-side-row" style="--shade: 75%;">
      <span class="pyramid-side-name">Core team</span>
      <span class="pyramid-pct">8%</span>
    </div>
    <div class="pyramid-side-row" style="--shade: 55%;">
      <span class="pyramid-side-name">Contributors</span>
      <span class="pyramid-pct">20%</span>
    </div>
    <div class="pyramid-side-row" style="--shade: 35%;">
      <span class="pyramid-side-name">Community</span>
      <span class="pyramid-pct">70%</span>
    </div>
  </div>
</div>

<style>
.pyramid-wrap { display: grid; grid-template-columns: 1.2fr 1fr; gap: 32px; align-items: center; }
.pyramid { display: flex; flex-direction: column; align-items: center; gap: 4px; }
.pyramid-row {
  width: var(--w); height: 60px;
  background: color-mix(in srgb, var(--accent-1) var(--shade), var(--canvas));
  clip-path: polygon(12% 0, 88% 0, 100% 100%, 0 100%);
}
.pyramid-row:first-child { clip-path: polygon(50% 0, 100% 100%, 0 100%); }
.pyramid-side { display: flex; flex-direction: column; gap: 8px; }
.pyramid-side-row {
  display: grid; grid-template-columns: 14px 1fr auto; gap: 14px;
  align-items: center; height: 60px;
}
.pyramid-side-row::before {
  content: ""; width: 10px; height: 10px; border-radius: 50%;
  background: color-mix(in srgb, var(--accent-1) var(--shade), var(--canvas));
}
.pyramid-side-name {
  font: 700 16px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--text-primary);
}
.pyramid-pct { font: 400 28px/1 var(--font-display); color: var(--accent-1); }
</style>
```

**Rules:**
- 3-6 tiers. More than 6 reads as a bar chart.
- Shades follow the mono-accent ladder (100 → 75 → 55 → 35 → 22 → 14), apex darkest.
- Apex tier uses a true triangle clip-path; other tiers are trapezoids.
- Side rail uses leader dots matching each band's shade. Aligns row-for-row with bands at equal height.
- Do NOT place labels inside the bands. The clip-path will eat them.

---

## Arrow-flag horizontal bar

Horizontal bar where the right edge terminates in a chevron / flag holding the value. Replaces a separate value column.

Each row has a fixed label column on the left, then a track that **reserves padding-right room for the flag** so it never overflows the container at 100% values.

```html
<div class="aflag-list">
  <div class="aflag-row">
    <span class="aflag-label">Solana</span>
    <div class="aflag-track">
      <div class="aflag-bar" style="--pct: 90%;"><span class="aflag-flag">90%</span></div>
    </div>
  </div>
  <div class="aflag-row">
    <span class="aflag-label">BNB</span>
    <div class="aflag-track">
      <div class="aflag-bar" style="--pct: 72%; --shade: 75%;"><span class="aflag-flag">72%</span></div>
    </div>
  </div>
</div>

<style>
.aflag-list { display: flex; flex-direction: column; gap: 12px; }
.aflag-row { display: grid; grid-template-columns: 110px 1fr; gap: 14px; align-items: center; }
.aflag-label {
  font: 700 13px/1 var(--font-body);
  letter-spacing: 0.05em; text-transform: uppercase;
  color: var(--text-primary);
}
.aflag-track {
  position: relative;
  height: 22px;
  background: var(--elevated);
  border-radius: 4px;
  padding-right: 64px; /* reserves room for the flag */
}
.aflag-bar {
  position: relative;
  height: 100%; width: var(--pct);
  background: color-mix(in srgb, var(--accent-1) var(--shade, 100%), var(--canvas));
  border-radius: 4px 0 0 4px;
}
.aflag-flag {
  position: absolute; top: 50%; left: 100%;
  transform: translate(0, -50%);
  padding: 4px 14px 4px 10px;
  background: var(--accent-1); color: var(--on-accent);
  font: 700 12px/1 var(--font-body); letter-spacing: 0.04em;
  font-variant-numeric: tabular-nums;
  clip-path: polygon(0 0, calc(100% - 8px) 0, 100% 50%, calc(100% - 8px) 100%, 0 100%);
}
</style>
```

**Rules:**
- Flag chevron is always darkest accent (100%); bar shade can vary per row.
- Bar height: 18-24px. Flag height matches bar height.
- One flag per row, anchored to the bar's right edge.
- Track always has `padding-right` ≥ 56px to keep the flag inside the container at 100% bar values.

---

## Wave chart (cyclical multi-line)

Multi-line sine-style chart with peak markers. For cyclical, seasonal, or oscillating data where the *shape* matters more than exact values.

**Keep all peaks ABOVE the baseline** so peak markers and their labels stay inside the viewBox. Use a baseline at y ≈ 75% of viewBox height and route peaks upward.

```html
<!-- viewBox 800×240, baseline y=180, peaks reach y ≈ 50–100 -->
<svg class="wave-chart" viewBox="0 0 800 240" width="100%" preserveAspectRatio="none">
  <!-- back wave (shade 35) -->
  <path d="M 0 180 Q 100 130, 200 180 Q 300 220, 400 180 Q 500 130, 600 180 Q 700 220, 800 180"
        fill="none" stroke="color-mix(in srgb, var(--accent-1) 35%, var(--canvas))" stroke-width="2"/>
  <!-- mid wave (shade 60) -->
  <path d="M 0 180 Q 100 110, 200 180 Q 300 210, 400 180 Q 500 110, 600 180 Q 700 210, 800 180"
        fill="none" stroke="color-mix(in srgb, var(--accent-1) 60%, var(--canvas))" stroke-width="2"/>
  <!-- front wave (accent 100), peaks at x=100/300/500/700 -->
  <path d="M 0 180 Q 100 60, 200 180 Q 300 100, 400 180 Q 500 80, 600 180 Q 700 50, 800 180"
        fill="none" stroke="var(--accent-1)" stroke-width="2.5"/>

  <!-- peak markers + leader lines + labels (all above baseline, inside viewBox) -->
  <g>
    <line x1="100" y1="60" x2="100" y2="38" stroke="var(--accent-1)" stroke-width="1"/>
    <circle cx="100" cy="60" r="6" fill="var(--accent-1)"/>
    <text x="100" y="30" text-anchor="middle"
          font-family="Bebas Neue" font-size="20" fill="var(--text-primary)">30%</text>
  </g>
  <!-- … repeat per peak … -->
</svg>
```

**Rules:**
- 1-3 stacked waves. More than 3 = visual mush.
- Each wave uses a different shade from the mono-accent ladder.
- Peak markers: solid circles in `--accent-1`, leader line up to the value label.
- Label every visible peak. Unlabeled peaks are wasted ink.
- All peaks and labels stay within viewBox bounds — never let labels fall above y=0 or below the viewBox height. If your data has troughs to label, expand the viewBox vertically; do not let them clip.

---

## Rainbow arc chart

Concentric half-arcs of varying length, each terminating in a labeled token. Multi-category radial spread.

**Compute endpoints from sweep angle θ.** Each arc starts at the left horizontal (180°) and sweeps clockwise by its own angle. For an arc of radius `r` centered at `(cx, cy)` starting at `(cx − r, cy)`:

```
endX = cx − r · cos(θ)
endY = cy − r · sin(θ)
```

With `cx=200, cy=240` and sweep angles `180°, 150°, 120°, 90°, 60°` at radii `160, 140, 120, 100, 80`, the endpoints are:

| Arc | r | θ | end |
|---|---|---|---|
| A | 160 | 180° | (360, 240) |
| B | 140 | 150° | (321, 170) |
| C | 120 | 120° | (260, 136) |
| D | 100 | 90°  | (200, 140) |
| E | 80  | 60°  | (160, 171) |

```html
<svg class="rainbow-arc" viewBox="0 0 400 280" width="400" height="280">
  <!-- A: r=160, θ=180° -->
  <path d="M 40 240 A 160 160 0 0 1 360 240" fill="none"
        stroke="var(--accent-1)" stroke-width="14"/>
  <!-- B: r=140, θ=150° -->
  <path d="M 60 240 A 140 140 0 0 1 321 170" fill="none"
        stroke="color-mix(in srgb, var(--accent-1) 75%, var(--canvas))" stroke-width="14"/>
  <!-- C: r=120, θ=120° -->
  <path d="M 80 240 A 120 120 0 0 1 260 136" fill="none"
        stroke="color-mix(in srgb, var(--accent-1) 55%, var(--canvas))" stroke-width="14"/>
  <!-- D: r=100, θ=90° -->
  <path d="M 100 240 A 100 100 0 0 1 200 140" fill="none"
        stroke="color-mix(in srgb, var(--accent-1) 35%, var(--canvas))" stroke-width="14"/>
  <!-- E: r=80, θ=60° -->
  <path d="M 120 240 A 80 80 0 0 1 160 171" fill="none"
        stroke="color-mix(in srgb, var(--accent-1) 22%, var(--canvas))" stroke-width="14"/>

  <!-- terminal tokens at each endpoint, same shade as their arc -->
  <g><circle cx="360" cy="240" r="14" fill="var(--accent-1)"/>
     <text x="360" y="245" text-anchor="middle" font-family="Montserrat"
           font-weight="700" font-size="13" fill="var(--on-accent)">A</text></g>
  <!-- … one per arc, fill matches the arc's stroke shade … -->
</svg>
```

**Rules:**
- 3-7 arcs. Fewer than 3 isn't worth this chart; more than 7 collides.
- Sort longest-to-shortest, outermost-to-innermost (or vice versa — pick one and stick to it).
- Always pair with a legend mapping token letter → category name.
- Mono-accent shade ladder per the parts-of-a-whole rule. Token fill matches its arc's stroke.
- Sweep angles must be ≤ 180° (large-arc-flag stays 0). If you need > 180°, switch to a full ring chart.

---

## Bullet bar (target vs actual)

Horizontal or vertical bar pair where a brighter "actual" fill sits inside a dim "target" track. Optional marker for goal threshold.

```html
<!-- Horizontal -->
<div class="bullet-row">
  <span class="bullet-label">Q1 Revenue</span>
  <div class="bullet-track">
    <div class="bullet-fill" style="width: 78%;"></div>
    <div class="bullet-marker" style="left: 90%;"></div>
  </div>
  <span class="bullet-value">78%</span>
</div>

<style>
.bullet-row { display: grid; grid-template-columns: 140px 1fr 60px; gap: 12px;
              align-items: center; margin-bottom: 10px; }
.bullet-label { font: 700 13px/1 var(--font-body); text-transform: uppercase;
                letter-spacing: 0.05em; color: var(--text-primary); }
.bullet-track { position: relative; height: 16px;
                background: color-mix(in srgb, var(--accent-1) 14%, var(--canvas));
                border-radius: 3px; overflow: hidden; }
.bullet-fill { height: 100%; background: var(--accent-1); border-radius: 3px 0 0 3px; }
.bullet-marker { position: absolute; top: -2px; bottom: -2px; width: 2px;
                 background: var(--text-primary); }
.bullet-value { font: 400 18px/1 var(--font-display); color: var(--accent-1);
                font-variant-numeric: tabular-nums; text-align: right; }
</style>
```

**Vertical variant:** swap `width` for `height` on `.bullet-fill`, rotate the grid into a column. Useful for dashboard panels with 4-8 KPIs in a row (like Image 3, BB).

**Rules:**
- Only two color stops: dim target track + bright actual fill. Never add a third.
- Marker (white tick) is optional and only shows when there's a *specific* goal threshold distinct from "100%".
- Cap at 8 bars per chart. More than 8 → use horizontal bar list.

## File: references/elements/comparison.md

# Comparison — VS Blocks, Feature Tables

For side-by-side comparisons (2 options) or feature matrices (3+ options × N features).

## VS block (2 options, big)

```html
<div class="vs-block">
  <div class="vs-side">
    <h3 class="card-title">Option A</h3>
    <ul class="vs-list">
      <li><i class="ph-bold ph-check"></i>Fast</li>
      <li><i class="ph-bold ph-check"></i>Cheap</li>
      <li class="dim"><i class="ph-bold ph-minus"></i>Centralized</li>
    </ul>
  </div>
  <div class="vs-divider">
    <span class="vs-label">VS</span>
  </div>
  <div class="vs-side">
    <h3 class="card-title">Option B</h3>
    <ul class="vs-list">
      <li><i class="ph-bold ph-check"></i>Decentralized</li>
      <li class="dim"><i class="ph-bold ph-minus"></i>Slower</li>
      <li><i class="ph-bold ph-check"></i>Open</li>
    </ul>
  </div>
</div>

<style>
.vs-block {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: var(--gap-element);
  align-items: stretch;
}
.vs-side {
  padding: 20px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
}
.vs-list { list-style: none; padding: 0; margin: 12px 0 0; display: flex; flex-direction: column; gap: 8px; }
.vs-list li {
  display: flex; align-items: center; gap: 8px;
  font: 400 14px/1.3 var(--font-body);
  color: var(--text-primary);
}
.vs-list li.dim { color: var(--text-muted); }
.vs-list .ph-bold.ph-check { color: var(--positive); }
.vs-list .ph-bold.ph-minus { color: var(--text-muted); }

.vs-divider {
  display: flex; align-items: center; justify-content: center;
  min-width: 48px;
}
.vs-label {
  font: 400 28px/1 var(--font-display);
  letter-spacing: 0.08em;
  color: var(--accent-1);
}
</style>
```

## Feature table (N options × M features)

```html
<table class="feature-table">
  <thead>
    <tr>
      <th></th>
      <th>Relay</th>
      <th>Cleo</th>
      <th>LiquidSwap</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th>Swaps</th>
      <td><i class="ph-bold ph-check-circle"></i></td>
      <td><i class="ph-bold ph-check-circle"></i></td>
      <td><i class="ph-bold ph-check-circle"></i></td>
    </tr>
    <tr>
      <th>Bridging</th>
      <td><i class="ph-bold ph-check-circle"></i></td>
      <td><i class="ph-bold ph-x-circle dim"></i></td>
      <td><i class="ph-bold ph-x-circle dim"></i></td>
    </tr>
    <tr>
      <th>Limit orders</th>
      <td><i class="ph-bold ph-x-circle dim"></i></td>
      <td><i class="ph-bold ph-check-circle"></i></td>
      <td><i class="ph-bold ph-check-circle"></i></td>
    </tr>
  </tbody>
</table>

<style>
.feature-table {
  width: 100%;
  border-collapse: collapse;
  font: 400 13px/1 var(--font-body);
}
.feature-table thead th {
  text-align: left;
  padding: 10px 12px;
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-primary);
  border-bottom: 1px solid color-mix(in srgb, var(--text-primary) 12%, transparent);
}
.feature-table tbody th {
  text-align: left;
  padding: 10px 12px;
  font-weight: 700;
  color: var(--text-secondary);
  text-transform: uppercase;
  font-size: 12px;
  letter-spacing: 0.04em;
}
.feature-table tbody td {
  padding: 10px 12px;
  text-align: center;
}
.feature-table tbody tr:nth-child(odd) {
  background: color-mix(in srgb, var(--text-primary) 3%, transparent);
}
.feature-table .ph-bold.ph-check-circle { color: var(--positive); font-size: 18px; }
.feature-table .ph-bold.ph-x-circle.dim { color: var(--text-muted); font-size: 18px; }
</style>
```

## Side-by-side cards (3–4 options, equal weight)

Use `.grid-3` or `.grid-2` from `layout.md` with individual outlined cards. Each card has:
- Icon or logo at top
- Name
- Short description
- 2–3 key stats

## Rules

- Don't use comparison layouts when a single ranked bar chart would communicate the same thing.
- Use icons (`ph-check-circle`, `ph-x-circle`) not words ("yes", "no") for binary comparisons.
- Feature tables stay at ≤6 rows. More than that, switch to a layout of multiple themed tables.
- The "winner" option (if any) gets the accent-1 border; others get accent-2 or neutral borders.

## File: references/elements/connectors.md

# Connectors — Arrows, Timelines, Flow Paths

Straight arrows default (87% of DNA). Curved only for flows that need it. Timeline spines horizontal by default (88%).

## Straight arrow (inline)

```html
<span class="arrow-h"></span>

<style>
.arrow-h {
  display: inline-block;
  width: 32px;
  height: 10px;
  position: relative;
  color: color-mix(in srgb, var(--accent-1) 60%, transparent);
}
.arrow-h::before {
  content: '';
  position: absolute;
  left: 0; top: 50%;
  width: 100%; height: 1px;
  background: currentColor;
  transform: translateY(-50%);
}
.arrow-h::after {
  content: '';
  position: absolute;
  right: 0; top: 50%;
  border: 5px solid transparent;
  border-left-color: currentColor;
  transform: translateY(-50%);
}
</style>
```

Phosphor alternative for bolder flows: `<i class="ph-bold ph-arrow-right" style="color: var(--accent-1);"></i>`.

## Vertical arrow

Swap `arrow-h` → `arrow-v`, rotate the arrowhead 90°, use it between stacked cards.

## Step connector (for process-flow)

Between numbered steps:

```html
<div class="step">
  <div class="step-num">01</div>
  <div class="step-body">
    <h3 class="card-title">Stake</h3>
    <p class="body">Deposit tokens into the staking contract.</p>
  </div>
</div>
<div class="step-line"></div>
<div class="step">…</div>

<style>
.step {
  display: grid;
  grid-template-columns: 48px 1fr;
  gap: 16px;
  align-items: start;
}
.step-num {
  width: 48px; height: 48px;
  border-radius: 50%;
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-1) 40%, transparent);
  color: var(--accent-1);
  font: 400 22px/48px var(--font-display);
  text-align: center;
  letter-spacing: 0.04em;
}
.step-line {
  width: 1px;
  height: 24px;
  margin-left: 24px;
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 40%, transparent),
    transparent);
}
</style>
```

## Timeline spine (horizontal)

```html
<div class="timeline">
  <div class="timeline-spine"></div>
  <div class="timeline-nodes">
    <div class="tnode"><span class="tdot"></span><span class="tlabel">TGE</span><span class="tdate">Q3 2026</span></div>
    <div class="tnode"><span class="tdot"></span><span class="tlabel">Cliff ends</span><span class="tdate">+6mo</span></div>
    <div class="tnode"><span class="tdot"></span><span class="tlabel">25% unlocked</span><span class="tdate">+12mo</span></div>
    <div class="tnode"><span class="tdot"></span><span class="tlabel">100% unlocked</span><span class="tdate">+24mo</span></div>
  </div>
</div>

<style>
.timeline { position: relative; padding: 12px 0 20px; }
.timeline-spine {
  position: absolute;
  top: 22px; left: 0; right: 0;
  height: 1px;
  background: linear-gradient(90deg,
    transparent,
    color-mix(in srgb, var(--accent-1) 50%, transparent),
    transparent);
}
.timeline-nodes {
  display: flex;
  justify-content: space-between;
  position: relative;
}
.tnode { display: flex; flex-direction: column; align-items: center; gap: 6px; width: 80px; text-align: center; }
.tdot {
  width: 10px; height: 10px;
  border-radius: 50%;
  background: var(--accent-1);
  box-shadow: 0 0 12px color-mix(in srgb, var(--accent-1) 40%, transparent);
  margin-top: 18px;
}
.tlabel {
  font: 700 11px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--text-primary);
}
.tdate {
  font: 400 10px/1 var(--font-body);
  color: var(--text-muted);
}
</style>
```

## Vertical timeline

Swap horizontal spine → vertical, stack nodes. Useful for roadmap layouts (phase 2).

## Curved flow arrow (SVG)

For circular or feedback loops:

```html
<svg width="200" height="120" viewBox="0 0 200 120">
  <path d="M 20 60 Q 100 10 180 60"
        fill="none"
        stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)"
        stroke-width="2"
        marker-end="url(#arrowhead)"/>
  <defs>
    <marker id="arrowhead" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
      <path d="M0,0 L8,4 L0,8 z" fill="color-mix(in srgb, var(--accent-1) 60%, transparent)"/>
    </marker>
  </defs>
</svg>
```

## Arrow labels — always masked

When a label sits **on or near** a connector (arrow, flow path, timeline spine), it must carry an opaque background rect so the stroke doesn't bleed through the text. This is a hard rule in SVG and DOM contexts alike — no exceptions for "short labels" or "thin lines".

### SVG pattern

Render the masking rect first, then the text, inside a `<g>`:

```html
<g class="arrow-label" transform="translate(120, 60)">
  <rect x="-28" y="-10" width="56" height="18" rx="2"
        fill="var(--canvas)"/>
  <text x="0" y="4" text-anchor="middle"
        font-family="Montserrat" font-weight="700" font-size="10"
        letter-spacing="0.05em"
        fill="var(--text-secondary)">
    CLAIMS
  </text>
</g>
```

- `rect` width = text width + 8px horizontal padding (measure via `getBBox()` or estimate).
- `fill="var(--canvas)"` for top-level spines; use `var(--panel)` if the label sits over a panel.
- `rx="2"` keeps the rect square-ish; don't pill the mask — that reads as a badge.

### DOM pattern (inline arrow labels)

```html
<span class="arrow-label">Claims</span>

<style>
.arrow-label {
  position: relative;
  display: inline-block;
  padding: 2px 6px;
  background: var(--canvas);
  color: var(--text-secondary);
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  z-index: 1;
}
</style>
```

Use on labels that overlap a `.step-line`, timeline spine, or flow path.

### When to skip the mask

Only when the label is clearly off the stroke — e.g. a timeline `.tlabel` that sits below the dot with 8+px clearance from the spine. If in doubt, mask it.

## Pixel-locked sections (cross-cell connectors)

Any section that draws arrows, leaders, or overlays that must align to specific cell edges (swimlane handoffs, flowchart edges, anatomical pointers, quadrant axis callouts, annotation leaders into the grid) MUST be laid out pixel-locked, not responsively. **Infographics are posters, not web pages — we do not care about fluid reflow.**

Rules:

- The enclosing section gets a fixed `width` and `height` in px.
- Children inside it use absolute `top/left/width/height` in px on a 4px grid.
- Any overlay SVG uses `viewBox="0 0 <W> <H>"` with `preserveAspectRatio="none"` and explicit `width="<W>" height="<H>"` matching the container 1:1 — so SVG user units map to container pixels directly.
- Arrow endpoints are hand-authored px coordinates that land on cell **edges** (not cell centers, not interiors).
- SVG `<marker refX="<markerWidth>">` so the arrowhead tip sits exactly at the path endpoint.
- Do NOT try to make the grid itself responsive with `1fr` / `minmax` / `aspect-ratio` when connectors are involved — arrow geometry and cell geometry will desync. Fluid reflow is reserved for sections that are purely flow-of-text or unordered card grids with no overlays.

To fit the infographic inside smaller viewports, wrap the whole canvas (or just the pixel-locked section) in a scaler:

```css
.poster-scale-wrap {
  transform-origin: top left;
  /* JS sets transform: scale(min(vw/W, vh/H, 1)) on load + resize */
}
```

Snippets that trigger pixel-lock: `flowchart`, `fishbone`, `swimlane`, `anatomical`, `quadrant`, plus `annotation` leaders pointing into a pixel-locked grid. Bento-box is **not** pixel-locked (fluid grid by design — see `canvases/bento-box.md`); poster canvases host pixel-locked centerpieces inside otherwise-fluid wrapping.

## Fan connector (title → many)

A single source title on one side splays out to N row-targets on the other side via short orthogonal stubs (vertical spine + horizontal arms). Pattern from a "category → sub-items" decomposition.

```html
<div class="fan">
  <div class="fan__source">
    <div class="card-title">Mechanism</div>
  </div>
  <div class="fan__spine"></div>
  <div class="fan__rows">
    <div class="fan__row">
      <div class="fan__arm"></div>
      <div class="fan__target">Acquisition</div>
      <span class="badge-num">01</span>
    </div>
    <div class="fan__row">
      <div class="fan__arm"></div>
      <div class="fan__target">Activation</div>
      <span class="badge-num">02</span>
    </div>
    <div class="fan__row">
      <div class="fan__arm"></div>
      <div class="fan__target">Retention</div>
      <span class="badge-num">03</span>
    </div>
    <div class="fan__row">
      <div class="fan__arm"></div>
      <div class="fan__target">Referral</div>
      <span class="badge-num">04</span>
    </div>
  </div>
</div>

<style>
.fan { display: grid; grid-template-columns: 160px 24px 1fr; gap: 0; align-items: stretch; }
.fan__source {
  display: flex; align-items: center; justify-content: flex-end;
  padding-right: 12px;
}
.fan__spine {
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 60%, transparent),
    var(--accent-1));
  width: 2px;
  justify-self: center;
}
.fan__rows { display: flex; flex-direction: column; gap: 12px; }
.fan__row {
  display: grid; grid-template-columns: 32px 1fr auto; gap: 12px;
  align-items: center;
  height: 48px;
}
.fan__arm {
  height: 2px;
  background: color-mix(in srgb, var(--accent-1) 60%, transparent);
}
.fan__target {
  padding: 0 16px;
  height: 100%;
  display: flex; align-items: center;
  background: var(--elevated);
  border: 1px solid color-mix(in srgb, var(--accent-1) 25%, transparent);
  border-radius: 4px;
  font: 700 14px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
}
</style>
```

**Variants:**
- Spine on the **left** (default, title on left → targets on right).
- Spine on the **right** (title on right → targets on left). Mirror the grid columns.
- With or without numbered badges. Use badges when sequence matters.

**Rules:**
- 3-7 target rows. Below 3 = not a fan, just use arrows. Above 7 = use a grid instead.
- Spine length spans only the rows it connects to — don't extend it past the first or last row.
- Arm length: 24-32px. Consistent across all rows.
- Source title is one phrase, max 3 words.

## Rules

- Connector color is 60% opacity accent OR `var(--text-secondary)`. Never full-opacity accent — it competes with content.
- Never use connectors decoratively. Every arrow must signify a real relationship.
- Straight > curved unless the flow genuinely loops.
- Timeline nodes always labeled. Dots alone are meaningless.
- Arrow/flow labels always carry an opaque masking rect (see "Arrow labels — always masked" above).
- Keep connector stroke widths at 1 or 2px (divisible by 1; the 4px grid applies to spacing, not stroke weight).

## File: references/elements/data-widgets.md

# Data Widgets — KPIs, Counters, Progress

Compact numeric displays.

## Big number

```html
<div class="big-number">
  <div class="big-number-value" data-counter-to="1000000000">1,000,000,000</div>
  <div class="big-number-label">Total supply</div>
</div>

<style>
.big-number { display: flex; flex-direction: column; gap: 4px; }
.big-number-value {
  font: 400 52px/1 var(--font-display);
  letter-spacing: 0.04em;
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}
.big-number-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-muted);
}
</style>
```

## KPI card (boxed)

```html
<div class="kpi-card">
  <div class="kpi-icon"><i class="ph-bold ph-coins"></i></div>
  <div class="kpi-value">1B</div>
  <div class="kpi-label">Total supply</div>
</div>

<style>
.kpi-card {
  padding: 20px;
  background: var(--panel);
  border-radius: var(--radius-card);
  border: 1px solid transparent;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
  display: flex; flex-direction: column; gap: 6px;
}
.kpi-icon {
  color: var(--accent-1);
  font-size: 24px;
}
.kpi-value {
  font: 400 36px/1 var(--font-display);
  letter-spacing: 0.04em;
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
}
.kpi-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-muted);
}
</style>
```

## KPI strip (3–6 cards in a row)

Use `.kpi-strip` from `layout.md` as the wrapper.

## Progress bar (labeled)

```html
<div class="pbar">
  <div class="pbar-header">
    <span class="pbar-label">Vesting unlocked</span>
    <span class="pbar-pct">42%</span>
  </div>
  <div class="pbar-track">
    <div class="pbar-fill" style="--pct: 42;"></div>
  </div>
  <div class="pbar-meta">
    <span>Month 10 of 24</span>
    <span>420M / 1B</span>
  </div>
</div>

<style>
.pbar { display: flex; flex-direction: column; gap: 6px; }
.pbar-header { display: flex; justify-content: space-between; align-items: baseline; }
.pbar-label {
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
}
.pbar-pct {
  font: 400 20px/1 var(--font-display);
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}
.pbar-track {
  height: 10px;
  background: color-mix(in srgb, var(--text-primary) 6%, transparent);
  border-radius: 5px;
  overflow: hidden;
}
.pbar-fill {
  width: calc(var(--pct) * 1%);
  height: 100%;
  background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
}
.pbar-meta {
  display: flex; justify-content: space-between;
  font: 400 11px/1 var(--font-body);
  color: var(--text-muted);
}
</style>
```

## Trend arrow (up / down)

```html
<span class="trend trend-up">
  <i class="ph-bold ph-trend-up"></i> +12.4%
</span>

<style>
.trend {
  display: inline-flex; align-items: center; gap: 4px;
  font: 700 14px/1 var(--font-body);
  font-variant-numeric: tabular-nums;
}
.trend-up { color: var(--positive); }
.trend-down { color: var(--negative); }
</style>
```

## Number counter (animated on scroll)

Include once in the HTML (viewer feature, stripped for PNG):

```html
<script>
(function() {
  const fmt = new Intl.NumberFormat('en-US');
  const animate = (el) => {
    const to = Number(el.dataset.counterTo);
    const dur = 1200;
    const t0 = performance.now();
    const step = (t) => {
      const p = Math.min(1, (t - t0) / dur);
      const eased = 1 - Math.pow(1 - p, 3);
      el.textContent = fmt.format(Math.round(to * eased));
      if (p < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  };
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting && !e.target.dataset.counted) {
        e.target.dataset.counted = '1';
        animate(e.target);
      }
    });
  }, { threshold: 0.3 });
  document.querySelectorAll('[data-counter-to]').forEach(el => io.observe(el));
})();
</script>
```

For PNG export, set `data-counter-to` attributes to final values in the DOM — the exporter forces them to final state before screenshotting.

## Role classes (semantic node tokens)

Reusable classes matching the role table in `references/styles/aizfographics-style.md`. Apply as a second class on any card / node / panel to signal its role. Values are expressed in `color-mix` so they follow the active accent pair.

```css
.role-focal {
  background:
    linear-gradient(
      color-mix(in srgb, var(--accent-1) 10%, var(--panel)),
      color-mix(in srgb, var(--accent-1) 10%, var(--panel))
    ) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 30%, transparent),
      color-mix(in srgb, var(--accent-1) 50%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
}
.role-primary {
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
}
.role-secondary {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--text-muted) 40%, transparent);
  border-radius: var(--radius-card);
}
.role-external {
  background: transparent;
  border: 1px dashed color-mix(in srgb, var(--text-muted) 50%, transparent);
  border-radius: var(--radius-card);
}
.role-optional {
  background: color-mix(in srgb, var(--panel) 60%, transparent);
  border: 1px dashed color-mix(in srgb, var(--accent-1) 30%, transparent);
  border-radius: var(--radius-card);
}
.role-positive {
  background: color-mix(in srgb, var(--positive) 8%, var(--panel));
  border: 1px solid color-mix(in srgb, var(--positive) 40%, transparent);
  border-radius: var(--radius-card);
}
.role-negative {
  background: color-mix(in srgb, var(--negative) 8%, var(--panel));
  border: 1px solid color-mix(in srgb, var(--negative) 40%, transparent);
  border-radius: var(--radius-card);
}
```

Usage rules in the style guide (`aizfographics-style.md` → "Node / card roles") — respect caps (`focal` ≤ 1 per section, ≤ 2 per infographic).

## Hexagonal percentage badge

Self-contained metric tile shaped as a hexagon. Use when a single number needs to feel like a stamp or seal rather than a card.

**Render the hexagon as inline SVG**, not via CSS `clip-path` + `border`. CSS clip-path crops the border on diagonal edges, producing visible slivers / broken outlines. The SVG `<polygon>` renders fill and stroke cleanly.

```html
<div class="hex-badge">
  <svg viewBox="0 0 100 110">
    <!-- Vertices inset by 5 so the 2px stroke sits inside the viewBox -->
    <polygon points="50,5 95,30 95,80 50,105 5,80 5,30"
             fill="color-mix(in srgb, var(--accent-1) 12%, var(--panel))"
             stroke="var(--accent-1)" stroke-width="2"/>
  </svg>
  <span class="hex-badge__value">75%</span>
</div>

<!-- Hollow variant (empty-state, 0%) -->
<div class="hex-badge hex-badge--hollow">
  <svg viewBox="0 0 100 110">
    <polygon points="50,5 95,30 95,80 50,105 5,80 5,30"
             fill="transparent"
             stroke="color-mix(in srgb, var(--accent-1) 45%, transparent)"
             stroke-width="2"/>
  </svg>
  <span class="hex-badge__value">0%</span>
</div>

<style>
.hex-badge {
  position: relative;
  width: 120px; height: 132px;
  display: flex; align-items: center; justify-content: center;
  filter: drop-shadow(0 0 12px color-mix(in srgb, var(--accent-1) 30%, transparent));
}
.hex-badge svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.hex-badge__value {
  position: relative;
  font: 400 36px/1 var(--font-display);
  color: var(--accent-1);
  letter-spacing: 0.04em;
  font-variant-numeric: tabular-nums;
}
.hex-badge--hollow { filter: none; }
.hex-badge--hollow .hex-badge__value { color: var(--text-secondary); }
</style>
```

**Use in a row:** `0% (hollow) → 25% → 75% → 100% (filled)` for milestone progress (see Image 2 reference).

**Rules:**
- One value per hex. Don't stack label + value inside.
- 100-160px wide. Smaller is unreadable; larger fights cards for visual weight.
- Glow only on filled variants. Hollow = no glow.

---

## Progress ring variants

The default progress ring lives above. These are four stylistic variants for when one feels too plain.

### V1: Segmented ring

```html
<svg viewBox="0 0 100 100" width="90" height="90">
  <g stroke="var(--accent-1)" stroke-width="10" fill="none">
    <!-- 8 segments, gap=4deg, each arc ~ 41deg of circumference -->
    <circle cx="50" cy="50" r="42" pathLength="100"
            stroke-dasharray="11 1.5" transform="rotate(-90 50 50)"/>
  </g>
</svg>
```

### V2: Dashed-gap ring

```html
<svg viewBox="0 0 100 100" width="90" height="90">
  <circle cx="50" cy="50" r="42" pathLength="100"
          fill="none" stroke="var(--accent-1)" stroke-width="10"
          stroke-dasharray="3 2" transform="rotate(-90 50 50)"/>
</svg>
```

### V3: Petal ring

```html
<svg viewBox="0 0 100 100" width="90" height="90">
  <circle cx="50" cy="50" r="38" pathLength="100"
          fill="none" stroke="var(--accent-1)" stroke-width="14"
          stroke-dasharray="9 3.5" stroke-linecap="round"
          transform="rotate(-90 50 50)"/>
</svg>
```

### V4: Concentric target

```html
<svg viewBox="0 0 100 100" width="90" height="90">
  <circle cx="50" cy="50" r="42" fill="none" stroke="var(--accent-1)" stroke-width="2"/>
  <circle cx="50" cy="50" r="32" fill="none" stroke="var(--accent-1)" stroke-width="2"/>
  <circle cx="50" cy="50" r="22" fill="none" stroke="var(--accent-1)" stroke-width="2"/>
  <circle cx="50" cy="50" r="12" fill="var(--accent-1)"/>
</svg>
```

**When to pick which:**
- **Segmented** — discrete completion steps (8 of N done).
- **Dashed** — incremental / continuous progress.
- **Petal** — decorative / brand-feel KPIs.
- **Concentric** — "bullseye" goal tracking.

Pick one variant per infographic. Don't mix.

---

## Slider / equalizer KPI

Vertical tracks with a circular numbered token at a height encoding the value. Equalizer-style.

```html
<div class="slider-kpi-row">
  <div class="slider-kpi" style="--val: 30%;">
    <div class="slider-kpi__track"></div>
    <div class="slider-kpi__fill"></div>
    <div class="slider-kpi__handle">01</div>
  </div>
  <div class="slider-kpi" style="--val: 60%;">
    <div class="slider-kpi__track"></div>
    <div class="slider-kpi__fill"></div>
    <div class="slider-kpi__handle">02</div>
  </div>
  <div class="slider-kpi" style="--val: 45%;">
    <div class="slider-kpi__track"></div>
    <div class="slider-kpi__fill"></div>
    <div class="slider-kpi__handle">03</div>
  </div>
  <div class="slider-kpi" style="--val: 80%;">
    <div class="slider-kpi__track"></div>
    <div class="slider-kpi__fill"></div>
    <div class="slider-kpi__handle">04</div>
  </div>
</div>

<style>
.slider-kpi-row { display: flex; gap: 24px; height: 220px; align-items: flex-end; }
.slider-kpi {
  position: relative;
  width: 8px;
  height: 100%;
}
.slider-kpi__track {
  position: absolute; inset: 0;
  background: var(--elevated);
  border-radius: 4px;
}
.slider-kpi__fill {
  position: absolute; left: 0; right: 0; bottom: 0;
  height: var(--val);
  background: var(--accent-1);
  border-radius: 4px;
}
.slider-kpi__handle {
  position: absolute;
  left: 50%;
  bottom: var(--val);
  transform: translate(-50%, 50%);
  width: 32px; height: 32px;
  border-radius: 50%;
  background: var(--accent-1);
  color: var(--on-accent);
  display: flex; align-items: center; justify-content: center;
  font: 700 12px/1 var(--font-body);
  font-variant-numeric: tabular-nums;
  letter-spacing: 0.05em;
  box-shadow: 0 0 10px color-mix(in srgb, var(--accent-1) 40%, transparent);
}
</style>
```

**Rules:**
- 3-6 sliders per row. More than 6 visual noise.
- Handle is always filled accent with token number. Use `01-09` zero-padded.
- Height: 180-240px. Below 180 the spread becomes illegible.

---

## Donut-row KPI list

Vertical list pattern: small donut left, value inside, label + body stacked right. Repeats vertically as a sidebar.

```html
<div class="kpi-list">
  <div class="kpi-list__row">
    <svg class="kpi-list__donut" viewBox="0 0 100 100" width="64" height="64">
      <circle cx="50" cy="50" r="42" fill="none"
              stroke="var(--elevated)" stroke-width="10"/>
      <circle cx="50" cy="50" r="42" fill="none"
              stroke="var(--accent-1)" stroke-width="10"
              stroke-dasharray="158.34 263.89" stroke-linecap="round"
              transform="rotate(-90 50 50)"/>
      <text x="50" y="56" text-anchor="middle"
            font-family="Bebas Neue" font-size="22" fill="var(--text-primary)">60%</text>
    </svg>
    <div class="kpi-list__copy">
      <div class="item-label">Adoption</div>
      <p class="caption">60% of seed users active monthly.</p>
    </div>
  </div>
  <!-- … repeat … -->
</div>

<style>
.kpi-list { display: flex; flex-direction: column; gap: 16px; }
.kpi-list__row { display: flex; gap: 16px; align-items: center; }
.kpi-list__donut { flex-shrink: 0; }
.kpi-list__copy { display: flex; flex-direction: column; gap: 4px; }
</style>
```

**Rules:**
- 3-6 rows. Use this when 4+ percentage-style KPIs share a sidebar.
- Donut size: 56-72px. Fixed across the list — never vary row to row.
- Body copy: ≤ 12 words per row (§6.5 caps).

## Rules

- Numbers right-aligned in columns, tabular-nums always.
- Big numbers use display font (Bebas Neue in default). Not body font.
- Labels above OR below values consistently per section — pick one, stick with it.
- Include units only when needed (%, $, tokens). Never a bare number without context.

## File: references/elements/decorative.md

# Decorative — Backgrounds, Shapes, Borders

Decoration serves structure. Never ornamental for its own sake.

## Gradient border (primary emphasis)

For rounded containers (double-background technique):

```css
.bordered {
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
}
```

Stronger variant (for key callout cards):

```css
.bordered-strong {
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg, var(--accent-1), var(--accent-2)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
}
```

For rectangular (no radius):

```css
.bordered-rect {
  border: 1px solid transparent;
  border-image: linear-gradient(135deg,
    color-mix(in srgb, var(--accent-1) 20%, transparent),
    color-mix(in srgb, var(--accent-1) 40%, transparent)) 1;
}
```

### Forbidden: single-sided thick borders

NO `border-top: 3px solid var(--accent-1)`.
NO `border-left: 4px solid var(--accent-2)`.
NO accent bar along one edge of a card.

Always full-perimeter gradient OR no border.

## Glow effect

Same accent, low opacity. Restraint is critical — more than 2-3 glowing elements per infographic becomes noise.

```css
.glow-subtle {
  box-shadow: 0 0 20px color-mix(in srgb, var(--accent-1) 12%, transparent);
}
.glow-strong {
  box-shadow: 0 0 32px color-mix(in srgb, var(--accent-1) 25%, transparent);
}
.glow-text {
  text-shadow: 0 0 10px color-mix(in srgb, var(--accent-1) 25%, transparent);
}
```

Apply to: hero title (text-glow sparingly), primary KPI card (glow-subtle), chart center text.

Do NOT apply to: body text, section dividers, grid cells, footer.

## Gradient overlay (for background sections)

Same accent, ~5% opacity, fading to transparent. Adds tonal depth without competing with content.

```css
.overlay-top {
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 5%, transparent),
    transparent);
}
.overlay-diagonal {
  background: linear-gradient(135deg,
    color-mix(in srgb, var(--accent-1) 5%, transparent),
    transparent 60%);
}
```

Apply to: hero section wrapper, feature card clusters, content panels.

## Background noise (optional texture)

```css
.canvas-noise::before {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0.04;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2' seed='3'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");
  mix-blend-mode: overlay;
  z-index: 0;
}
```

Wrap canvas content in a higher z-index to sit above the noise.

## Radial vignette

```css
.canvas-vignette {
  background:
    radial-gradient(ellipse at center, transparent 50%, rgba(0,0,0,0.35) 100%),
    var(--canvas);
}
```

Use for cinematic hero emphasis. Optional.

## Geometric accent shapes

Not random — always structural. Use as:

- Angled divider lines between major sections
- Pill badge shapes (see `text.md` `.badge`)
- Rectangular panels with rounded corners (see card patterns)
- Small corner accents on hero sections

Angled divider:

```css
.divider-angle {
  height: 1px;
  background: linear-gradient(90deg,
    transparent,
    color-mix(in srgb, var(--accent-1) 40%, transparent) 20%,
    color-mix(in srgb, var(--accent-1) 40%, transparent) 80%,
    transparent);
  transform: skewY(-2deg);
  transform-origin: left center;
}
```

## Hero backdrop treatment

Combines overlay + geometric shape:

```html
<section class="hero">
  <div class="hero-bg"></div>
  <h1 class="hero-title gradient-text">Your Title</h1>
  …
</section>

<style>
.hero { position: relative; padding: 32px; overflow: hidden; }
.hero-bg {
  position: absolute;
  inset: 0;
  background: linear-gradient(135deg,
    color-mix(in srgb, var(--accent-1) 8%, transparent),
    transparent 60%);
  z-index: 0;
}
.hero > * { position: relative; z-index: 1; }
</style>
```

## Rules

- Every decoration must be removable without breaking comprehension.
- Gradient borders use the accent pair. Glows use `--accent-1` only (never the pair).
- Never stack three decorative effects on one element (border + glow + overlay = too much).
- Noise and vignette are optional. Default is clean solid `--canvas`.

## File: references/elements/icons.md

# Icons — Phosphor + Iconify, Never Emoji

## Hard rule: zero emoji

Not in titles. Not in bullets. Not in buttons. Not in tooltips. If you find yourself reaching for 🎯 📊 🔥 ⚡ 🚀 ✅, use Phosphor instead.

## Primary: Phosphor Icons, Bold weight

Adds via jsDelivr CDN:

```html
<link rel="stylesheet"
  href="https://cdn.jsdelivr.net/npm/@phosphor-icons/web@2.1.2/src/bold/style.css">
```

Usage:

```html
<i class="ph-bold ph-chart-pie"></i>
<i class="ph-bold ph-lightning"></i>
<i class="ph-bold ph-users-three"></i>
<i class="ph-bold ph-coins"></i>
```

1,000+ icons, 6 weights (thin/light/regular/bold/fill/duotone). Bold is default for aizfographics-style.

## Secondary: Iconify API

For crypto tokens, chain icons, and anything Phosphor lacks. No library install — SVG served on demand:

```html
<!-- inline image -->
<img src="https://api.iconify.design/cryptocurrency/eth.svg?color=%23F3A950&height=24"
     alt="Ethereum" style="vertical-align: -0.2em;">

<!-- via lucide set through iconify -->
<img src="https://api.iconify.design/lucide/wallet.svg?color=%23E6E6E6&height=20"
     alt="Wallet">
```

Available sets include `cryptocurrency`, `cryptocurrency-color`, `lucide`, `tabler`, `simple-icons` (brand logos).

## Sizing

| Context | Size |
|---------|------|
| Inline with text | 16–20px |
| Card / badge | 24–32px |
| Hero section feature | 40–48px |
| Decorative accent | 64–96px |

`vertical-align: -0.15em` for inline icons to sit on text baseline.

## Color

Always `currentColor` or an explicit CSS variable. Never hard-coded hex in the icon tag unless using Iconify with an encoded color param.

```html
<i class="ph-bold ph-rocket-launch" style="color: var(--accent-1); font-size: 24px;"></i>
```

## Weight selection by style

| Style | Phosphor weight |
|-------|----------------|
| aizfographics-style | bold |
| clean-minimal | regular |
| blueprint (phase 2) | regular |
| hand-drawn (phase 2) | duotone |
| cyberpunk (phase 2) | fill |

## Hard rule: never wrap icons in bg or borders

Icons render as glyphs, not as buttons. **No background fill, no border, no chip, no circular badge wrapper around any icon — anywhere.** Not on hero feature icons, not on inline-with-text icons, not on KPI card icons, not on legend swatches, not on toolbar icons, not on social-link icons. The icon is the mark; it sits directly on the panel/canvas.

Forbidden:

```html
<!-- WRONG: badge wrapper -->
<span class="icon-badge"><i class="ph-bold ph-coins"></i></span>

<!-- WRONG: bordered tile -->
<div style="border: 1px solid var(--accent-1); padding: 8px;">
  <i class="ph-bold ph-rocket-launch"></i>
</div>

<!-- WRONG: circular bg -->
<i class="ph-bold ph-users-three"
   style="background: var(--panel); border-radius: 50%; padding: 8px;"></i>
```

Correct:

```html
<i class="ph-bold ph-coins" style="color: var(--accent-1); font-size: 32px;"></i>
```

If an icon needs more visual weight, increase its size or change its color — never give it a container. The `--panel` of the card it sits inside is its container.

Exception: a card / KPI tile that *happens to contain* an icon plus text is not an icon wrapper — the icon is one child of a card, not a wrapped icon. The rule forbids wrapping the icon itself in its own dedicated bg/border element.

## Consistency rules

- All icons in a row or grid must be from the same library and same weight.
- Never mix Phosphor + emoji. Never mix thin + bold in the same infographic.
- For domain-specific icons (token logos, chain icons): Iconify's `cryptocurrency` set first. Fall back to user-provided image URL.

## Common Phosphor picks

| Concept | Icon |
|---------|------|
| Percentage / allocation | `ph-chart-pie`, `ph-chart-donut` |
| Time / vesting | `ph-clock`, `ph-calendar`, `ph-hourglass` |
| Lock / vesting cliff | `ph-lock-simple`, `ph-lock-key` |
| Growth / trend | `ph-trend-up`, `ph-arrow-up-right` |
| Community | `ph-users-three`, `ph-chats-circle` |
| Tech / protocol | `ph-cube`, `ph-tree-structure`, `ph-code` |
| Money / tokens | `ph-coins`, `ph-currency-circle-dollar`, `ph-wallet` |
| Warning / note | `ph-warning`, `ph-info` |
| Check / success | `ph-check-circle`, `ph-seal-check` |
| Fire / hot | `ph-flame` (not 🔥) |

## File: references/elements/layout.md

# Layout — Grid, Containers, Sections

Structural atoms. CSS Grid + Flexbox. Works with any style.

## Canvas wrapper

Every infographic lives inside `.infographic-canvas`:

```html
<div class="infographic-canvas">
  <section class="hero">…</section>
  <section class="body-section">…</section>
  …
  <footer class="footer">…</footer>
</div>
```

```css
.infographic-canvas {
  width: 100%;
  max-width: 1920px;        /* the chosen width preset; never set height or aspect-ratio */
  margin: 0 auto;
  padding: var(--pad-container);
  background: var(--canvas);
  color: var(--text-primary);
  font-family: var(--font-body);
  display: flex;
  flex-direction: column;
  gap: var(--gap-section);
  box-sizing: border-box;
}
```

Width presets only. Height always follows content (SKILL.md §6 Canvas sizing):

```css
.infographic-canvas.w-1920 { max-width: 1920px; }
.infographic-canvas.w-1280 { max-width: 1280px; }
.infographic-canvas.w-1080 { max-width: 1080px; }
```

## Section containers

```css
.section {
  display: flex;
  flex-direction: column;
  gap: var(--gap-element);
}

.section-header {
  display: flex;
  align-items: baseline;
  justify-content: space-between;
  gap: var(--gap-element);
  padding-bottom: 8px;
  border-bottom: 1px solid color-mix(in srgb, var(--text-primary) 8%, transparent);
}
```

## Grid recipes

### 1-column (stacked)

```css
.grid-1 { display: grid; grid-template-columns: 1fr; gap: var(--gap-card); }
```

### 2-column (equal)

```css
.grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: var(--gap-card);
}
```

### 2-column (asymmetric 60/40 or 66/33)

```css
.grid-2-asym { display: grid; grid-template-columns: 2fr 1fr; gap: var(--gap-element); }
.grid-2-wide { display: grid; grid-template-columns: 3fr 2fr; gap: var(--gap-element); }
```

### 3-column

```css
.grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: var(--gap-card); }
```

### Auto-fit (responsive density)

```css
.grid-auto {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: var(--gap-card);
}
```

### Hero with sidebar

```css
.hero-with-side {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: var(--gap-element);
  align-items: center;
}
```

## KPI strip (3–6 equal cells)

```css
.kpi-strip {
  display: grid;
  grid-template-columns: repeat(var(--kpi-count, 4), 1fr);
  gap: var(--gap-card);
}
```

Set `--kpi-count` inline: `style="--kpi-count: 3"`.

## Section dividers

Solid thin line (solid-line is 90% of DNA):

```css
.divider {
  height: 1px;
  background: color-mix(in srgb, var(--text-primary) 8%, transparent);
  margin: 0;
}
```

Accent-tinted:
```css
.divider-accent {
  height: 1px;
  background: linear-gradient(90deg,
    transparent,
    color-mix(in srgb, var(--accent-1) 40%, transparent),
    transparent);
}
```

## Legend strip

A horizontal row of colored/dashed swatches + labels that explains a color encoding, node-role mapping, or chart series. Always placed at the **bottom** of the section it belongs to — separated by a hairline divider, never floating inside the visualization, never above the content.

### Pattern

```html
<section class="section">
  <h2 class="section-title">Protocol flow</h2>
  <!-- …visualization… -->

  <div class="legend-strip">
    <span class="legend-item">
      <span class="legend-swatch swatch-focal"></span>
      <span class="legend-label">Focal path</span>
    </span>
    <span class="legend-item">
      <span class="legend-swatch swatch-primary"></span>
      <span class="legend-label">Primary nodes</span>
    </span>
    <span class="legend-item">
      <span class="legend-swatch swatch-external"></span>
      <span class="legend-label">External / upstream</span>
    </span>
    <span class="legend-item">
      <span class="legend-swatch swatch-optional"></span>
      <span class="legend-label">Optional</span>
    </span>
  </div>
</section>

<style>
.legend-strip {
  display: flex;
  flex-wrap: wrap;
  gap: 16px 24px;
  padding-top: 12px;
  margin-top: 12px;
  border-top: 1px solid color-mix(in srgb, var(--text-muted) 30%, transparent);
}
.legend-item {
  display: inline-flex;
  align-items: center;
  gap: 8px;
}
.legend-swatch {
  width: 16px; height: 12px;
  border-radius: 2px;
  display: inline-block;
}
.legend-label {
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-secondary);
}

/* Swatches mirror the role classes in data-widgets.md */
.swatch-focal {
  background:
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 30%, transparent),
      color-mix(in srgb, var(--accent-1) 50%, transparent));
  border: 1px solid color-mix(in srgb, var(--accent-1) 50%, transparent);
}
.swatch-primary {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-1) 40%, transparent);
}
.swatch-secondary {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--text-muted) 40%, transparent);
}
.swatch-external {
  background: transparent;
  border: 1px dashed color-mix(in srgb, var(--text-muted) 60%, transparent);
}
.swatch-optional {
  background: color-mix(in srgb, var(--panel) 60%, transparent);
  border: 1px dashed color-mix(in srgb, var(--accent-1) 40%, transparent);
}
.swatch-positive {
  background: color-mix(in srgb, var(--positive) 12%, var(--panel));
  border: 1px solid color-mix(in srgb, var(--positive) 50%, transparent);
}
.swatch-negative {
  background: color-mix(in srgb, var(--negative) 12%, var(--panel));
  border: 1px solid color-mix(in srgb, var(--negative) 50%, transparent);
}
</style>
```

### Rules

- **Bottom only.** Never at the top of a section. Legends answer "what did I just see"; they don't prime the viewer.
- **Separated by a hairline divider** using `--text-muted` at 30% — never an accent-colored divider (that competes).
- **Only render when needed.** If every color is self-explanatory (e.g. the only accent is the hero title), no legend. Don't pad sections with a legend for its own sake.
- **Label style**: Montserrat 700, 10px, uppercase, `--text-secondary`. Same family used for badges.
- **Swatch shape**: 16 × 12 rectangle with 2px radius. Never circles (circles read as status dots, not swatches) and never full-width pills.
- **Order**: most-important → least-important, matching reading order of the visualization above.

## Right-rail named-entity list

Vertical list of named entities (planets, partners, products, people) where each row is: large name → horizontal rule → body copy → thumbnail/icon on the right. Typically lives in the right column of a wide canvas.

```html
<div class="rail-list">
  <div class="rail-list__row">
    <div class="rail-list__copy">
      <div class="rail-list__name">Mercury</div>
      <div class="rail-list__rule"></div>
      <p class="caption">Smallest planet. Closest to the sun. 88-day orbit.</p>
    </div>
    <div class="rail-list__thumb">
      <i class="ph-bold ph-globe-hemisphere-east"></i>
    </div>
  </div>
  <!-- … repeat per entity … -->
</div>

<style>
.rail-list { display: flex; flex-direction: column; gap: 24px; }
.rail-list__row {
  display: grid;
  grid-template-columns: 1fr 72px;
  gap: 16px;
  align-items: center;
}
.rail-list__copy { display: flex; flex-direction: column; gap: 6px; }
.rail-list__name {
  font: 400 32px/1 var(--font-display);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--text-primary);
}
.rail-list__rule {
  height: 1px;
  width: 60%;
  background: linear-gradient(90deg, var(--accent-1), transparent);
}
.rail-list__thumb {
  width: 72px; height: 72px;
  display: flex; align-items: center; justify-content: center;
  background: var(--elevated);
  border-radius: 50%;
  border: 1px solid color-mix(in srgb, var(--accent-1) 30%, transparent);
}
.rail-list__thumb i { font-size: 36px; color: var(--accent-1); }
.rail-list__thumb img { width: 56px; height: 56px; border-radius: 50%; }
</style>
```

**When to use:**
- 4-10 named entities that share the same content shape (name + short blurb).
- Wide canvas where the right column has spare vertical room.
- Companion to a main visual on the left (orbital diagram, map, dashboard).

**Thumbnail options:** Phosphor icon, brand logo `<img>`, or placeholder circle. Always circular thumb, always same size across the list.

**Rules:**
- Name caps at 1 word (or 2 short). Names longer than ~10 chars break the rail aesthetic — use a regular card grid instead.
- Body copy ≤ 12 words per row (§6.5).
- Horizontal rule fades to transparent — don't make it solid edge-to-edge.
- All rows identical height. No "featured" rows.

## Rules

- Never use absolute positioning for core layout. Use grid/flex.
- Every section is a flex column with `gap: var(--gap-element)`.
- Don't nest more than 3 levels of grid. Flatten with utility classes instead.
- For asymmetric balance, prefer 2-col asymmetric over 3-col symmetric.
- When a section uses color-coded nodes/roles, place a legend strip at its bottom (see "Legend strip" above).

## File: references/elements/maps.md

# Maps — Placeholder for Detailed Maps

Pins on a region, a simple choropleth and flag grids are covered by `references/snippets/geographic.md`. Use that first. This file is only for the case it cannot handle: a detailed, accurate map outline that the skill does not draw.

## When you need a real map

If the user needs an accurate country or world outline that `geographic.md` cannot provide, say:

> I don't draw accurate map outlines. I can produce a styled placeholder for you to swap in your own SVG map, or I can build the infographic around a different visual (bar chart of regions, grid of flags, etc.). Which do you prefer?

## Placeholder pattern

```html
<div class="map-placeholder">
  <div class="map-placeholder-inner">
    <i class="ph-bold ph-globe" style="font-size: 48px;"></i>
    <p class="caption">Insert world map SVG here</p>
    <p class="caption">Source suggestion: simplemaps.com/resources, naturalearthdata.com</p>
  </div>
</div>

<style>
.map-placeholder {
  aspect-ratio: 2 / 1;
  background: var(--panel);
  border: 1px dashed color-mix(in srgb, var(--text-primary) 20%, transparent);
  border-radius: var(--radius-card);
  display: flex;
  align-items: center;
  justify-content: center;
}
.map-placeholder-inner {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 8px;
  color: var(--text-muted);
  text-align: center;
}
</style>
```

## Regional breakdown (non-map alternative)

When map-like data can be communicated without cartography:

```html
<div class="region-grid">
  <div class="region-card">
    <div class="region-flag"><img src="..." alt="USA"></div>
    <div class="region-name">North America</div>
    <div class="region-value">42%</div>
  </div>
  <!-- repeat -->
</div>
```

Style this as a `grid-auto` with icon + metric pairs — essentially a `data-widgets` row with flag images. Often communicates the same thing as a choropleth without the SVG complexity.

## Rules

- Never fabricate a map SVG. Always use a known open-data source or a placeholder.
- If the user has a specific region focus (Asia, EU, etc.), suggest a grid of country cards rather than a map.
- Phase 2 will add real SVG world/region maps with styled data binding.

## File: references/elements/progress-bars.md

# Progress Bars

Flat fill bars for data-dense and industrial themes. No Chart.js dependency — pure HTML/CSS.

> **Loading:** Theme-loaded, not snippet-required. Pulled in by the `forge`, `terminal`, and `signal` themes (see SKILL.md §"New element conditional loads") as the stylistic substitute for Chart.js bar charts. Default themes use `charts.md` instead. No snippet declares this element as required because the choice between Chart.js bars and flat-fill bars is an aesthetic decision, not a structural one.

## Variant 1: flat-bar (forge / terminal default)

Zero border-radius. Hard rectangle fill. No gradients on the fill track.

```html
<div class="pbar-flat">
  <div class="pbar-flat-header">
    <span class="pbar-flat-label">YIELD</span>
    <span class="pbar-flat-pct">68%</span>
  </div>
  <div class="pbar-flat-track">
    <div class="pbar-flat-fill" style="--pct: 68;"></div>
  </div>
</div>

<style>
.pbar-flat { display: flex; flex-direction: column; gap: 4px; }
.pbar-flat-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.pbar-flat-label {
  font: 700 10px/1 monospace;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-secondary);
}
.pbar-flat-pct {
  font: 700 12px/1 monospace;
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}
.pbar-flat-track {
  height: 8px;                                 /* compact: 8px | standard: 12px | hero: 20px */
  background: color-mix(in srgb, var(--text-primary) 8%, transparent);
  border-radius: 0;                            /* hard edge — no radius */
  overflow: hidden;
}
.pbar-flat-fill {
  width: calc(var(--pct) * 1%);
  height: 100%;
  background: var(--accent-1);                 /* flat color, no gradient */
  border-radius: 0;
}
</style>
```

## Variant 2: rounded-bar (default / glasspaper)

4px radius. Accent gradient fill. Used when the theme allows soft edges.

```html
<div class="pbar-rounded">
  <div class="pbar-header">
    <span class="pbar-label">Vesting unlocked</span>
    <span class="pbar-pct">42%</span>
  </div>
  <div class="pbar-track-r">
    <div class="pbar-fill-r" style="--pct: 42;"></div>
  </div>
  <div class="pbar-meta">
    <span>Month 10 of 24</span>
    <span>420M / 1B</span>
  </div>
</div>

<style>
.pbar-rounded { display: flex; flex-direction: column; gap: 6px; }
.pbar-header {
  display: flex;
  justify-content: space-between;
  align-items: baseline;
}
.pbar-label {
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-secondary);
}
.pbar-pct {
  font: 400 20px/1 var(--font-display);
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}
.pbar-track-r {
  height: 10px;
  background: color-mix(in srgb, var(--text-primary) 6%, transparent);
  border-radius: 5px;
  overflow: hidden;
}
.pbar-fill-r {
  width: calc(var(--pct) * 1%);
  height: 100%;
  background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
  border-radius: 5px;
}
.pbar-meta {
  display: flex;
  justify-content: space-between;
  font: 400 11px/1 var(--font-body);
  color: var(--text-muted);
}
</style>
```

## Variant 3: segmented-bar

Divided into N equal cells. Filled cells determined by value. Used for discrete progress (steps, stages, token unlock schedule).

```html
<div class="pbar-seg" style="--segs: 10; --filled: 7;">
  <!-- JS fills the cells, but HTML-only fallback uses CSS counters -->
</div>

<script>
(function() {
  document.querySelectorAll('.pbar-seg').forEach(function(el) {
    var segs = parseInt(el.style.getPropertyValue('--segs')) || 10;
    var filled = parseInt(el.style.getPropertyValue('--filled')) || 0;
    el.innerHTML = Array.from({length: segs}, function(_, i) {
      return '<div class="pbar-seg-cell' + (i < filled ? ' filled' : '') + '"></div>';
    }).join('');
    el.setAttribute('data-canvas-ready', 'true');
  });
})();
</script>

<style>
.pbar-seg {
  display: flex;
  gap: 2px;
  height: 12px;
}
.pbar-seg-cell {
  flex: 1;
  border-radius: 0;
  background: color-mix(in srgb, var(--text-primary) 8%, transparent);
}
.pbar-seg-cell.filled {
  background: var(--accent-1);
}
</style>
```

## Variant 4: ascii-bar (terminal theme only)

Pure text. No DOM elements for the fill. Renders correctly in monospace contexts.

```html
<div class="pbar-ascii">
  <span class="pbar-ascii-label">YIELD</span>
  <span class="pbar-ascii-bar" data-pct="68"><!-- filled by JS --></span>
  <span class="pbar-ascii-pct">68%</span>
</div>

<script>
(function() {
  document.querySelectorAll('.pbar-ascii-bar[data-pct]').forEach(function(el) {
    var pct = parseInt(el.dataset.pct) || 0;
    var total = 20;
    var filled = Math.round(pct / 100 * total);
    el.textContent = '[' + '█'.repeat(filled) + '░'.repeat(total - filled) + ']';
    el.closest('.pbar-ascii').setAttribute('data-canvas-ready', 'true');
  });
})();
</script>

<style>
.pbar-ascii {
  display: flex;
  align-items: center;
  gap: 8px;
  font: 400 12px/1 monospace;
  color: var(--text-primary);
}
.pbar-ascii-label {
  color: var(--text-secondary);
  letter-spacing: 0.06em;
  min-width: 60px;
}
.pbar-ascii-bar {
  color: var(--accent-1);
  letter-spacing: -0.02em;
}
.pbar-ascii-pct {
  color: var(--text-muted);
  min-width: 36px;
  text-align: right;
}
</style>
```

## Sizing reference

| Size | Height | Use |
|---|---|---|
| Compact | 8px | Dense data grids, forge batch rows |
| Standard | 12px | Default stat rows |
| Hero | 20px | Single prominent metric |

When bar height is 20px or taller, the percentage label may be overlaid inside the fill:

```css
.pbar-flat-track.hero {
  height: 20px;
  position: relative;
}
.pbar-flat-track.hero .pbar-inline-label {
  position: absolute;
  right: 8px;
  top: 50%;
  transform: translateY(-50%);
  font: 700 11px/1 monospace;
  color: var(--on-accent, #0F1115);
}
```

## Rules

- No gradient fills in terminal or forge themes — solid `var(--accent-1)` only.
- No rounded bar ends in terminal or forge themes — `border-radius: 0` everywhere.
- Always set `data-canvas-ready="true"` after JS rendering (Playwright export requirement).
- Width is always `100%` of the container — never fixed pixel widths.
- Segmented and ascii variants require the inline JS block; include it once per page.

## File: references/elements/sparklines.md

# Sparklines

Inline SVG sparklines for KPI strips and stat-spotlight. No Chart.js or D3 dependency.

## Variant 1: line-sparkline (default)

`<polyline>` path on SVG canvas. No axes, no labels, no grid.

```html
<svg class="sparkline sparkline-line"
     data-values="12,18,14,22,19,28,24,32,27,36"
     data-color="accent"
     width="100" height="32"
     viewBox="0 0 100 32"
     preserveAspectRatio="none">
  <!-- filled by JS -->
</svg>

<script>
(function() {
  function renderSparklines() {
    document.querySelectorAll('.sparkline[data-values]').forEach(function(svg) {
      var raw = svg.dataset.values.split(',').map(Number);
      var w = parseFloat(svg.getAttribute('width')) || 100;
      var h = parseFloat(svg.getAttribute('height')) || 32;
      var pad = 3;
      var min = Math.min.apply(null, raw);
      var max = Math.max.apply(null, raw);
      var range = max - min || 1;
      var xs = raw.map(function(_, i) {
        return pad + (i / (raw.length - 1)) * (w - pad * 2);
      });
      var ys = raw.map(function(v) {
        return pad + (1 - (v - min) / range) * (h - pad * 2);
      });
      var pts = xs.map(function(x, i) { return x + ',' + ys[i]; }).join(' ');

      /* color source */
      var color = svg.dataset.color === 'positive' ? 'var(--positive, #00D018)'
                : svg.dataset.color === 'negative' ? 'var(--negative, #D0002D)'
                : 'var(--accent-1, #F3A950)';

      if (svg.classList.contains('sparkline-line')) {
        var line = document.createElementNS('http://www.w3.org/2000/svg', 'polyline');
        line.setAttribute('points', pts);
        line.setAttribute('fill', 'none');
        line.setAttribute('stroke', color);
        line.setAttribute('stroke-width', '1.5');
        line.setAttribute('stroke-linejoin', 'round');
        line.setAttribute('stroke-linecap', 'round');
        svg.appendChild(line);
      }

      if (svg.classList.contains('sparkline-area')) {
        /* close path to bottom edge for fill */
        var areapts = pts
          + ' ' + xs[xs.length - 1] + ',' + (h - pad)
          + ' ' + xs[0] + ',' + (h - pad);
        var area = document.createElementNS('http://www.w3.org/2000/svg', 'polygon');
        area.setAttribute('points', areapts);
        area.setAttribute('fill', color);
        area.setAttribute('fill-opacity', '0.12');
        area.setAttribute('stroke', 'none');
        svg.appendChild(area);
        /* line on top */
        var topLine = document.createElementNS('http://www.w3.org/2000/svg', 'polyline');
        topLine.setAttribute('points', pts);
        topLine.setAttribute('fill', 'none');
        topLine.setAttribute('stroke', color);
        topLine.setAttribute('stroke-width', '1.5');
        topLine.setAttribute('stroke-linejoin', 'round');
        svg.appendChild(topLine);
      }

      if (svg.classList.contains('sparkline-bar')) {
        var barW = Math.max(2, Math.floor((w - pad * 2) / raw.length) - 1);
        raw.forEach(function(v, i) {
          var barH = Math.max(2, Math.round(((v - min) / range) * (h - pad * 2)));
          var rect = document.createElementNS('http://www.w3.org/2000/svg', 'rect');
          rect.setAttribute('x', String(pad + i * ((w - pad * 2) / raw.length)));
          rect.setAttribute('y', String(h - pad - barH));
          rect.setAttribute('width', String(barW));
          rect.setAttribute('height', String(barH));
          rect.setAttribute('fill', color);
          svg.appendChild(rect);
        });
      }

      svg.setAttribute('data-canvas-ready', 'true');
    });
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', renderSparklines);
  } else {
    renderSparklines();
  }
})();
</script>
```

## Variant 2: area-sparkline

Same as line-sparkline with a semi-transparent fill under the line. Add `.sparkline-area` class.

```html
<svg class="sparkline sparkline-area"
     data-values="12,18,14,22,19,28,24,32"
     data-color="positive"
     width="140" height="40"
     viewBox="0 0 140 40"
     preserveAspectRatio="none">
</svg>
```

## Variant 3: bar-sparkline

Vertical bar columns. Add `.sparkline-bar` class.

```html
<svg class="sparkline sparkline-bar"
     data-values="5,8,6,12,9,14,11,16,13,18"
     data-color="accent"
     width="100" height="32"
     viewBox="0 0 100 32"
     preserveAspectRatio="none">
</svg>
```

## Standard dimensions

| Size | Width | Height | Use |
|---|---|---|---|
| Compact | 100px | 32px | KPI strip inline, stat-spotlight row |
| Standard | 140px | 40px | Standalone KPI card |
| Wide | 200px | 48px | Hero sparkline in stat-spotlight |

## Data binding

Pass comma-separated numbers via `data-values`. The JS normalizes them to the SVG coordinate space. Negative trends use `data-color="negative"`, positive use `data-color="positive"`, neutral use `data-color="accent"` (default).

## Color rules

| Condition | `data-color` | Rendered as |
|---|---|---|
| Positive trend / good metric | `positive` | `--positive` (#00D018) |
| Negative trend / bad metric | `negative` | `--negative` (#D0002D) |
| Neutral / general | `accent` (default) | `--accent-1` |

## Rules

- Never use Chart.js or D3 for sparklines — the inline SVG approach is sufficient and keeps the file self-contained.
- Never add axes, tick marks, or value labels to a sparkline — it ceases to be a sparkline.
- `data-canvas-ready="true"` is set synchronously by the JS render function — required for Playwright export.
- The same `<script>` block handles all three variants. Include it once per page, not once per sparkline.
- `preserveAspectRatio="none"` ensures the sparkline stretches to exactly its declared dimensions regardless of data range.

## File: references/elements/tagged-header.md

# Tagged Header — Banner-tab Strip

A narrow strip with a flag-cut right edge that sits at the top of a card, callout, or section. Functions as a labeled banner — like a paper tab clipped onto a folder.

> **Loading:** Theme/template-loaded, not snippet-required. Pulled in by templates that use category-labeled callouts (e.g., `cheatsheet`, `report`) and by themes that lean editorial. No snippet declares this element as required because it's a decorative labeling treatment, not a content-shape dependency — any snippet card *can* use it, but none *needs* it.

## When to use

- Top of a `callout-card` to label its category ("NOTE", "WARNING", "INSIGHT", "Q3 RESULTS").
- Top of any grid card when category labeling is needed instead of a section header.
- Wrapping a numbered chip + label (e.g., "01 — DISCOVERY").

## HTML / CSS

```html
<div class="tagged-header">
  <span class="tagged-header__label">Key Insight</span>
</div>

<style>
.tagged-header {
  --notch: 12px;
  display: inline-flex;
  align-items: center;
  padding: 8px 28px 8px 14px;
  background: color-mix(in srgb, var(--accent-1) 18%, var(--panel));
  border: 1px solid color-mix(in srgb, var(--accent-1) 35%, transparent);
  border-radius: 4px 0 0 4px;
  /* Right-edge flag cut */
  clip-path: polygon(
    0 0,
    calc(100% - var(--notch)) 0,
    100% 50%,
    calc(100% - var(--notch)) 100%,
    0 100%
  );
}

.tagged-header__label {
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent-1);
}
</style>
```

## Mounted on a card

Sits flush against the card's top-left corner, overlapping slightly:

```html
<div class="card" style="position:relative;padding-top:36px;">
  <div class="tagged-header" style="position:absolute;top:-1px;left:14px;">
    <span class="tagged-header__label">Note</span>
  </div>
  <!-- card body -->
</div>
```

## Variants

| Variant | Background | Border | Label color |
|---|---|---|---|
| Default (accent) | `accent-1 @ 18%` | `accent-1 @ 35%` | `--accent-1` |
| Positive | `positive @ 12%` | `positive @ 40%` | `--positive` |
| Negative | `negative @ 12%` | `negative @ 40%` | `--negative` |
| Muted | `panel` | `text-muted @ 30%` | `--text-secondary` |

## Rules

- Notch width: 10-14px. Smaller doesn't read as a flag; larger looks like a chevron.
- Label: 1-3 words, uppercase, ≤ 14px. Longer text reads as a card title, not a tag.
- Max 1 tagged-header per card (left side only). Don't put one on each edge — it stops being an emphasis device.
- When paired with `callout-card`, the tagged-header acts as the category label and the card body holds the message. Don't repeat the label in the body.

## File: references/elements/text.md

# Text — Typography Atoms

All text atoms. References the style's CSS variables so swapping styles changes everything.

## Atoms

| Atom | Role | Style tokens |
|------|------|--------------|
| `.hero-title` | Single biggest text on the page | display font, 88–120px, uppercase, gradient text |
| `.section-title` | Structural section headers | body font bold, 28–36px, uppercase |
| `.card-title` | Card / block headers | body font bold, 20–26px, uppercase |
| `.item-label` | Row labels, axis labels | body font bold, 15–17px, uppercase |
| `.body` | Paragraph copy | body font regular, 17–20px, sentence case |
| `.caption` | Footnotes, sources | body font regular, 13–15px, sentence case |
| `.badge` | Category / status tag | body font bold, 12–14px, uppercase |
| `.metric-value` | Big numbers | display font, 48–64px, tabular-nums |
| `.metric-label` | Metric sub-labels | body font regular, 14–15px, sentence case |

## HTML / CSS pattern

```html
<h1 class="hero-title gradient-text">Token Economics</h1>
<h2 class="section-title">Distribution</h2>
<h3 class="card-title">Community</h3>
<p class="body">40% of total supply allocated to community rewards over 24 months.</p>
<span class="badge">Vesting</span>
<div class="metric">
  <div class="metric-value">1,000,000,000</div>
  <div class="metric-label">Total supply</div>
</div>
```

```css
.hero-title {
  font: 400 96px/1 var(--font-display);
  letter-spacing: 0.08em;
  text-transform: uppercase;
  margin: 0;
}

.section-title {
  font: 700 32px/1.1 var(--font-body);
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--text-primary);
  margin: 0 0 var(--gap-element);
}

.card-title {
  font: 700 22px/1.2 var(--font-body);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--text-primary);
}

.item-label {
  font: 700 17px/1.2 var(--font-body);
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: var(--text-primary);
}

.body {
  font: 400 18px/1.5 var(--font-body);
  color: var(--text-primary);
}

.caption {
  font: 400 14px/1.4 var(--font-body);
  color: var(--text-muted);
}

.badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
  background: color-mix(in srgb, var(--accent-1) 12%, transparent);
  border: 1px solid color-mix(in srgb, var(--accent-1) 30%, transparent);
  color: var(--accent-1);
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.metric-value {
  font: 400 56px/1 var(--font-display);
  letter-spacing: 0.04em;
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}

.metric-label {
  font: 400 14px/1.3 var(--font-body);
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.05em;
}

.gradient-text {
  background: linear-gradient(30deg, var(--accent-1), var(--accent-2));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  color: transparent;
}
```

## Variations

- **Partial gradient**: wrap one key word in `<span class="gradient-text">`.
- **Caps body**: never. Body stays sentence case regardless of emphasis need — use bold weight instead.
- **Accent body**: for keyword highlights, wrap in `<span style="color: var(--accent-1); font-weight: 700;">`.

## Rules

- Never use three or more distinct sizes within a single section.
- Never mix uppercase and title-case headers in the same infographic.
- Always use tabular-nums for number-heavy columns (`font-variant-numeric: tabular-nums;`).
- Hero title appears exactly once per infographic.

## File: references/export/figma-import.md

# Figma Import (html.to.design)

The canonical path for getting an infographic into Figma as editable layers.

## Tool

`html.to.design` — a Figma plugin that imports HTML/CSS directly into Figma as editable layer trees.

- Install: https://www.figma.com/community/plugin/1159123024924461424/html-to-design
- Free tier covers single-file HTML imports

## Workflow

1. Open Figma, create or open a file.
2. Run the `html.to.design` plugin.
3. Paste the URL of the HTML if hosted, or upload the local `.html` file.
4. The plugin renders the HTML in a headless browser and maps the DOM to Figma layers.
5. You get an editable frame tree: rectangles, text nodes, images, strokes — all native Figma.

## What imports cleanly

- All text (uppercase, weights, colors, letter-spacing)
- Backgrounds, panels, rounded corners
- Inline SVG charts (pass through as SVG frames in Figma, editable)
- Phosphor icons (as text — switch to SVG vectors inside Figma if editing is needed)
- Gradient borders (mapped to stroke gradients or border frames)
- Layout grids (preserved as auto-layout frames when possible)

## What needs manual cleanup

- `backdrop-filter` effects (become flat layers)
- CSS `mix-blend-mode` overlays
- Complex SVG masks
- Very deeply nested flex layouts (may flatten)

## Typical uses

| Need | Path |
|------|------|
| Quick PNG for social | `scripts/export.py` PNG |
| Final tweaks before client delivery | html.to.design → edit in Figma → export Figma's PNG |
| Design system capture (reuse components) | html.to.design → save as Figma components |

## Tips

- Use the creator-tools **Clean Download** button (or `ctCleanDownload()`) to get a stripped HTML without the creator-tools UI before importing.
- Turn off scroll-reveal animations before import (set `.section.visible` on every section in the saved HTML, or let `scripts/export.py` do it when you re-save from the screenshot run).
- If imports consistently break for a specific layout, file the issue — this is signal the HTML is using CSS features the plugin doesn't support.

## File: references/export/png-export.md

# PNG Export

PNG export is server-side only, via Playwright. There is no in-browser PNG button: in-browser rasterizers cannot render the CSS this skill uses (`color-mix`, layered gradient borders, `backdrop-filter`).

## Commands

Always check before you export. Use the full path to this skill's `scripts/` directory.

```bash
python "<skill-base-dir>/scripts/check.py" output/<name>.html
python "<skill-base-dir>/scripts/export.py" output/<name>.html
```

Output: `output/<name>.png`

| Flag | Effect |
|---|---|
| `--scale N` | Device scale factor. Default 2. Use 1 for a quick preview, 3 for print. |
| `--out DIR` | Write the PNG somewhere other than next to the HTML. |
| `--selector CSS` | Capture a different root. Default is `.infographic-canvas`, falling back to `.canvas`. |

## Round-trip after browser edits

1. Edit in the browser (text and accent colors, via the creator toolbar).
2. Click **Save** (or `Ctrl+S`). This writes the cleaned HTML over the source file.
3. Ask for a re-export. Claude runs the two commands above.

## What the exporter does

1. Serves the HTML's folder over a local HTTP server so fonts, icons and relative assets resolve.
2. Opens Chromium at 2x and waits for the network to go idle, for `document.fonts.ready`, and for every `<canvas>` chart to set `data-canvas-ready="true"`.
3. Removes the creator tools and the theme toggle.
4. Freezes motion: transitions off, animations jumped to their end state.
5. Restores every counter to the exact text in the HTML source, so `$28.4B` stays `$28.4B`.
6. Marks every `.section` and `.bento-card` visible and opens every expandable.
7. Resizes the viewport to the canvas and captures that element only.

It prints a warning for any asset that failed to load, any page error, and any chart that never reported ready. Treat those as defects: fix and re-export.

## Dimensions

The PNG is the canvas's rendered size times the scale. A 1920-wide canvas at 2x is 3840 px wide.

## Common issues

| Symptom | Cause | Fix |
|---|---|---|
| `Canvas element not found` | Root has neither `.infographic-canvas` nor `.canvas` | Rename the root or pass `--selector` |
| Fonts render as fallback | CDN blocked or slow; `check.py` reports `font-not-loaded` | Re-run. If it persists, download the fonts next to the HTML and reference them locally |
| Background is transparent | Canvas has no background | The root must set `background: var(--canvas)` |
| Content cut off at the bottom | Root has a fixed height or `overflow: hidden`; `check.py` reports `canvas-clipped` | Remove the fixed height. Height follows content |
| Chart is blank or blurry | Chart never set `data-canvas-ready`, or its canvas ignores `devicePixelRatio` | See `references/elements/charts.md` |

## File: references/infographic-web-based.md

# Browser-Screenshot Fallback

Use only on agent hosts that have a browser tool but no Playwright, so `scripts/export.py` cannot run. It changes how the PNG is captured. It does not change the design: the chosen style file, the SKILL.md §6 universal rules and the copy caps all apply unchanged.

## Pipeline

1. **Gather content** with the host's fetch or browser tool, or from user input.
2. **Write the HTML** exactly as SKILL.md describes: one self-contained file, `.infographic-canvas` root, the chosen style's tokens and fonts.
3. **Render** by navigating the host browser to the file, then take a screenshot with the host's screenshot tool.
4. **Deliver** the PNG the way the host expects (for example `MEDIA:/absolute/path.png` on Telegram-style hosts).

## Without check.py

`scripts/check.py` also needs Playwright, so run the §7.5 gate by eye on the screenshot:

- No emoji, no em or en dashes, no boxed icons, no single-sided accent bars.
- Nothing clipped, overlapping or running off the canvas.
- No text smaller than 11px; muted text readable on its background.
- Numbers agree with each other; parts of a whole sum to 100.

## Pitfalls

- A viewport screenshot captures only what is visible. Prefer 1080w and keep the canvas short, or use a full-page capture if the host offers one.
- Google Fonts needs network access. If the host is offline, say in the delivery note that fallback fonts were used.

## File: references/snippets/anatomical.md

# Anatomical Snippet

"Exploded diagram" style. Central image or schematic with numbered hotspots and a side legend describing each part.

## When to use

- Product feature callouts (dashboard screenshot → labels per panel)
- Mechanism / component breakdown (engine parts, protocol components)
- Character / gear breakdown in gaming content
- Visual specs — "what each part does"

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — needs space for image + legend side panel |
| bento-box | card-wide (`1/-1`) | Compact 3-5 hotspot anatomical |
| editorial | body-column | Inline figure with legend below |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`, `connectors.md` (callout leader lines).

## HTML pattern (image + numbered hotspots + legend)

```html
<div class="anatomy">
  <div class="anatomy-subject">
    <img src="{product_shot}" alt="{product}" class="anatomy-img">
    <div class="hotspot" style="--x: 28%; --y: 22%;">
      <span class="hotspot-num">01</span>
    </div>
    <div class="hotspot" style="--x: 65%; --y: 35%;">
      <span class="hotspot-num">02</span>
    </div>
    <!-- etc -->
  </div>

  <ol class="anatomy-legend">
    <li>
      <span class="num">01</span>
      <div>
        <h4 class="card-title">Primary display</h4>
        <p class="body">Main information panel with real-time updates.</p>
      </div>
    </li>
    <li>
      <span class="num">02</span>
      <div>
        <h4 class="card-title">Control cluster</h4>
        <p class="body">Input controls and primary actions.</p>
      </div>
    </li>
    <!-- repeat -->
  </ol>
</div>

<style>
.anatomy {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 32px; align-items: center;
}
.anatomy-subject {
  position: relative;
  aspect-ratio: 4 / 3;
  background: var(--panel);
  border-radius: var(--radius-card);
  border: 1px solid color-mix(in srgb, var(--accent-1) 20%, transparent);
  overflow: hidden;
}
.anatomy-img { width: 100%; height: 100%; object-fit: contain; }
.hotspot {
  position: absolute;
  left: var(--x); top: var(--y);
  transform: translate(-50%, -50%);
  z-index: 2;
}
.hotspot-num {
  display: flex; align-items: center; justify-content: center;
  width: 28px; height: 28px;
  border-radius: 50%;
  background: var(--accent-1);
  color: var(--on-accent);
  font: 700 12px/1 var(--font-body);
  box-shadow: 0 0 12px color-mix(in srgb, var(--accent-1) 60%, transparent);
}
.anatomy-legend {
  list-style: none; padding: 0; margin: 0;
  display: flex; flex-direction: column; gap: 12px;
}
.anatomy-legend li {
  display: grid;
  grid-template-columns: 36px 1fr;
  gap: 12px; align-items: start;
}
.anatomy-legend .num {
  font: 400 24px/1 var(--font-display);
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
  text-align: center;
}
</style>
```

## Leader-line variant (textbook style)

For a more textbook look, add SVG leader lines from hotspots to labels in the margin (rather than separate side legend). Requires hand-tuning per image — best for static compositions.

## Composition rules

- 3-8 callouts. Fewer feels sparse; more becomes a labeled cloud.
- Numbered hotspots paired with numbered legend. Cleaner than labels next to hotspots.
- Subject image dominates — ~60% of composition width in 2-col layout.
- Hotspots non-overlapping. Reserve visual space.
- Legend: title + one-sentence body per item.

## Anti-patterns

- No strong central visual → without an image, it's just a numbered list.
- Cramming numbered labels onto the image (use margin legend).
- Color-only hotspot semantics — numbers carry the meaning.

## File: references/snippets/callout-grid.md

# Callout Grid Snippet

Icon + headline + body cards arranged in a 2-3 column responsive grid. The most common dark-theme layout primitive for feature highlights, benefit lists, and category breakdowns.

## When to use

- Feature highlights (3-9 items with distinct icons)
- Benefit cards / value propositions
- Category breakdowns where each item warrants a short description
- Ecosystem category panels (when items are equal-weight, no hierarchy)

Do NOT use when items need hierarchy (use `hierarchical`), comparison (use `comparison`), or when there are more than 9 items (split into two grids or use `grid-cards`).

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | card-wide (`1/-1`) | Full-bleed callout grid as a section |
| bento-box | card-span-2 | Half-width grid, 2-col layout |
| editorial | body-column | Full-width body column grid |
| poster | support-card | 2-3 card row in support area |
| dashboard | panel | Fills a panel slot |

## Density cap

3-9 cards. Grid reflows:
- 9 cards → 3-col grid
- 6 cards → 3-col grid
- 4-5 cards → 2-col grid (or 3+2 with last row justified left)
- 3 cards → 3-col grid

## Required elements

`icons.md`, `text.md`, `layout.md`. Optional `callout-card.md` (folded-corner emphasis variant for 1-2 standout cards in the grid), `decorative.md`.

## HTML pattern

```html
<section class="callout-grid">
  <div class="callout-cell">
    <i class="ph-bold ph-lightning" aria-hidden="true"></i>
    <h3 class="callout-title">Fast Finality</h3>
    <p class="callout-body">Transactions confirm in under 400ms using optimistic rollup sequencing.</p>
  </div>
  <div class="callout-cell">
    <i class="ph-bold ph-lock-key" aria-hidden="true"></i>
    <h3 class="callout-title">Native Security</h3>
    <p class="callout-body">ZK proofs verify state transitions without trusting the sequencer.</p>
  </div>
  <div class="callout-cell">
    <i class="ph-bold ph-tree-structure" aria-hidden="true"></i>
    <h3 class="callout-title">Modular Stack</h3>
    <p class="callout-body">Swap DA layers, execution environments, and settlement chains independently.</p>
  </div>
  <!-- repeat .callout-cell up to 9 total -->
</section>

<style>
.callout-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: var(--gap-card, 12px);
}

.callout-cell {
  padding: 20px;
  background: var(--panel);
  border-radius: var(--radius-card, 10px);
  border: 1px solid transparent;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 15%, transparent),
      color-mix(in srgb, var(--accent-1) 30%, transparent)) border-box;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.callout-cell i,
.callout-cell .ph {
  font-size: 28px;
  color: var(--accent-1);
  line-height: 1;
}

.callout-title {
  margin: 0;
  font: 700 15px/1.2 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-primary);
}

.callout-body {
  margin: 0;
  font: 400 13px/1.5 var(--font-body);
  color: var(--text-secondary);
}
</style>
```

## Forcing column count

When `auto-fit` reflow doesn't match content (e.g., 6 cards but want exactly 2 cols):

```css
/* 2-column forced */
.callout-grid.cols-2 {
  grid-template-columns: repeat(2, 1fr);
}
/* 3-column forced */
.callout-grid.cols-3 {
  grid-template-columns: repeat(3, 1fr);
}
```

## Theme adaptations

### Terminal theme

Remove card border and background radius. Use box-drawing instead of icons.

```css
/* terminal override */
.callout-grid { gap: 0; border: 1px solid #30363D; }
.callout-cell {
  background: #161B22;
  border: none;
  border-bottom: 1px solid #30363D;
  border-radius: 0;
  padding: 16px;
}
.callout-cell:last-child { border-bottom: none; }
.callout-cell i { display: none; } /* no icons in terminal */
.callout-title { font-family: monospace; color: #3FB950; }
.callout-body  { font-family: monospace; color: #8B949E; }
```

### Forge theme

Hard rectangles, compressed padding, no icon.

```css
.callout-cell {
  border-radius: 0;
  padding: 12px;
  border: 1px solid #2A1800;
  background: #150D05;
}
.callout-title { color: #F0A050; font-family: monospace; }
.callout-body  { color: #6B4A20; font-family: monospace; font-size: 11px; }
```

### Glasspaper theme

Semi-transparent card fill, no hard border.

```css
.callout-cell {
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 7px;
  background: rgba(255,255,255,0.06);
}
.callout-title { color: #C9B8F0; }
.callout-body  { color: #8AB4D4; }
```

## Composition rules

- One icon per card. The icon must be Phosphor Bold — no emoji, no custom SVG icons.
- Never give the icon a background circle, border, or container tile (see `icons.md` icon rule).
- Headline is 2-5 words, uppercase. Body is 1-2 sentences, sentence case.
- All cards in the grid are equal-weight — no focal card in a callout grid. For hierarchy, use a different snippet.

## Anti-patterns

- More than 9 cards in one grid — split into two sections or switch to `grid-cards`
- Icon badge or circular icon container — icons render directly on the card surface
- Emoji as icons
- Long body copy (>3 sentences per card) — truncate or use a different layout
- Mixed card heights due to unequal copy — use `align-items: start` on grid, not `stretch`, if heights vary dramatically

## File: references/snippets/circular-flow.md

# Circular Flow Snippet

Cyclical process where output feeds back into input. The "flywheel" — endless loop, no starting point, each step amplifies the next.

## When to use

- Token flywheels (emissions → rewards → activity → demand → emissions)
- Protocol feedback loops
- Economic cycles
- Community growth loops
- Engagement / habit loops

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — rings need symmetric square space |
| bento-box | card-tall (square) | Compact 4-node flywheel |
| editorial | body-column | Inline radial figure |

## Required elements

`connectors.md` (curved arrows), `text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md`.

## HTML pattern (absolute-positioned nodes on a ring)

```html
<div class="cflow">
  <div class="cflow-ring">
    <svg viewBox="0 0 400 400" class="cflow-arrows">
      <defs>
        <marker id="cfarrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
          <path d="M0,0 L8,4 L0,8 z" fill="color-mix(in srgb, var(--accent-1) 60%, transparent)"/>
        </marker>
      </defs>
      <path d="M 260 80 A 140 140 0 0 1 320 200"
            stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)"
            stroke-width="2" fill="none" marker-end="url(#cfarrow)"/>
      <!-- 3 more arcs between nodes -->
    </svg>

    <div class="cnode" style="--x: 50%; --y: 10%;">
      <i class="ph-bold ph-coins"></i>
      <div class="cnode-title">Emissions</div>
    </div>
    <div class="cnode" style="--x: 90%; --y: 50%;">
      <i class="ph-bold ph-gift"></i>
      <div class="cnode-title">Rewards</div>
    </div>
    <div class="cnode" style="--x: 50%; --y: 90%;">
      <i class="ph-bold ph-lightning"></i>
      <div class="cnode-title">Activity</div>
    </div>
    <div class="cnode" style="--x: 10%; --y: 50%;">
      <i class="ph-bold ph-trend-up"></i>
      <div class="cnode-title">Demand</div>
    </div>

    <div class="cflow-center">
      <div class="cflow-center-label">Flywheel</div>
      <div class="cflow-center-sub">$TOKEN</div>
    </div>
  </div>
</div>

<style>
.cflow { display: flex; justify-content: center; }
.cflow-ring {
  position: relative;
  width: 100%; max-width: 520px;
  aspect-ratio: 1 / 1;
}
.cflow-arrows { position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; }
.cnode {
  position: absolute;
  left: var(--x); top: var(--y);
  transform: translate(-50%, -50%);
  padding: 12px 18px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 30%, transparent),
      color-mix(in srgb, var(--accent-1) 50%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; align-items: center; gap: 4px;
  min-width: 120px; z-index: 1;
}
.cnode i { color: var(--accent-1); font-size: 22px; }
.cnode-title {
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.04em;
  text-align: center;
}
.cflow-center {
  position: absolute;
  left: 50%; top: 50%;
  transform: translate(-50%, -50%);
  text-align: center;
}
.cflow-center-label {
  font: 400 28px/1 var(--font-display);
  letter-spacing: 0.06em;
  color: var(--accent-1);
  text-shadow: 0 0 16px color-mix(in srgb, var(--accent-1) 30%, transparent);
}
.cflow-center-sub {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.1em;
  color: var(--text-muted);
  margin-top: 4px;
}
</style>
```

## Node count

| Nodes | Pattern |
|---|---|
| 3 | Triangle — simple cycle |
| 4 | Standard — 12/3/6/9 o'clock |
| 5-6 | Rich cycle, evenly distributed |
| 7+ | Loop metaphor breaks; use `process-flow` |

### Positions for any node count

Nodes sit on a ring of radius 38% around the center, starting at 12 o'clock and going clockwise. For node `i` of `N`:

`angle = -90 + i * 360 / N` (degrees), `left = 50 + 38 * cos(angle)` %, `top = 50 + 38 * sin(angle)` %

| N | left / top for each node, in order |
|---|---|
| 3 | 50/12, 82.9/69, 17.1/69 |
| 4 | 50/12, 88/50, 50/88, 12/50 |
| 5 | 50/12, 86.1/38.3, 72.3/80.7, 27.7/80.7, 13.9/38.3 |
| 6 | 50/12, 82.9/31, 82.9/69, 50/88, 17.1/69, 17.1/31 |

Each node is centered on its point with `transform: translate(-50%, -50%)`. Connecting arcs use the same angles in the SVG's own coordinates, so compute them with the same formula; never copy the 4-node paths for another count. Keep node width under 22% of the container so side nodes stay inside it.

## Composition rules

- All arrows go the same direction (clockwise OR counter-clockwise). Mixed = destroys cycle reading.
- Central element optional but powerful: the token/product/user that benefits.
- Short labels (1-2 words per node).
- No start/end marker — cycle is cyclical.
- Square aspect.

## Anti-patterns

- One-way processes → use `process-flow`.
- Breaking the cycle (step 3 sometimes doesn't lead to step 4) — not a flywheel.
- Long text inside ring center — keep it short, ring is the message.

## File: references/snippets/comparison.md

# Comparison Snippet

Side-by-side comparison of 2-4 options. VS block for 2 options; feature table for 3-4.

## When to use

- Protocol A vs B (wallets, DEXes, L1s)
- Plan comparison (free vs pro vs enterprise)
- Before / after state
- Multi-option feature matrix

## Slot fit

| Canvas | Slot | Variant | Notes |
|---|---|---|---|
| bento-box | card-wide (`1/-1`) | VS block (2 opts) | Full-bleed VS the section's headline |
| bento-box | card-wide | feature table | 3-4 options, condensed rows |
| editorial | body-column | feature table | Inline figure |
| dashboard | panel-large (w-12) | feature table | Period A vs Period B |
| poster | centerpiece | VS block | Two-up A vs B as the hero |
| poster | support-card | mini comparison | Quick A/B summary |

## Required elements

`comparison.md` (VS block, feature table), `text.md`, `layout.md`, `decorative.md`, `icons.md`

## VS block (2 options)

```html
<div class="vs-block">
  <div class="vs-side">
    <div class="vs-logo"><img src="{a_logo}" alt="{a_name}"></div>
    <h2 class="vs-name">{a_name}</h2>
    <div class="vs-tagline">{a_tagline}</div>
    <ul class="vs-list">
      <li><i class="ph-bold ph-check-circle"></i> Pro one</li>
      <li><i class="ph-bold ph-check-circle"></i> Pro two</li>
      <!-- 4-6 pros -->
    </ul>
  </div>
  <div class="vs-divider"><span class="vs-label">VS</span></div>
  <div class="vs-side">
    <!-- mirror structure for option B -->
  </div>
</div>

<style>
.vs-block {
  display: grid;
  grid-template-columns: 1fr auto 1fr;
  gap: 24px; align-items: stretch;
}
.vs-side {
  padding: 20px;
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-1) 22%, transparent);
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; gap: 10px;
}
.vs-divider {
  display: flex; align-items: center; justify-content: center;
}
.vs-label {
  font: 400 32px/1 var(--font-display);
  color: var(--accent-1);
  letter-spacing: 0.04em;
}
.vs-name {
  font: 400 28px/1 var(--font-display);
  text-transform: uppercase;
  margin: 0;
}
.vs-list { list-style: none; padding: 0; margin: 8px 0 0; display: flex; flex-direction: column; gap: 6px; }
.vs-list li { display: flex; align-items: center; gap: 8px; font: 400 13px/1.4 var(--font-body); }
.vs-list i { color: var(--accent-1); font-size: 16px; }
</style>
```

## Feature table (3-4 options)

```html
<table class="feature-table">
  <thead>
    <tr>
      <th>Feature</th>
      <th>{a_name}</th>
      <th>{b_name}</th>
      <th>{c_name}</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Latency</td>
      <td>~200ms</td>
      <td>~500ms</td>
      <td>~150ms</td>
    </tr>
    <!-- repeat -->
  </tbody>
</table>

<style>
.feature-table {
  width: 100%; border-collapse: collapse;
  font: 400 13px/1.4 var(--font-body);
}
.feature-table th, .feature-table td {
  padding: 8px 12px; text-align: left;
  border-bottom: 1px solid color-mix(in srgb, var(--text-muted) 25%, transparent);
}
.feature-table th {
  font-weight: 700; text-transform: uppercase;
  letter-spacing: 0.05em; font-size: 11px;
  color: var(--accent-1);
}
.feature-table tbody tr:hover { background: color-mix(in srgb, var(--accent-1) 5%, transparent); }
</style>
```

## Composition rules

- Order matters: put recommended option first (or rightmost for "winner takes all").
- Symmetry of framing: if A has 5 pros, B has 5. Unbalanced → editorial, not analytical.
- Icons for binary features (`ph-check-circle` / `ph-x-circle`); text for scalar values.
- Max 4 options. 5+ → switch to a tall feature-only table with no graphic framing.
- Always disclose criteria ("based on X" or "as of date").

## Anti-patterns

- Disparaging framing → state facts, let the reader decide.
- Mixing VS block + table in the same section.
- Color-coding "winner" green and "loser" red — use accent vs neutral instead.

## File: references/snippets/fishbone.md

# Fishbone (Ishikawa) Snippet

Cause-and-effect diagram. Central spine pointing to an outcome on the right, categorized causes branching off as ribs above and below.

## When to use

- Root cause analysis ("what contributed to X outcome?")
- Failure post-mortem visualization
- Multi-factor problem decomposition
- Structured "why X happened"

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — spine wants horizontal landscape space |
| bento-box | card-wide (`1/-1`) | Compact 4-rib fishbone, full-bleed |
| editorial | body-column | Inline figure |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`, `connectors.md`.

## HTML pattern (SVG spine + CSS labels)

```html
<div class="fishbone">
  <svg viewBox="0 0 1000 400" class="fb-spine">
    <line x1="50" y1="200" x2="900" y2="200" stroke="var(--accent-1)" stroke-width="2"/>
    <polygon points="900,200 880,190 880,210" fill="var(--accent-1)"/>
    <line x1="200" y1="60"  x2="280" y2="200" stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)" stroke-width="1.5"/>
    <line x1="200" y1="340" x2="280" y2="200" stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)" stroke-width="1.5"/>
    <line x1="500" y1="60"  x2="580" y2="200" stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)" stroke-width="1.5"/>
    <line x1="500" y1="340" x2="580" y2="200" stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)" stroke-width="1.5"/>
  </svg>

  <div class="fb-effect"><span class="fb-effect-label">Liquidity drop</span></div>

  <div class="fb-rib" style="--x: 15%; --y: 8%;">
    <div class="fb-cat">Market</div>
    <ul class="fb-causes"><li>BTC correction</li><li>Sector rotation</li></ul>
  </div>
  <div class="fb-rib" style="--x: 15%; --y: 70%;">
    <div class="fb-cat">Protocol</div>
    <ul class="fb-causes"><li>High fees</li><li>Slow finality</li></ul>
  </div>
  <div class="fb-rib" style="--x: 45%; --y: 8%;">
    <div class="fb-cat">Incentives</div>
    <ul class="fb-causes"><li>Emission cut</li><li>Lower APR</li></ul>
  </div>
  <div class="fb-rib" style="--x: 45%; --y: 70%;">
    <div class="fb-cat">Competitor</div>
    <ul class="fb-causes"><li>New L2 launched</li><li>Higher yields</li></ul>
  </div>
</div>

<style>
.fishbone { position: relative; aspect-ratio: 5 / 2; width: 100%; }
.fb-spine { position: absolute; inset: 0; width: 100%; height: 100%; z-index: 0; }
.fb-effect {
  position: absolute; right: 4%; top: 50%;
  transform: translateY(-50%);
  padding: 12px 18px;
  background:
    linear-gradient(var(--elevated), var(--elevated)) padding-box,
    linear-gradient(135deg, var(--accent-1), var(--accent-2)) border-box;
  border: 2px solid transparent;
  border-radius: var(--radius-card);
  box-shadow: 0 0 24px color-mix(in srgb, var(--accent-1) 24%, transparent);
  z-index: 1;
}
.fb-effect-label {
  font: 700 14px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--accent-1);
}
.fb-rib { position: absolute; left: var(--x); top: var(--y); z-index: 1; max-width: 140px; }
.fb-cat {
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--accent-1);
  margin-bottom: 4px;
}
.fb-causes {
  list-style: none; padding: 0; margin: 0;
  font: 400 11px/1.3 var(--font-body);
  color: var(--text-secondary);
}
.fb-causes li { margin-bottom: 2px; }
</style>
```

## Composition rules

- 4-6 categories (ribs). Fewer feels incomplete; more becomes unreadable.
- Effect on the right, accent-styled box.
- Categories alternate above/below spine for balance.
- 2-4 causes per rib.
- Pixel-locked geometry — rib endpoints land on spine coordinates.
- Standard root-cause categories: People, Process, Technology, Environment, Measurement, Materials — or domain equivalents.

## Anti-patterns

- Process flows (no causation) → use `process-flow`.
- No single effect → use `mind-map`.
- Ribs same size as spine — ribs are subordinate.

## File: references/snippets/flowchart.md

# Flowchart Snippet

Branching decision paths or state machines. Unlike `process-flow` (strict sequence), flowchart supports branches, loops, conditionals.

## When to use

- Decision tree ("should I stake? → if X then Y else Z")
- State machine (idle → active → locked → claimable)
- Conditional protocol logic
- Routing logic (request → router → A or B or C)

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best fit — flowcharts demand space for branches |
| bento-box | card-wide (`1/-1`) | Compact 5-8 node flowchart |
| editorial | body-column | Inline 3-5 node decision figure |

## Required elements

`connectors.md` (straight + curved arrows), `text.md`, `layout.md`, `decorative.md`, `icons.md`.

## Node types

| Shape | Meaning | Class |
|---|---|---|
| Rounded rect | Process step | `.fc-step` |
| Diamond | Decision | `.fc-decision` |
| Rounded pill | Start / end | `.fc-terminal` |
| Rectangle with side bars | Input / output data | `.fc-io` |

## HTML pattern (SVG-overlay on grid)

Flowcharts use CSS Grid for node placement + SVG overlay for connectors. Pixel-locked when arrow geometry must align to cell edges — see `references/elements/connectors.md` §Pixel-locked sections.

```html
<div class="flowchart">
  <svg class="flowchart-wires" viewBox="0 0 800 600" preserveAspectRatio="none" width="800" height="600">
    <defs>
      <marker id="arrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">
        <path d="M0,0 L8,4 L0,8 z" fill="color-mix(in srgb, var(--accent-1) 60%, transparent)"/>
      </marker>
    </defs>
    <path d="M 400 60 V 110" stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)"
          stroke-width="2" fill="none" marker-end="url(#arrow)"/>
    <!-- more paths matching cell-edge coordinates -->
  </svg>

  <div class="flowchart-nodes">
    <div class="fc-terminal" style="grid-area: start;">Start</div>
    <div class="fc-step" style="grid-area: a;">Step A</div>
    <div class="fc-decision" style="grid-area: dec;"><span>Decision?</span></div>
    <div class="fc-step" style="grid-area: b;">Step B</div>
    <div class="fc-step" style="grid-area: c;">Step C</div>
    <div class="fc-terminal" style="grid-area: end;">End</div>
  </div>
</div>

<style>
.flowchart { position: relative; width: 800px; height: 600px; }
.flowchart-wires { position: absolute; inset: 0; z-index: 0; pointer-events: none; }
.flowchart-nodes {
  position: relative; z-index: 1;
  display: grid;
  grid-template-areas:
    ". start ."
    ". a ."
    ". dec ."
    "b . c"
    ". end .";
  grid-template-columns: 1fr 1fr 1fr;
  gap: 32px 24px;
  justify-items: center; align-items: center;
}
.fc-step, .fc-terminal, .fc-decision, .fc-io {
  padding: 12px 18px;
  font: 700 13px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.04em;
  color: var(--text-primary);
  text-align: center;
  min-width: 140px;
}
.fc-step {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-1) 40%, transparent);
  border-radius: var(--radius-card);
}
.fc-terminal {
  background: var(--elevated);
  border: 1px solid color-mix(in srgb, var(--accent-1) 60%, transparent);
  border-radius: 999px;
  color: var(--accent-1);
}
.fc-decision {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-2) 50%, transparent);
  transform: rotate(45deg);
  padding: 24px;
  width: 120px; height: 120px;
  display: flex; align-items: center; justify-content: center;
}
.fc-decision > span { transform: rotate(-45deg); }
</style>
```

## Composition rules

- Top-to-bottom or left-to-right. Pick one direction.
- Label every branch — both paths off a decision need labels (Yes/No, Pass/Fail).
- Show merge points with explicit converging arrows.
- 5-12 nodes ideal. Beyond → split into sub-flows.
- Loops use a distinct arrow style (dashed or curved).
- Pixel-lock geometry — see `references/elements/connectors.md` §Pixel-locked sections. Arrow endpoints land on cell edges.

## Anti-patterns

- 15+ nodes in one flowchart — split.
- All nodes the same shape — shape carries semantic meaning.
- Flowchart when the real shape is a tree (use `hierarchical`) or sequence (use `process-flow`).
- "IF"/"THEN" text labels to explain logic — the diamond + branch labels do that work.

## File: references/snippets/funnel.md

# Funnel Snippet

Narrowing progression. Each stage smaller than the one above. Conversion funnels, adoption funnels, eligibility filters.

## When to use

- User conversion (visitors → signups → actives → payers)
- Token holder segmentation (total → stakers → voters)
- Application → interview → offer → hire
- Airdrop eligibility funnel
- Any "X% survives each stage" visualization

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | card-tall | Vertical funnel as a tall sidebar |
| bento-box | card-wide | Horizontal funnel option (rotate the trapezoid) |
| editorial | body-column | Inline funnel figure |
| poster | centerpiece | Funnel as the hero diagram |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `data-widgets.md`, `icons.md`. Optional `connectors.md` for drop-off arrows.

## HTML pattern

```html
<div class="funnel">
  <div class="funnel-stage" style="--width: 100;">
    <div class="funnel-bar"></div>
    <div class="funnel-meta">
      <div class="funnel-label">Awareness</div>
      <div class="funnel-value">100,000</div>
      <div class="funnel-pct">100%</div>
    </div>
  </div>
  <div class="funnel-stage" style="--width: 60;">
    <div class="funnel-bar"></div>
    <div class="funnel-meta">
      <div class="funnel-label">Signups</div>
      <div class="funnel-value">60,000</div>
      <div class="funnel-pct">60%</div>
    </div>
  </div>
  <!-- repeat -->
</div>

<style>
.funnel { display: flex; flex-direction: column; gap: 4px; align-items: stretch; }
.funnel-stage {
  display: grid;
  grid-template-columns: 1fr 220px;
  gap: 16px; align-items: center;
}
.funnel-bar {
  height: 48px;
  width: calc(var(--width) * 1%);
  margin: 0 auto;
  background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
  clip-path: polygon(4% 0, 96% 0, 100% 100%, 0 100%);
  border-radius: 4px;
  box-shadow: 0 0 20px color-mix(in srgb, var(--accent-1) 12%, transparent);
}
.funnel-meta {
  display: grid;
  grid-template-columns: 1fr auto auto;
  gap: 12px; align-items: baseline;
}
.funnel-label {
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--text-primary);
}
.funnel-value {
  font: 400 20px/1 var(--font-display);
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
}
.funnel-pct {
  font: 400 20px/1 var(--font-display);
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
  min-width: 50px; text-align: right;
}
</style>
```

## Drop-off callout (optional)

```html
<div class="funnel-drop">
  <i class="ph-bold ph-arrow-down"></i>
  <span>-40% · 40,000 users didn't complete signup</span>
</div>

<style>
.funnel-drop {
  display: flex; align-items: center; gap: 8px;
  padding: 4px 16px;
  font: 400 11px/1 var(--font-body);
  color: var(--text-muted);
}
.funnel-drop i { color: var(--negative); }
</style>
```

## Composition rules

- Stages must strictly narrow. If a later stage is larger, the metaphor breaks — use `list` instead.
- Both absolute and percentage on each stage. Percentages alone feel abstract; absolutes alone feel uncalibrated.
- Reference base = stage 1 = 100%. Derived percentages of stage 1, not previous stage.
- Funnel width is proportional to value (60% stage = 60% width of top).
- Max 6 stages. Beyond that, bottom trapezoids unreadable.

## Anti-patterns

- Funnel for non-monotonic data (implies subset relationship).
- Decorative trapezoids — no icons or text inside the bars.
- Funnel for non-causally-linked stages (e.g., "users in region A / B / C") — use chart instead.

## File: references/snippets/geographic.md

# Geographic Snippet

Map-anchored data. Regions/countries/cities with data overlaid. Real SVG map OR map-alternative grid.

## When to use

- Regional user distribution
- Multi-chain geographic presence (deployments by region)
- Regulatory landscape
- Event locations
- Infrastructure footprint

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — maps need horizontal space |
| dashboard | panel-large (w-12) | World map across the panel |
| bento-box | card-wide (`1/-1`) | Compact regional map |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`, `data-widgets.md`, `maps.md`.

## Variant 1 — Real SVG map (choropleth + pins)

User provides the SVG (Natural Earth or SimpleMaps). The skill does NOT bundle map SVGs.

```html
<div class="geomap">
  <svg class="geomap-svg" viewBox="0 0 1000 500">
    <g class="regions">
      <path d="M ..." data-region="NA"
            fill="color-mix(in srgb, var(--accent-1) 60%, var(--panel))"/>
      <path d="M ..." data-region="EU"
            fill="color-mix(in srgb, var(--accent-1) 85%, var(--panel))"/>
      <path d="M ..." data-region="AS"
            fill="color-mix(in srgb, var(--accent-1) 40%, var(--panel))"/>
    </g>
  </svg>

  <div class="geopin" style="--x: 22%; --y: 34%;">
    <span class="geopin-dot"></span>
    <span class="geopin-label">NYC</span>
  </div>
</div>

<div class="geomap-legend">
  <div class="scale">
    <span class="scale-bar"></span>
    <div class="scale-labels">
      <span>0</span><span>10k</span><span>100k+</span>
    </div>
  </div>
</div>

<style>
.geomap { position: relative; }
.geomap-svg { width: 100%; height: auto; }
.regions path {
  stroke: color-mix(in srgb, var(--text-primary) 12%, transparent);
  stroke-width: 0.5;
}
.geopin {
  position: absolute;
  left: var(--x); top: var(--y);
  transform: translate(-50%, -50%);
  display: flex; align-items: center; gap: 6px;
}
.geopin-dot {
  width: 10px; height: 10px;
  border-radius: 50%;
  background: var(--accent-1);
  box-shadow: 0 0 10px color-mix(in srgb, var(--accent-1) 80%, transparent);
}
.geopin-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase;
  color: var(--text-primary);
  background: color-mix(in srgb, var(--canvas) 80%, transparent);
  padding: 2px 6px;
  border-radius: 3px;
}
.scale { display: flex; flex-direction: column; gap: 4px; max-width: 280px; }
.scale-bar {
  height: 8px;
  background: linear-gradient(90deg,
    var(--panel),
    color-mix(in srgb, var(--accent-1) 50%, var(--panel)),
    var(--accent-1));
  border-radius: 4px;
}
.scale-labels {
  display: flex; justify-content: space-between;
  font: 400 10px/1 var(--font-body);
  color: var(--text-muted);
}
</style>
```

## Variant 2 — Flag-grid alternative (no SVG map)

```html
<div class="grid grid-4">
  <div class="region-card">
    <div class="region-flag"><img src="{flag_url}" alt="{country}"></div>
    <div class="region-name">United States</div>
    <div class="region-value">42%</div>
  </div>
  <!-- repeat -->
</div>
```

Flag sources: Iconify `twemoji` / `flag` icon set, or user-supplied SVGs.

## Choropleth fill scale

Single-hue lightness scale:
- 0% — `var(--panel)` (no data)
- Low — `color-mix(in srgb, var(--accent-1) 20%, var(--panel))`
- Mid — `color-mix(in srgb, var(--accent-1) 50%, var(--panel))`
- High — `color-mix(in srgb, var(--accent-1) 85%, var(--panel))`
- Peak — solid `var(--accent-1)`

## Composition rules

- Map below, legend beside or below. Map without scale is decorative.
- Pins for specific places, fills for regions. Don't mix heavily — pick a primary encoding.
- Neutral region outlines. Data is in the fills, not borders.
- Note projection (Mercator, Equal Earth) in caption when non-trivial.

## Anti-patterns

- Fabricating map SVGs (use open-data source or pivot to grid).
- Overloading with text — pins sparingly, detail in side panel.
- Rainbow choropleth — single-hue lightness reads cleanest.
- Antarctica when irrelevant — crop or omit.

## File: references/snippets/grid-cards.md

# Grid Cards Snippet

Equal-weight items in a tiled grid. The workhorse for ecosystems, cheatsheets, feature rosters.

## When to use

- Ecosystem directories (partners, integrations, deployments)
- Cheatsheets (equal-weight tips)
- NFT collections / trait showcases
- Feature catalogues — items that are parallel, not hierarchical

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | card-wide / card-medium / card-tall | A bento card hosting a sub-grid (3-9 items) |
| editorial | body-column | Inline figure with 4-9 cards |
| dashboard | panel-large (w-12) | Full-width grid of widget-like cards |
| poster | centerpiece | Grid of 9-16 cards as the hero (when no single diagram fits) |
| poster | support-card | Stack of 2-4 mini cards |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md` for per-card metrics, `callout-card.md` (folded-corner emphasis treatment for 1-2 hero cards in the grid).

## Column count by item count

| Items | Portrait slot | Landscape slot |
|---|---|---|
| 3 | 3 | 3 |
| 4 | 2 | 4 |
| 5-6 | 2 or 3 | 3 |
| 7-9 | 3 | 3 |
| 10-12 | 3 | 4 |
| 13-16 | 4 (dense) | 4 |
| 17+ | Group into themed sections, never a flat 17+ grid |

Card gap: 12px default. 16px for sparse layouts.

### No orphan card

Never leave one card alone on the last row. Split the cards into rows whose sizes differ by at most one, and make each row its own grid so its cards stretch to the full width:

| Items | Rows |
|---|---|
| 5 | 3 + 2 |
| 7 | 4 + 3 |
| 10 | 5 + 5 |
| 11 | 4 + 4 + 3 |
| 13 | 5 + 4 + 4 |

```css
.grid-row { display: grid; grid-auto-flow: column; grid-auto-columns: minmax(0, 1fr); gap: 12px; }
.grid-row + .grid-row { margin-top: 12px; }
```

## Logo + name + description card (ecosystem)

```html
<div class="grid grid-3">
  <div class="eco-card">
    <div class="eco-logo"><img src="{logo}" alt="{name}"></div>
    <div class="eco-name">{name}</div>
    <div class="eco-tag">{category}</div>
    <p class="caption">{one-line description}</p>
  </div>
  <!-- repeat -->
</div>

<style>
.grid { display: grid; gap: var(--gap-card); }
.grid-3 { grid-template-columns: repeat(3, 1fr); }
.grid-4 { grid-template-columns: repeat(4, 1fr); }
.eco-card {
  padding: 14px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 18%, transparent),
      color-mix(in srgb, var(--accent-1) 36%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; gap: 6px;
}
.eco-logo {
  width: 40px; height: 40px;
  border-radius: 8px;
  overflow: hidden;
  background: var(--elevated);
  display: flex; align-items: center; justify-content: center;
}
.eco-logo img { width: 100%; height: 100%; object-fit: cover; }
.eco-name {
  font: 700 14px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.04em;
  color: var(--text-primary);
}
.eco-tag {
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--accent-1);
}
</style>
```

## Tip card (cheatsheet dense)

```html
<div class="tip-card">
  <div class="tip-icon"><i class="ph-bold ph-lightning"></i></div>
  <div class="tip-title">Stake early</div>
  <p class="tip-body">Earlier stakers compound higher multiplier bonuses in the first 30 days.</p>
</div>
```

## Categorized variant (ecosystems)

```html
<div class="cat-section">
  <div class="cat-header">
    <span class="badge">DeFi</span>
    <span class="caption">{count} projects</span>
  </div>
  <div class="grid grid-3">
    <!-- eco-cards -->
  </div>
</div>
```

## Composition rules

- Every card has the same fields in the same order. Inconsistency kills a grid.
- Reserve vertical space for optional fields (`&nbsp;` or `visibility:hidden`) so rows align.
- Logos are square (40×40 typical). Pad non-square ones; never stretch.
- Category badges use `--accent-1`; subcategory tags use `--accent-2` or `--text-secondary` — never full accent or the grid drowns.
- ≤ 6 items: no categories. 7-12: optional. 13+: always categorize.

## Anti-patterns

- Mixing card sizes within one grid → that's bento, not grid-cards.
- Stretched logos → pad to square aspect.
- Empty cards as filler → drop the card or fill the field properly.

## File: references/snippets/hierarchical.md

# Hierarchical Snippet

Parent → child tree. Top-down reading. Org charts, taxonomies, governance hierarchies.

## When to use

- Organization structure
- Category → subcategory taxonomies
- Governance hierarchy (DAO → councils → working groups)
- Product family (parent brand → variants)

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | card-wide | 2-3 levels deep, 5-9 nodes total |
| editorial | body-column | Inline tree figure |
| poster | centerpiece | Deep tree (3-4 levels) as the hero |
| poster | support-card | Mini 2-level subtree |

## Required elements

`connectors.md`, `text.md`, `layout.md`, `decorative.md`, `icons.md`.

## HTML pattern

```html
<div class="htree">
  <div class="hnode root">
    <div class="hnode-inner">
      <i class="ph-bold ph-tree-structure"></i>
      <div class="hnode-title">Root</div>
      <div class="hnode-meta">Project</div>
    </div>
  </div>

  <div class="hnode-connector"></div>

  <div class="hnode-row">
    <div class="hnode child">
      <div class="hnode-inner">
        <div class="hnode-title">Branch A</div>
      </div>
    </div>
    <div class="hnode child">
      <div class="hnode-inner">
        <div class="hnode-title">Branch B</div>
      </div>
    </div>
  </div>
</div>

<style>
.htree { display: flex; flex-direction: column; align-items: center; gap: 0; }
.hnode {
  padding: 14px 20px;
  border-radius: var(--radius-card);
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 22%, transparent),
      color-mix(in srgb, var(--accent-1) 42%, transparent)) border-box;
  border: 1px solid transparent;
  text-align: center;
  min-width: 160px;
}
.hnode.root {
  background:
    linear-gradient(var(--elevated), var(--elevated)) padding-box,
    linear-gradient(135deg, var(--accent-1), var(--accent-2)) border-box;
  box-shadow: 0 0 24px color-mix(in srgb, var(--accent-1) 18%, transparent);
}
.hnode-title {
  font: 700 14px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--text-primary);
}
.hnode-meta { font: 400 11px/1 var(--font-body); color: var(--text-muted); margin-top: 4px; }
.hnode-connector {
  width: 1px; height: 24px;
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 50%, transparent),
    color-mix(in srgb, var(--accent-1) 20%, transparent));
}
.hnode-row {
  display: flex; gap: 24px; justify-content: center; position: relative;
}
.hnode-row::before {
  content: ''; position: absolute;
  top: -24px; left: 20%; right: 20%; height: 1px;
  background: color-mix(in srgb, var(--accent-1) 30%, transparent);
}
</style>
```

## Depth guidance

| Levels | Slot orientation | Notes |
|---|---|---|
| 2 (root + children) | Any | Simple, works everywhere |
| 3 (root + children + grandchildren) | Portrait | Ideal |
| 4+ | Portrait-tall or sideways | Use abbreviated leaf titles |

## Composition rules

- Root node visually distinct — stronger border, glow, larger padding.
- Siblings under one parent are visually equal. Unequal sizes confuse hierarchy.
- Keep branches symmetric; if asymmetric, explain in a caption.
- 4+ levels → consider sideways orientation or split into sub-trees.

## Anti-patterns

- Cross-branch connections with the same line style as parent-child → looks like data corruption. Use dashed or different color.
- Mixing chronology with hierarchy → use timeline or roadmap instead.

## File: references/snippets/iceberg.md

# Iceberg Snippet

"What you see is not all there is." Small visible portion above a waterline, large hidden portion below. Reveals complexity, cost, or effort beneath surface appearances.

## When to use

- Visible vs underlying work (UI vs systems running it)
- Surface costs vs total costs
- Public features vs behind-the-scenes infrastructure
- Perception vs reality

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — vertical metaphor needs full height |
| editorial | body-column | Inline tall figure |
| bento-box | card-tall | Compact iceberg in a sidebar slot |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`.

## HTML pattern

```html
<div class="iceberg">
  <div class="iceberg-above">
    <h3 class="iceberg-label">What you see</h3>
    <ul class="iceberg-list">
      <li>Landing page</li>
      <li>Wallet connect button</li>
      <li>Trade interface</li>
    </ul>
  </div>

  <div class="iceberg-waterline"><span>Surface</span></div>

  <div class="iceberg-below">
    <h3 class="iceberg-label">What runs underneath</h3>
    <ul class="iceberg-list">
      <li>Order routing engine</li>
      <li>AMM contract optimization</li>
      <li>Gas estimation service</li>
      <li>MEV protection</li>
      <li>Liquidity aggregation</li>
      <li>Fallback RPC layer</li>
      <li>State indexing</li>
      <li>Event parsing pipeline</li>
    </ul>
  </div>
</div>

<style>
.iceberg { display: flex; flex-direction: column; align-items: center; gap: 0; padding: 20px 0; }

.iceberg-above {
  width: 40%;
  padding: 16px 16px 32px;
  background:
    linear-gradient(180deg,
      color-mix(in srgb, var(--accent-1) 30%, var(--panel)),
      color-mix(in srgb, var(--accent-1) 10%, var(--panel)));
  clip-path: polygon(50% 0, 100% 100%, 0 100%);
  text-align: center;
  color: var(--text-primary);
  min-height: 140px;
}

.iceberg-waterline {
  width: 100%; height: 20px;
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-2) 25%, transparent),
    color-mix(in srgb, #3366AA 40%, transparent));
  display: flex; align-items: center; justify-content: flex-end;
  padding-right: 12px;
  margin: -8px 0;
}
.iceberg-waterline span {
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.1em;
  color: var(--text-muted);
}

.iceberg-below {
  width: 85%;
  padding: 24px 20px 20px;
  background:
    linear-gradient(180deg,
      color-mix(in srgb, #0A1628 70%, var(--canvas)),
      color-mix(in srgb, #0A1628 95%, var(--canvas)));
  clip-path: polygon(12% 0, 88% 0, 100% 100%, 0 100%);
  text-align: center;
  color: var(--text-primary);
  min-height: 240px;
}

.iceberg-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--accent-1);
  margin: 0 0 10px;
}
.iceberg-list {
  list-style: none; padding: 0; margin: 0;
  display: flex; flex-direction: column; gap: 4px;
  font: 400 13px/1.4 var(--font-body);
  color: var(--text-secondary);
}
</style>
```

## Ratio guidance

Typical: ~10% visible, ~90% hidden.
- Above: 3-5 items
- Below: 8-15 items

If inverted (more above), this snippet is wrong for the content.

## Composition rules

- Cool palette below, warm/accent above — contrast emphasizes the split.
- Waterline is a distinct band with the word "Surface" or "Waterline".
- Below section wider than above — width reinforces scale.
- List items, not cards. Cards fragment the "mass" feeling.
- Central vertical axis.

## Anti-patterns

- Equal-weight comparisons (iceberg specifically means hidden > visible).
- More above than below (inverts metaphor).
- Literal ocean imagery on the waterline — keep abstract.

## File: references/snippets/journey-path.md

# Journey Path Snippet

User journey with stages along a winding path. Narrative experience — not a process, not a timeline. The "experience" of moving through X.

## When to use

- User onboarding journey (landing → signup → first-use → habit)
- Customer lifecycle (discovery → consideration → adoption → advocacy)
- Quest progression
- Narrative walkthrough with emotional/metric arc

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — winding path needs space |
| bento-box | card-wide (`1/-1`) | Horizontal journey across the bottom |
| editorial | body-column | Inline figure |

## Required elements

`connectors.md` (curved arrows or winding path), `text.md`, `layout.md`, `decorative.md`, `icons.md`, `data-widgets.md`.

## HTML pattern

```html
<div class="journey">
  <div class="journey-path">
    <svg viewBox="0 0 1000 200" preserveAspectRatio="none">
      <path d="M 50 100 Q 200 40, 350 100 T 650 100 T 950 100"
            stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)"
            stroke-width="2" fill="none"
            stroke-dasharray="6 4"/>
    </svg>
    <div class="journey-stages">
      <div class="jstage"><div class="jstage-dot"></div><div class="jstage-label">Discover</div></div>
      <div class="jstage"><div class="jstage-dot"></div><div class="jstage-label">Sign up</div></div>
      <div class="jstage"><div class="jstage-dot"></div><div class="jstage-label">First use</div></div>
      <div class="jstage"><div class="jstage-dot"></div><div class="jstage-label">Habit</div></div>
    </div>
  </div>

  <div class="journey-details">
    <div class="jdetail">
      <i class="ph-bold ph-magnifying-glass"></i>
      <div class="jdetail-title">Discover</div>
      <p class="body">Sees a tweet, visits the landing page, reads the pitch.</p>
    </div>
    <!-- repeat per stage -->
  </div>
</div>

<style>
.journey { display: flex; flex-direction: column; gap: 24px; }
.journey-path { position: relative; height: 140px; }
.journey-path svg { position: absolute; inset: 0; width: 100%; height: 100%; }
.journey-stages {
  position: relative;
  display: grid;
  grid-template-columns: repeat(var(--stage-count, 4), 1fr);
  align-items: center; height: 100%;
}
.jstage { display: flex; flex-direction: column; align-items: center; gap: 6px; }
.jstage-dot {
  width: 16px; height: 16px;
  border-radius: 50%;
  background: var(--accent-1);
  box-shadow: 0 0 16px color-mix(in srgb, var(--accent-1) 50%, transparent);
}
.jstage-label {
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--text-primary);
}
.journey-details {
  display: grid;
  grid-template-columns: repeat(var(--stage-count, 4), 1fr);
  gap: var(--gap-card);
}
.jdetail {
  padding: 14px;
  background: var(--panel);
  border-radius: var(--radius-card);
  border: 1px solid color-mix(in srgb, var(--accent-1) 20%, transparent);
  display: flex; flex-direction: column; gap: 6px;
}
.jdetail i { color: var(--accent-1); font-size: 24px; }
.jdetail-title {
  font: 700 14px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
}
</style>
```

## Stage count and direction

- 3-5 stages standard.
- Horizontal winding path for landscape slots.
- Vertical snake path for portrait (s-curve between stages).
- 6+ stages → split into phases with sub-journeys.

## Composition rules

- Each stage has the same fields (title, icon, one-line description, optional metric).
- Path is visual connective tissue — shows flow direction.
- Icons match the action (discover = magnifying glass, sign up = key, first use = lightning, habit = repeat).
- Path can dip and rise to show emotional arc.
- Curves imply experience; straight lines imply machinery.

## Anti-patterns

- Branches → use `flowchart`.
- Pure chronology → use `timeline` or `roadmap`.
- Disproportionate detail at one stage — journey is about the whole flow.
- Straight lines for the path.

## File: references/snippets/kpi-panel-grid.md

# KPI Panel Grid Snippet

> **Renamed from `dashboard` snippet** for disambiguation — the dashboard *canvas* still exists. This snippet is the section-level panels grid that plugs into any canvas slot.

Mixed-width widget grid on a 12-column base. Use when a section needs to host multiple parallel panels (KPIs, mini charts, breakdowns) with rhythmic size variation.

## When to use

- A section that hosts 4-12 parallel widgets (mini charts + KPIs + breakdowns)
- Inside a `bento-box` card-wide slot when one card needs to itself contain a panel grid
- Inside an `editorial` body-column when prose pauses for a stats interlude
- Inside the dashboard canvas to fill its body slot (the canvas declares the header strip; this snippet fills the panels area)

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| dashboard | body (panels area) | Native fit — canvas hosts header, snippet fills panels |
| bento-box | card-wide (`1/-1`) | Mini panel-grid inside one bento card |
| editorial | body-column | Stats interlude between prose paragraphs |
| poster | support cluster | 2-4 panels stacked alongside the centerpiece |

## Required elements

`data-widgets.md`, `charts.md`, `text.md`, `layout.md`, `decorative.md`, `icons.md`.

## HTML pattern

```html
<div class="dashboard-grid">

  <!-- KPI row: 4 cells, span 3 each -->
  <div class="widget kpi-widget w-3">
    <span class="widget-title">TVL</span>
    <div class="big-number-value">$42M</div>
    <div class="trend trend-up"><i class="ph-bold ph-trend-up"></i>+12%</div>
  </div>
  <div class="widget kpi-widget w-3">…</div>
  <div class="widget kpi-widget w-3">…</div>
  <div class="widget kpi-widget w-3">…</div>

  <!-- Chart row: 8/4 split -->
  <div class="widget w-8">
    <div class="widget-header">
      <span class="widget-title">Volume · 30d</span>
      <span class="caption">rolling daily</span>
    </div>
    <!-- inline SVG line/area chart -->
  </div>
  <div class="widget w-4">
    <div class="widget-header"><span class="widget-title">Top chains</span></div>
    <!-- horizontal bar chart -->
  </div>

  <!-- Comparison row: 6/6 -->
  <div class="widget w-6">
    <div class="widget-header"><span class="widget-title">User growth</span></div>
  </div>
  <div class="widget w-6">
    <div class="widget-header"><span class="widget-title">Asset breakdown</span></div>
  </div>
</div>

<style>
.dashboard-grid {
  display: grid;
  grid-template-columns: repeat(12, 1fr);
  gap: var(--gap-card);
}
.w-3  { grid-column: span 3; }
.w-4  { grid-column: span 4; }
.w-6  { grid-column: span 6; }
.w-8  { grid-column: span 8; }
.w-12 { grid-column: span 12; }

.widget {
  padding: 16px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 18%, transparent),
      color-mix(in srgb, var(--accent-1) 36%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  min-height: 120px;
}
.widget-header {
  display: flex; justify-content: space-between; align-items: baseline;
  margin-bottom: 10px;
}
.widget-title {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--text-muted);
}
.kpi-widget .big-number-value {
  font: 400 48px/1 var(--font-display);
  color: var(--text-primary);
  margin: 4px 0 6px;
}
.trend {
  font: 700 11px/1 var(--font-body);
  letter-spacing: 0.05em; text-transform: uppercase;
  display: inline-flex; align-items: center; gap: 4px;
}
.trend-up   { color: var(--positive); }
.trend-down { color: var(--negative); }
</style>
```

## Widget count guidance

| Slot width | Ideal widget count |
|---|---|
| Editorial body-column | 4-6 widgets |
| Bento card-wide | 4-6 widgets |
| Dashboard canvas body | 8-14 widgets |
| Poster support cluster | 2-4 widgets |

## Composition rules

- Visual rhythm: alternate sizes. Mix `w-3 / w-6 / w-8`. All-equal widgets feel flat.
- KPIs always at the top row, span 3 each (4 KPIs × span-3 = 12 cols).
- Charts in the middle band. Eye flow: headline → detail → breakdown.
- Every widget has a tiny title in `--text-muted` uppercase. The number does the talking.
- Trend indicators on KPIs (up/down + %) when time dimension matters.
- 12-col grid only, never 3-col. 12 divides cleanly into 2/3/4/6.
- One legend at the bottom, not per-widget.
- Empty widgets forbidden. Drop the widget if no data.

## Anti-patterns

- Mixing widget border treatments (some outlined, some filled).
- Decorative dividers between widgets — gap and gradient borders are the divider.
- Widget titles in primary text color — competes with the number.
- Charts without axis labels or units.

## File: references/snippets/list.md

# List Snippet

Numbered or unordered items, one per row, consistent structure. Top-N rankings, numbered tips, principles, checklists.

## When to use

- Top 10 / ranked lists
- Numbered tips, rules, principles
- Feature rosters where each item has the same shape
- When items are parallel but read better top-to-bottom than tile-style (else use grid-cards)

## Slot fit

| Canvas | Slot | Variant | Notes |
|---|---|---|---|
| bento-box | card-tall (right edge sidebar) | numbered or icon list | 5-12 rows |
| bento-box | card-wide | numbered with metric | 3-8 rows |
| editorial | sidebar | icon list | 3-6 supporting points |
| editorial | body-column | numbered | Inline numbered list (e.g., "10 things to know") |
| poster | support-card | icon list | 3-5 quick takeaways |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md` for per-row metric.

## Numbered pattern

```html
<ol class="num-list">
  <li class="num-row">
    <span class="num">01</span>
    <div class="num-body">
      <h3 class="card-title">Open with a quick feeler</h3>
      <p class="body">Small stake, read the table, adjust.</p>
    </div>
    <span class="num-meta">15%</span>
  </li>
  <!-- repeat -->
</ol>

<style>
.num-list { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 10px; }
.num-row {
  display: grid;
  grid-template-columns: 48px 1fr auto;
  gap: 16px; align-items: center;
  padding: 14px 16px;
  border-radius: var(--radius-card);
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 16%, transparent),
      color-mix(in srgb, var(--accent-1) 32%, transparent)) border-box;
  border: 1px solid transparent;
}
.num {
  font: 400 32px/1 var(--font-display);
  letter-spacing: 0.04em;
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
  text-align: center;
}
.num-meta {
  font: 400 20px/1 var(--font-display);
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}
</style>
```

## Icon-led pattern (unordered)

```html
<ul class="icon-list">
  <li class="icon-row">
    <i class="ph-bold ph-lightning"></i>
    <div>
      <h3 class="card-title">Fast finality</h3>
      <p class="body">Under 2 seconds from submission to confirmation.</p>
    </div>
  </li>
  <!-- repeat -->
</ul>

<style>
.icon-list { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 12px; }
.icon-row {
  display: grid;
  grid-template-columns: 32px 1fr;
  gap: 14px; align-items: start;
}
.icon-row i { color: var(--accent-1); font-size: 22px; margin-top: 2px; }
</style>
```

## Adaptation by row count

| Items | Treatment |
|---|---|
| 3-5 | Rich rows: title + body + metric |
| 6-8 | Trimmed: title + body OR title + metric |
| 9-12 | Compact: title + one-line body, no decorative borders |
| 13+ | Split into multiple columns OR sectioned with sub-headers |

## Composition rules

- Numbers use display font. Two-digit with leading zero: `01`, `02`, ... `10`.
- Row heights equal. Use `grid-auto-rows: 1fr` if needed.
- Don't skip numbers (no 01, 02, 05). Increment only.
- Ranked list: #1 gets emphasis (larger, glow). Others equal.

## Anti-patterns

- Don't number items then sort alphabetically — numbering implies ranked order.
- Don't mix numbered + unnumbered in one list.
- Don't list items with wildly different field shapes — use grid-cards with mixed card types instead.

## File: references/snippets/mind-map.md

# Mind Map Snippet

Central concept with radial branches. Branches are peers (not parent/child — that's `hierarchical`). Non-hierarchical relational map.

## When to use

- Brainstorm of related ideas
- Protocol feature map (central token → related features)
- Community / ecosystem circles
- "Everything connected to X" overviews

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — radial demands square space |
| bento-box | card-tall (square cell) | Compact mind map (4-6 branches) |
| editorial | body-column | Inline radial figure |

## Required elements

`connectors.md` (curved arrows), `text.md`, `layout.md`, `decorative.md`, `icons.md`.

## HTML pattern (CSS grid + SVG overlay)

```html
<div class="mindmap">
  <svg class="mindmap-wires" viewBox="0 0 800 600" preserveAspectRatio="xMidYMid meet">
    <path d="M 400 300 Q 300 200, 200 150"
          stroke="color-mix(in srgb, var(--accent-1) 50%, transparent)"
          stroke-width="2" fill="none"/>
    <!-- one curved path per branch, center to branch position -->
  </svg>

  <div class="mindmap-nodes">
    <div class="mm-center"><div class="mm-center-title">Governance</div></div>
    <div class="mm-branch" style="--x: 10%; --y: 25%;">
      <i class="ph-bold ph-users-three"></i><div>Voting</div>
    </div>
    <div class="mm-branch" style="--x: 85%; --y: 25%;">…</div>
    <div class="mm-branch" style="--x: 85%; --y: 75%;">…</div>
    <div class="mm-branch" style="--x: 10%; --y: 75%;">…</div>
  </div>
</div>

<style>
.mindmap { position: relative; aspect-ratio: 4 / 3; }
.mindmap-wires { position: absolute; inset: 0; z-index: 0; pointer-events: none; }
.mindmap-nodes { position: relative; z-index: 1; width: 100%; height: 100%; }

.mm-center {
  position: absolute; left: 50%; top: 50%;
  transform: translate(-50%, -50%);
  width: 160px; height: 160px;
  border-radius: 50%;
  background:
    linear-gradient(var(--elevated), var(--elevated)) padding-box,
    linear-gradient(135deg, var(--accent-1), var(--accent-2)) border-box;
  border: 2px solid transparent;
  display: flex; align-items: center; justify-content: center;
  text-align: center;
  box-shadow: 0 0 32px color-mix(in srgb, var(--accent-1) 24%, transparent);
}
.mm-center-title {
  font: 700 18px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--accent-1);
}
.mm-branch {
  position: absolute;
  left: var(--x); top: var(--y);
  transform: translate(-50%, -50%);
  padding: 10px 16px;
  border-radius: 999px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 30%, transparent),
      color-mix(in srgb, var(--accent-1) 50%, transparent)) border-box;
  border: 1px solid transparent;
  display: flex; align-items: center; gap: 8px;
  font: 700 13px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.04em;
  white-space: nowrap;
}
.mm-branch i { color: var(--accent-1); }
</style>
```

## Branch count

- 4-8 branches ideal. 8+ → branches collide.
- Distribute evenly around the circle (12, 2, 4, 6, 8, 10 o'clock for 6).
- Each branch can have 0-3 sub-branches.

### Positions for any node count

Branches sit on a ring of radius 38% around the center, starting at 12 o'clock and going clockwise. For node `i` of `N`:

`angle = -90 + i * 360 / N` (degrees), `left = 50 + 38 * cos(angle)` %, `top = 50 + 38 * sin(angle)` %

| N | left / top for each node, in order |
|---|---|
| 3 | 50/12, 82.9/69, 17.1/69 |
| 4 | 50/12, 88/50, 50/88, 12/50 |
| 5 | 50/12, 86.1/38.3, 72.3/80.7, 27.7/80.7, 13.9/38.3 |
| 6 | 50/12, 82.9/31, 82.9/69, 50/88, 17.1/69, 17.1/31 |

Each node is centered on its point with `transform: translate(-50%, -50%)`. Branch lines run from the center (50/50) to each point and use the same angles in the SVG's own coordinates, so compute them with the same formula; never copy the 4-node paths for another count. Keep node width under 22% of the container so side nodes stay inside it.

## Composition rules

- Center node visually dominant: strong border, glow, larger size, pair-gradient bg.
- Branches equal to each other. No weighted siblings in a mind map.
- Short labels: 1-3 words for branches, 1-4 for sub-branches.
- Curved connectors feel organic.
- Square aspect ideal.

## Anti-patterns

- Use for hierarchies → use `hierarchical`.
- Use for sequences → use `process-flow` or `circular-flow`.
- Fewer than 4 branches → it's a hub-and-spoke, not a mind map.
- Center and branches same size → center must dominate.

## File: references/snippets/network-graph.md

# Snippet: Network / Ecosystem Graph

**Pattern:** Nodes connected by edges, positioned by D3 force-directed simulation. The layout auto-arranges based on link density — highly connected nodes gravitate to the center; isolated nodes push to the periphery.

**Best for:** Ecosystem partner maps, protocol relationship graphs, DAO governance connections, multi-chain presence maps. Use when: (a) there are 5–20 entities with non-hierarchical relationships, AND (b) the exact spatial arrangement doesn't matter — what matters is which nodes connect to which.

**Not for:** Hierarchical trees (use `hierarchical`). Fewer than 5 nodes (use `mind-map` or `venn`). Ordered/sequential flows (use `process-flow` or `sankey-flow`).

**Canvas fit:** poster (centerpiece), bento-box (card-wide / square), dashboard (panel-large)

**Density cap:** 20 nodes, 30 edges. Beyond that, the canvas becomes an unreadable hairball.

---

## Required elements

`text.md`, `layout.md`, `decorative.md`. Optional `icons.md` (legend markers for node groups), `data-widgets.md` (per-node metric chips), `annotation.md` (focal-node callout). Also requires the D3 v7 CDN script — see below.

---

## CDN requirement

```html
<script src="https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js"></script>
```

---

## Node groups and visual encoding

| `group` value | Visual |
|---|---|
| `"focal"` | Larger circle (r=36), filled accent-1, white label |
| `"partner"` | Medium circle (r=24), panel background, accent-1 stroke |
| `"external"` | Small circle (r=20), panel background, accent-2 stroke at 60% opacity |

One focal node per graph. Use it for the subject protocol/entity at the center of the ecosystem.

---

## Data shape

```json
{
  "nodes": [
    { "id": "Protocol X", "group": "focal" },
    { "id": "Partner A",  "group": "partner" },
    { "id": "Partner B",  "group": "partner" },
    { "id": "Chain A",    "group": "external" },
    { "id": "Chain B",    "group": "external" },
    { "id": "Protocol Y", "group": "partner" }
  ],
  "links": [
    { "source": "Protocol X", "target": "Partner A" },
    { "source": "Protocol X", "target": "Partner B" },
    { "source": "Protocol X", "target": "Chain A" },
    { "source": "Protocol X", "target": "Chain B" },
    { "source": "Partner A",  "target": "Protocol Y" }
  ]
}
```

Optional `"weight"` on nodes (integer 1–3) scales the node radius: `r = baseRadius * sqrt(weight)`. Omit for uniform sizing.

---

## Full pattern

```html
<!-- Requires D3 in <head> -->
<div class="snippet-network">
  <canvas id="network-1" style="display: block; width: 100%;"></canvas>
</div>

<style>
.snippet-network {
  width: 100%;
  padding: var(--pad-container);
}
</style>

<script>
document.addEventListener('DOMContentLoaded', function() {
  function resolveColor(v) {
    const c = document.createElement('canvas'); c.width = c.height = 1;
    const x = c.getContext('2d'); x.fillStyle = v; x.fillRect(0,0,1,1);
    const [r,g,b] = x.getImageData(0,0,1,1).data;
    return { rgb: `rgb(${r},${g},${b})`, rgba: a => `rgba(${r},${g},${b},${a})` };
  }
  const root = getComputedStyle(document.documentElement);
  const c1     = resolveColor(root.getPropertyValue('--accent-1').trim());
  const c2     = resolveColor(root.getPropertyValue('--accent-2').trim());
  const panel  = resolveColor(root.getPropertyValue('--panel').trim());
  const tp     = resolveColor(root.getPropertyValue('--text-primary').trim());

  // --- DATA: replace with actual values ---
  const graphData = {
    nodes: [
      { id: 'Protocol X', group: 'focal' },
      { id: 'Partner A',  group: 'partner' },
      { id: 'Partner B',  group: 'partner' },
      { id: 'Chain A',    group: 'external' },
      { id: 'Chain B',    group: 'external' },
      { id: 'Protocol Y', group: 'partner' },
    ],
    links: [
      { source: 'Protocol X', target: 'Partner A' },
      { source: 'Protocol X', target: 'Partner B' },
      { source: 'Protocol X', target: 'Chain A' },
      { source: 'Protocol X', target: 'Chain B' },
      { source: 'Partner A',  target: 'Protocol Y' },
    ]
  };
  // --- END DATA ---

  const canvas = document.getElementById('network-1');
  const W = canvas.parentElement.clientWidth || 640;
  const H = Math.round(W * 0.65);
  canvas.width  = W;
  canvas.height = H;

  const nodeRadius = { focal: 36, partner: 24, external: 20 };

  // Deep-clone nodes/links so D3 can mutate them
  const nodes = graphData.nodes.map(d => ({ ...d }));
  const links = graphData.links.map(d => ({ ...d }));

  // Pre-compute layout synchronously — no animation loop
  const sim = d3.forceSimulation(nodes)
    .force('link',    d3.forceLink(links).id(d => d.id).distance(100))
    .force('charge',  d3.forceManyBody().strength(-320))
    .force('center',  d3.forceCenter(W / 2, H / 2))
    .force('collide', d3.forceCollide(d => nodeRadius[d.group] + 12))
    .alpha(1)
    .stop();

  for (let i = 0; i < 300; i++) sim.tick();

  // Clamp nodes to canvas bounds
  nodes.forEach(n => {
    const r = nodeRadius[n.group];
    n.x = Math.max(r + 4, Math.min(W - r - 4, n.x));
    n.y = Math.max(r + 4, Math.min(H - r - 4, n.y));
  });

  const ctx = canvas.getContext('2d');

  // Draw edges
  links.forEach(link => {
    ctx.beginPath();
    ctx.moveTo(link.source.x, link.source.y);
    ctx.lineTo(link.target.x, link.target.y);
    ctx.strokeStyle = c1.rgba(0.28);
    ctx.lineWidth = 1.5;
    ctx.stroke();
  });

  // Draw nodes
  nodes.forEach(node => {
    const r = nodeRadius[node.group] * Math.sqrt(node.weight || 1);

    // Fill
    ctx.beginPath();
    ctx.arc(node.x, node.y, r, 0, Math.PI * 2);
    ctx.fillStyle = node.group === 'focal' ? c1.rgb : panel.rgb;
    ctx.fill();

    // Stroke
    ctx.lineWidth = 2;
    ctx.strokeStyle = node.group === 'external' ? c2.rgba(0.6) : c1.rgb;
    ctx.stroke();

    // Label
    ctx.fillStyle = '#ffffff';
    ctx.font = `${node.group === 'focal' ? '700' : '600'} ${node.group === 'focal' ? 12 : 10}px 'Montserrat', sans-serif`;
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';

    // Word-wrap long labels inside the circle
    const words = node.id.split(' ');
    if (words.length === 1 || r < 24) {
      ctx.fillText(node.id, node.x, node.y);
    } else {
      ctx.fillText(words[0], node.x, node.y - 7);
      ctx.fillText(words.slice(1).join(' '), node.x, node.y + 7);
    }
  });

  canvas.dataset.canvasReady = 'true';
});
</script>
```

---

## Rules

- Always pre-compute the force layout with `simulation.stop()` + loop of `sim.tick()`. Never use an animation loop — the graph must be fully drawn at page load for Playwright exports.
- Clamp node positions to canvas bounds after ticking so labels don't clip.
- One `focal` node per graph. Never make all nodes the same group.
- Edge labels are not supported in this pattern — keep the graph readable by controlling node count.
- If a node's label is longer than 12 characters, split at the first space and render on two lines.
- Never use this snippet for fewer than 5 nodes — `mind-map` is better for small relational sets.

## File: references/snippets/process-flow.md

# Process Flow Snippet

Sequential numbered steps with connectors. For mechanism explainers, user journeys, multi-stage protocols.

## When to use

- "How does X work" mechanism breakdowns (3-8 ordered steps)
- Token lifecycles (mint → stake → claim)
- User journeys (onboard → use → reward)

## Slot fit

| Canvas | Slot | Orientation | Notes |
|---|---|---|---|
| bento-box | card-wide (`1/-1`) | horizontal | 3 steps fit |
| bento-box | card-tall | vertical | 4-7 steps stacked |
| editorial | body-column | vertical | 4-6 step inline figure |
| dashboard | panel-large (w-12) | horizontal | Process across the panel |
| poster | centerpiece | horizontal or vertical | The mechanism is the hero |

## Required elements

`connectors.md` (step-connector, arrows), `text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md` for per-step metrics.

## Horizontal pattern (3 steps)

```html
<div class="flow-h">
  <div class="step-h">
    <div class="step-num">01</div>
    <h3 class="card-title">Stake</h3>
    <p class="body">Deposit tokens into the contract.</p>
  </div>
  <div class="arrow-h" aria-hidden="true"></div>
  <div class="step-h">
    <div class="step-num">02</div>
    <h3 class="card-title">Earn</h3>
    <p class="body">Accrue rewards over the vesting window.</p>
  </div>
  <div class="arrow-h" aria-hidden="true"></div>
  <div class="step-h">
    <div class="step-num">03</div>
    <h3 class="card-title">Claim</h3>
    <p class="body">Withdraw accrued rewards any time.</p>
  </div>
</div>

<style>
.flow-h {
  display: grid;
  grid-template-columns: 1fr auto 1fr auto 1fr;
  align-items: start;
  gap: 16px;
}
.step-h {
  padding: 16px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; gap: 8px;
}
.step-num {
  font: 400 32px/1 var(--font-display);
  color: var(--accent-1);
}
.arrow-h {
  align-self: center;
  width: 32px; height: 2px;
  background: color-mix(in srgb, var(--accent-1) 60%, transparent);
  position: relative;
}
.arrow-h::after {
  content: '';
  position: absolute; right: -2px; top: -4px;
  border: 5px solid transparent;
  border-left-color: color-mix(in srgb, var(--accent-1) 60%, transparent);
}
</style>
```

## Vertical pattern (4+ steps)

```html
<div class="flow-v">
  <div class="step">
    <div class="step-num">01</div>
    <div class="step-body">
      <h3 class="card-title">Stake</h3>
      <p class="body">Deposit tokens into the contract.</p>
    </div>
  </div>
  <div class="step-line"></div>
  <div class="step">…</div>
  <!-- repeat -->
</div>

<style>
.flow-v { display: flex; flex-direction: column; gap: 0; }
.step {
  display: grid;
  grid-template-columns: 48px 1fr;
  gap: 14px;
  padding: 12px 0;
}
.step-connector {
  margin-left: 23px;
  width: 2px; height: 32px;
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 60%, transparent),
    color-mix(in srgb, var(--accent-1) 30%, transparent));
}
</style>
```

## Optional per-step metric

```html
<div class="step">
  <div class="step-num">01</div>
  <div class="step-body">
    <h3 class="card-title">Stake</h3>
    <p class="body">Deposit tokens into the contract.</p>
  </div>
  <div class="step-stat">
    <span class="metric-value">15%</span>
    <span class="metric-label">APR</span>
  </div>
</div>
```

Adjust grid: `grid-template-columns: 48px 1fr auto;`

## Composition rules

- Sequential only — never branch into parallel paths in this snippet (use `flowchart` for branches).
- Step numbers always present (`01, 02, 03`). Never just titles without ordering.
- Connectors lead the eye in reading direction.
- Max 8 steps. Past that, split into two phases (each its own flow).
- One sentence of body per step — restructure if more is needed.

## Anti-patterns

- Skipped step numbers.
- Decorative arrows without semantic meaning.
- Multi-paragraph body inside a step.

## File: references/snippets/pyramid.md

# Pyramid Snippet

Stacked tiers with implied scale hierarchy. Wider at base, narrower at top (or inverted). "Foundation → peak" metaphor.

## When to use

- Maturity levels (foundation → intermediate → advanced)
- Market segmentation (TAM → SAM → SOM, inverted)
- Needs hierarchy (basics → growth → self-actualization)
- Token holder tiers (holders → stakers → governors)
- Reward tiers, rank ladders

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — pyramid is portrait-leaning hero |
| bento-box | card-tall | Vertical pyramid as a tall sidebar |
| editorial | sidebar | Mini pyramid as supporting visual |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md` for per-tier counts.

## HTML pattern (CSS clip-path trapezoids stacked)

```html
<div class="pyramid">
  <div class="ptier" style="--width: 40; --shade: 100%;">
    <div class="ptier-bar"></div>
    <div class="ptier-meta">
      <div class="ptier-title">Governors</div>
      <div class="ptier-count">~250</div>
    </div>
  </div>
  <div class="ptier" style="--width: 65; --shade: 65%;">
    <div class="ptier-bar"></div>
    <div class="ptier-meta">
      <div class="ptier-title">Stakers</div>
      <div class="ptier-count">~4,200</div>
    </div>
  </div>
  <div class="ptier" style="--width: 100; --shade: 35%;">
    <div class="ptier-bar"></div>
    <div class="ptier-meta">
      <div class="ptier-title">Holders</div>
      <div class="ptier-count">~48,000</div>
    </div>
  </div>
</div>

<style>
.pyramid { display: flex; flex-direction: column; gap: 4px; }
.ptier {
  display: grid;
  grid-template-columns: 1fr 220px;
  gap: 16px; align-items: center;
}
.ptier-bar {
  height: 64px;
  width: calc(var(--width) * 1%);
  margin: 0 auto;
  /* mono-accent shade ladder per parts-of-a-whole rule (see charts.md) */
  background: color-mix(in srgb, var(--accent-1) var(--shade), var(--canvas));
  clip-path: polygon(10% 0, 90% 0, 100% 100%, 0 100%);
}
.ptier:first-child .ptier-bar {
  clip-path: polygon(25% 0, 75% 0, 100% 100%, 0 100%);
  box-shadow: 0 0 24px color-mix(in srgb, var(--accent-1) 25%, transparent);
}
.ptier-title {
  font: 700 16px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--text-primary);
}
.ptier-count {
  font: 400 22px/1 var(--font-display);
  color: var(--accent-1);
  font-variant-numeric: tabular-nums;
}
</style>
```

## Inverted variant

For TAM/SAM/SOM (narrowing-at-bottom), set `flex-direction: column-reverse;` and adjust clip-paths. Note: this overlaps with `funnel` — prefer funnel when there's an explicit conversion narrative.

## Composition rules

- 3-5 tiers standard. 6+ tiers stack too thin.
- Widths monotonic — each tier wider (or narrower) than the previous.
- Counts or %s on every tier. Pyramid without scale is meaningless.
- Per-tier body on the side, not inside the trapezoid (text inside gets clipped).
- Top tier is special: stronger color, slight glow.

## Anti-patterns

- Roughly equal widths → pyramid metaphor breaks. Use list.
- 6+ tiers.
- Long labels inside trapezoids (clipping). Side-label always.

## File: references/snippets/quadrant.md

# Quadrant (2×2) Snippet

Two-axis matrix with 4 labeled cells. The "consultant special" — positioning, strategy, risk profile. One cell is focal; the other three are referenced.

## When to use

- Positioning map ("speed × safety", "cost × scale", "yield × risk")
- Strategy classification (2×2 against two axes)
- Portfolio breakdown (BCG growth × share)
- Risk register (likelihood × impact)

## When NOT to use

- > 4 real categories → use `comparison` or `grid-cards`.
- Categorical axes (not continuous/polar) → it's a table, use `comparison`.
- Plotting many items inside cells → use scatter chart inside `statistical`.

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — quadrant wants square space + focal hierarchy |
| bento-box | card-tall (square) | Compact 2×2 |
| editorial | body-column | Inline figure |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `connectors.md` (axis arrows). Optional `data-widgets.md`, `annotation.md`.

## HTML pattern

```html
<div class="quadrant">
  <span class="q-y-label">{y-axis high →}</span>
  <span class="q-x-label">{x-axis high →}</span>

  <div class="q-axis q-axis-y"></div>
  <div class="q-axis q-axis-x"></div>

  <div class="q-cell q-cell-tl role-secondary">
    <h3 class="q-cell-title">Niche specialists</h3>
    <p class="body">Short descriptor.</p>
  </div>
  <div class="q-cell q-cell-tr role-focal">
    <h3 class="q-cell-title">Category leaders</h3>
    <p class="body">Short descriptor.</p>
  </div>
  <div class="q-cell q-cell-bl role-secondary">
    <h3 class="q-cell-title">Laggards</h3>
    <p class="body">Short descriptor.</p>
  </div>
  <div class="q-cell q-cell-br role-primary">
    <h3 class="q-cell-title">Fast followers</h3>
    <p class="body">Short descriptor.</p>
  </div>
</div>

<style>
.quadrant {
  position: relative;
  display: grid;
  grid-template-columns: 1fr 1fr;
  grid-template-rows: 1fr 1fr;
  gap: 16px;
  padding: 32px 32px 32px 56px;
  min-height: 480px;
}
.q-axis { position: absolute; background: color-mix(in srgb, var(--text-muted) 60%, transparent); }
.q-axis-x { left: 48px; right: 0; bottom: 24px; height: 1px; }
.q-axis-y { left: 48px; top: 0; bottom: 24px; width: 1px; }
.q-axis-x::after, .q-axis-y::after {
  content: ''; position: absolute; border: 4px solid transparent;
}
.q-axis-x::after {
  right: -2px; top: 50%;
  border-left-color: color-mix(in srgb, var(--text-muted) 60%, transparent);
  transform: translateY(-50%);
}
.q-axis-y::after {
  left: 50%; top: -2px;
  border-bottom-color: color-mix(in srgb, var(--text-muted) 60%, transparent);
  transform: translateX(-50%);
}
.q-x-label, .q-y-label {
  position: absolute;
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--text-muted);
}
.q-x-label { right: 8px; bottom: 4px; }
.q-y-label { left: 32px; top: 4px; transform: rotate(-90deg); transform-origin: left top; }
.q-cell { padding: 20px; display: flex; flex-direction: column; gap: 8px; }
.q-cell-title {
  font: 700 14px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.05em;
  color: var(--text-primary);
  margin: 0;
}
</style>
```

## Composition rules

- One `.role-focal` cell per quadrant. The other three are `.role-primary` or `.role-secondary`. Never two focals.
- Axis labels: one short phrase each. "High yield", "High risk" — not full sentences.
- Never use arrow glyphs in label text (the axis line carries the arrow).
- 4px grid alignment.
- If cells need more than 2 sentences of detail, promote to a strip below the matrix — don't cram inside cells.

## Anti-patterns

- Color-coding all four cells differently — use roles, not a 4-color palette.
- Tilting / isometric projection — flat, rectangular, clean.
- Tiny charts inside cells (limit: 1 KPI + descriptor; more → use `kpi-panel-grid`).
- Quadrant when axes have no natural high/low gradient — that's `comparison`.

## File: references/snippets/roadmap.md

# Roadmap Snippet

Forward-looking phased plan with status semantics. Unlike `timeline` (neutral past/future), roadmap is anticipatory — *what's shipping next*.

## When to use

- Project roadmap (Q1/Q2/Q3 shipping schedule)
- Product release plan
- Season or epoch plan
- Post-launch rollout

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | card-wide (`1/-1`) | Horizontal phases, full-bleed |
| editorial | body-column | Inline figure between paragraphs |
| dashboard | panel-large (w-12) | Phase grid across the panel |
| poster | centerpiece | Roadmap as the hero (3-5 phases) |

## Required elements

`connectors.md`, `text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md`.

## Horizontal phase pattern

```html
<div class="roadmap-h">
  <div class="phase shipped">
    <div class="phase-header">
      <span class="phase-label">Q1 2026</span>
      <span class="phase-status">Shipped</span>
    </div>
    <h3 class="card-title">Foundation</h3>
    <ul class="phase-features">
      <li><i class="ph-bold ph-check-circle"></i>Testnet launch</li>
      <li><i class="ph-bold ph-check-circle"></i>Core SDK v1</li>
      <li><i class="ph-bold ph-check-circle"></i>Block explorer</li>
    </ul>
  </div>

  <div class="phase active">
    <div class="phase-header">
      <span class="phase-label">Q2 2026</span>
      <span class="phase-status">In progress</span>
    </div>
    <h3 class="card-title">Mainnet</h3>
    <ul class="phase-features">
      <li><i class="ph-bold ph-arrow-right"></i>Validator onboarding</li>
      <li><i class="ph-bold ph-arrow-right"></i>Bridge v1</li>
      <li><i class="ph-bold ph-circle"></i>Governance portal</li>
    </ul>
  </div>

  <div class="phase">
    <div class="phase-header">
      <span class="phase-label">Q3 2026</span>
      <span class="phase-status">Planned</span>
    </div>
    <h3 class="card-title">Ecosystem</h3>
    <ul class="phase-features">
      <li><i class="ph-bold ph-circle"></i>Grants program</li>
      <li><i class="ph-bold ph-circle"></i>Mobile SDK</li>
    </ul>
  </div>
</div>

<style>
.roadmap-h {
  display: grid;
  grid-template-columns: repeat(var(--phase-count, 3), 1fr);
  gap: var(--gap-card);
}
.phase {
  padding: 16px;
  border-radius: var(--radius-card);
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 15%, transparent),
      color-mix(in srgb, var(--accent-1) 30%, transparent)) border-box;
  border: 1px solid transparent;
  display: flex; flex-direction: column; gap: 8px;
}
.phase.shipped { opacity: 0.7; }
.phase.active {
  background:
    linear-gradient(var(--elevated), var(--elevated)) padding-box,
    linear-gradient(135deg, var(--accent-1), var(--accent-2)) border-box;
  box-shadow: 0 0 24px color-mix(in srgb, var(--accent-1) 15%, transparent);
}
.phase-header { display: flex; justify-content: space-between; align-items: baseline; }
.phase-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--accent-1);
}
.phase-status {
  font: 400 10px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--text-muted);
}
.phase-features { list-style: none; padding: 0; margin: 0; display: flex; flex-direction: column; gap: 6px; }
.phase-features li {
  display: flex; align-items: center; gap: 8px;
  font: 400 13px/1.3 var(--font-body);
  color: var(--text-secondary);
}
.phase-features .ph-check-circle { color: var(--positive); }
.phase-features .ph-arrow-right { color: var(--accent-1); }
.phase-features .ph-circle { color: var(--text-muted); }
</style>
```

## Vertical variant

Stack phases vertically using the timeline-v spine pattern, with each `.tv-body` containing a phase card.

## Status semantics

| Status | Icon | Visual |
|---|---|---|
| Shipped | `ph-check-circle` (positive green) | Card at 70% opacity |
| Active | `ph-arrow-right` (accent-1) | Card with glow + strong border |
| Planned | `ph-circle` (text-muted) | Card full opacity, no glow |
| Blocked | `ph-warning` (negative) | Card with negative-tint border |

## Composition rules

- Shipped phases dimmed — past work is context. Active gets the glow.
- Phase labels always have a date, even approximate ("Q3 2026").
- 3-5 features per phase max.
- Status must be honest. Slipped feature → move to later phase or mark blocked.
- 3-5 phases ideal. 6+ feels speculative; chunk into epochs.

## Anti-patterns

- Painting every future phase green (calibration loss).
- Specific dates on far-future work (anything past Q2+3 of current year).
- Using roadmap for retrospective content — that's `timeline`.

## File: references/snippets/sankey-flow.md

# Snippet: Sankey Flow

**Pattern:** Left-to-right flow diagram where link width encodes transferred value between named nodes. Shows where resources go and how much.

**Best for:** Token emission flows, protocol money flows, treasury allocation breakdowns, user-to-product funnels with value transfer (3–12 nodes, 3–16 links).

**Not for:** Sequential process steps without value transfer (use `process-flow`). Hierarchical trees (use `hierarchical`). Cyclical loops (use `circular-flow`).

**Canvas fit:** poster (centerpiece), bento-box (card-wide), dashboard (panel-large)

**Density cap:** 12 nodes max, 16 links max. Beyond that, links overlap illegibly.

---

## Required elements

`text.md`, `layout.md`, `decorative.md`. Optional `data-widgets.md` (per-link value chips), `icons.md` (node-lane category markers), `annotation.md` (leader lines to the largest flow). Also requires D3 v7 + d3-sankey CDN scripts — see below.

---

## CDN requirement

```html
<!-- Both required. D3 first. -->
<script src="https://cdn.jsdelivr.net/npm/d3@7/dist/d3.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/d3-sankey@0.12/dist/d3-sankey.min.js"></script>
```

---

## Data shape

Pass nodes and links as inline JSON in the script block. Link `value` is a raw number — the layout scales widths proportionally, so units are arbitrary (%, $, tokens, users).

```json
{
  "nodes": [
    { "id": "Emission" },
    { "id": "Staking Rewards" },
    { "id": "Treasury" },
    { "id": "Team" },
    { "id": "Ecosystem Grants" }
  ],
  "links": [
    { "source": "Emission", "target": "Staking Rewards", "value": 45 },
    { "source": "Emission", "target": "Treasury",        "value": 30 },
    { "source": "Emission", "target": "Team",            "value": 15 },
    { "source": "Treasury", "target": "Ecosystem Grants","value": 20 }
  ]
}
```

---

## Full pattern

```html
<!-- Requires D3 + d3-sankey in <head> -->
<div class="snippet-sankey">
  <svg id="sankey-1" style="width: 100%; display: block;"></svg>
</div>

<style>
.snippet-sankey {
  width: 100%;
  padding: var(--pad-container);
}
.sankey-node rect {
  rx: 4px;
}
.sankey-label {
  font-family: var(--font-body);
  font-weight: 700;
  font-size: 12px;
  fill: var(--text-primary);
  letter-spacing: 0.03em;
}
.sankey-value {
  font-family: var(--font-body);
  font-weight: 400;
  font-size: 11px;
  fill: var(--text-muted);
}
</style>

<script>
document.addEventListener('DOMContentLoaded', function() {
  function resolveColor(v) {
    const c = document.createElement('canvas'); c.width = c.height = 1;
    const x = c.getContext('2d'); x.fillStyle = v; x.fillRect(0,0,1,1);
    const [r,g,b] = x.getImageData(0,0,1,1).data;
    return { rgb: `rgb(${r},${g},${b})`, rgba: a => `rgba(${r},${g},${b},${a})` };
  }
  const root = getComputedStyle(document.documentElement);
  const c1 = resolveColor(root.getPropertyValue('--accent-1').trim());
  const c2 = resolveColor(root.getPropertyValue('--accent-2').trim());
  const panel = resolveColor(root.getPropertyValue('--panel').trim());

  // --- DATA: replace with actual values ---
  const graphData = {
    nodes: [
      { id: 'Emission' },
      { id: 'Staking Rewards' },
      { id: 'Treasury' },
      { id: 'Team' },
      { id: 'Ecosystem Grants' },
    ],
    links: [
      { source: 'Emission', target: 'Staking Rewards', value: 45 },
      { source: 'Emission', target: 'Treasury',        value: 30 },
      { source: 'Emission', target: 'Team',            value: 15 },
      { source: 'Treasury', target: 'Ecosystem Grants',value: 20 },
    ]
  };
  // --- END DATA ---

  const svgEl = document.getElementById('sankey-1');
  const W = svgEl.parentElement.clientWidth || 800;
  const H = Math.max(320, Math.round(W * 0.45));
  svgEl.setAttribute('width', W);
  svgEl.setAttribute('height', H);
  svgEl.setAttribute('viewBox', `0 0 ${W} ${H}`);

  const { sankey, sankeyLinkHorizontal, sankeyLeft } = d3;
  const layout = sankey()
    .nodeId(d => d.id)
    .nodeWidth(16)
    .nodePadding(24)
    .nodeAlign(sankeyLeft)
    .extent([[24, 16], [W - 24, H - 16]]);

  // Deep-clone data so d3-sankey can mutate it
  const graph = layout({
    nodes: graphData.nodes.map(d => Object.assign({}, d)),
    links: graphData.links.map(d => Object.assign({}, d)),
  });

  const svg = d3.select(svgEl);

  // Gradient defs for links
  const defs = svg.append('defs');
  graph.links.forEach((link, i) => {
    const grad = defs.append('linearGradient')
      .attr('id', `sk-grad-${i}`)
      .attr('gradientUnits', 'userSpaceOnUse')
      .attr('x1', link.source.x1).attr('x2', link.target.x0);
    grad.append('stop').attr('offset', '0%').attr('stop-color', c1.rgb).attr('stop-opacity', 0.55);
    grad.append('stop').attr('offset', '100%').attr('stop-color', c2.rgb).attr('stop-opacity', 0.55);
  });

  // Links
  svg.append('g').attr('fill', 'none')
    .selectAll('path')
    .data(graph.links).join('path')
    .attr('d', sankeyLinkHorizontal())
    .attr('stroke', (d, i) => `url(#sk-grad-${i})`)
    .attr('stroke-width', d => Math.max(1, d.width));

  // Nodes
  const nodeGroup = svg.append('g')
    .selectAll('g').data(graph.nodes).join('g')
    .attr('class', 'sankey-node');

  nodeGroup.append('rect')
    .attr('x', d => d.x0).attr('y', d => d.y0)
    .attr('width',  d => d.x1 - d.x0)
    .attr('height', d => d.y1 - d.y0)
    .attr('rx', 4)
    .attr('fill', (d, i) => i === 0 ? c1.rgb : panel.rgb)
    .attr('stroke', c1.rgb)
    .attr('stroke-width', 1.5)
    .attr('stroke-opacity', 0.6);

  // Labels: left of left-edge nodes, right of all others
  nodeGroup.append('text')
    .attr('class', 'sankey-label')
    .attr('x', d => d.x0 < W / 2 ? d.x1 + 8 : d.x0 - 8)
    .attr('y', d => (d.y0 + d.y1) / 2)
    .attr('dy', '-0.2em')
    .attr('text-anchor', d => d.x0 < W / 2 ? 'start' : 'end')
    .text(d => d.id);

  nodeGroup.append('text')
    .attr('class', 'sankey-value')
    .attr('x', d => d.x0 < W / 2 ? d.x1 + 8 : d.x0 - 8)
    .attr('y', d => (d.y0 + d.y1) / 2)
    .attr('dy', '1em')
    .attr('text-anchor', d => d.x0 < W / 2 ? 'start' : 'end')
    .text(d => `${d.value}`);

  svgEl.dataset.canvasReady = 'true';
});
</script>
```

---

## Rules

- Never label link widths with raw pixel values — always show the source data unit (%, tokens, $).
- Node label position alternates: source-side nodes label to the right, sink-side nodes to the left. Never overlap a label with a link.
- Maximum 2 accent colors for nodes. Source nodes use accent-1; intermediate and sink nodes use panel background with accent-1 stroke.
- If total values at the source don't match total values at the sink (partial flows), that's valid — d3-sankey handles unbalanced graphs.
- Never use sankey for time-series data. Use a line or area chart instead.

## File: references/snippets/stat-spotlight.md

# Stat Spotlight Snippet

Single hero metric with sparkline and delta indicator. Used when one number deserves full visual weight with trend context. The single-metric counterpart to the multi-KPI `statistical` snippet.

## When to use

- One metric dominates the section's message (DAU, TVL, revenue, supply)
- The trend matters as much as the value (sparkline required)
- A delta vs a reference period adds meaning (+34% WoW)

Do NOT use for 3+ metrics side-by-side — use `statistical` instead.

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | hero | Full-bleed hero spotlight |
| bento-box | card-span-2 | Wide card, center-aligned |
| bento-box | card-1 | Single cell — value only, compact sparkline |
| dashboard | kpi-hero | Top-left feature metric |
| poster | header-strip | Dominant metric above the centerpiece |

## Required elements

`data-widgets.md`, `sparklines.md`, `text.md`. Optional `callout-card.md` (folded-corner emphasis frame for the spotlighted metric).

## HTML pattern

```html
<div class="stat-spotlight">
  <div class="stat-spotlight-label">DAILY ACTIVE USERS</div>
  <div class="stat-spotlight-value">1.2M</div>
  <div class="stat-spotlight-row">
    <!-- sparkline from sparklines.md -->
    <svg class="sparkline sparkline-area"
         data-values="820000,890000,940000,870000,1010000,1080000,1150000,1200000"
         data-color="positive"
         width="140" height="40"
         viewBox="0 0 140 40"
         preserveAspectRatio="none">
    </svg>
    <!-- delta badge -->
    <span class="stat-delta stat-delta-up">
      <i class="ph-bold ph-trend-up" aria-hidden="true"></i>
      +34% vs last month
    </span>
  </div>
  <!-- optional: subtitle context -->
  <div class="stat-spotlight-sub">Peak: 1.4M on May 12</div>
</div>

<style>
.stat-spotlight {
  display: flex;
  flex-direction: column;
  gap: 12px;
  padding: 28px;
  background: var(--panel);
  border-radius: var(--radius-card, 10px);
  border: 1px solid transparent;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
}

.stat-spotlight-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.10em;
  color: var(--text-muted);
}

.stat-spotlight-value {
  font: 400 64px/1 var(--font-display);
  letter-spacing: 0.02em;
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
  line-height: 1;
}

.stat-spotlight-row {
  display: flex;
  align-items: center;
  gap: 16px;
}

.stat-delta {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font: 700 14px/1 var(--font-body);
  font-variant-numeric: tabular-nums;
}
.stat-delta-up   { color: var(--positive, #00D018); }
.stat-delta-down { color: var(--negative, #D0002D); }
.stat-delta-flat { color: var(--text-secondary); }

.stat-spotlight-sub {
  font: 400 12px/1 var(--font-body);
  color: var(--text-muted);
}
</style>
```

## Compact variant (single bento cell)

When placed in a 1-cell bento slot, reduce font sizes and use a compact sparkline:

```html
<div class="stat-spotlight stat-spotlight-compact">
  <div class="stat-spotlight-label">TVL</div>
  <div class="stat-spotlight-value" style="font-size: 48px;">$42M</div>
  <div class="stat-spotlight-row">
    <svg class="sparkline sparkline-line"
         data-values="28,32,36,30,38,40,42"
         data-color="positive"
         width="100" height="32"
         viewBox="0 0 100 32"
         preserveAspectRatio="none">
    </svg>
    <span class="stat-delta stat-delta-up">+18%</span>
  </div>
</div>

<style>
.stat-spotlight-compact { padding: 20px; gap: 8px; }
.stat-spotlight-compact .stat-spotlight-value { font-size: 48px; }
</style>
```

## Monospace / terminal variant

For terminal and forge themes, replace display font and adjust sizes:

```css
.stat-spotlight-value {
  font: 700 52px/1 monospace;
  letter-spacing: -0.02em;
  color: #79C0FF; /* terminal: blue for values */
}
.stat-spotlight-label {
  font-family: monospace;
  color: #8B949E; /* terminal: gray for comments */
}
.stat-spotlight {
  background: #161B22;
  border: 1px solid #30363D;
  border-radius: 0;
}
```

## Sparkline wiring

The `<svg>` elements are rendered by the sparklines.md JS block — include that script on the same page. `data-canvas-ready="true"` is set automatically by the sparkline renderer.

## Delta sign conventions

| Value | Class | Icon |
|---|---|---|
| Positive change | `stat-delta-up` | `ph-trend-up` |
| Negative change | `stat-delta-down` | `ph-trend-down` |
| No change / flat | `stat-delta-flat` | `ph-minus` |

Always show the sign explicitly: `+18%`, `-3.2%`. Never a bare number for a delta.

## Composition rules

- One metric per spotlight. If two metrics need equal hero treatment, use two spotlight cards side by side in a 2-col bento layout, not a single spotlight with two values.
- The sparkline carries the trend story — it must be present if the delta is shown. A delta without a sparkline is just a number with a percent sign.
- Label is above the value. Delta row is below the value. Subtitle (if any) is at the bottom.
- No animated number counter on the value — the sparkline provides motion context; stacking both is visual noise.

## Anti-patterns

- Chart.js for the sparkline — too heavy; use the inline SVG from `sparklines.md`
- More than one metric per spotlight — use `statistical` snippet
- Delta label without explicit sign (+/-) — always include the sign
- Sparkline with axes or labels — it ceases to be a sparkline

## File: references/snippets/statistical.md

# Statistical Snippet

Hero KPI strip plus a single primary chart. Use when 3-6 headline numbers anchor the section, with a chart for distribution or trend.

## When to use

- Tokenomics distribution (KPIs + donut/bar)
- Protocol stats / ecosystem metrics
- Any section where 3-6 KPIs and one hero chart are the core payload

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | hero (KPIs only, no chart) | KPI strip inline with hero title |
| bento-box | card-wide (`1/-1`) | KPI strip + chart in one full-bleed card |
| editorial | body-column | Inline figure with KPIs + small chart |
| dashboard | full kpi-row | KPI strip is the row; chart goes in panel below |
| poster | header-strip | KPIs only, before centerpiece |
| poster | support-card | Single KPI breakdown card |

## Required elements

`charts.md`, `data-widgets.md`, `text.md`, `layout.md`, `decorative.md`

## KPI strip pattern

```html
<section class="kpi-strip" style="--kpi-count: 4;">
  <div class="kpi-card">
    <span class="kpi-value">$42M</span>
    <span class="kpi-label">TVL</span>
  </div>
  <!-- 3-6 .kpi-card cells -->
</section>

<style>
.kpi-strip {
  display: grid;
  grid-template-columns: repeat(var(--kpi-count, 4), 1fr);
  gap: var(--gap-card);
}
.kpi-card {
  padding: 16px;
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--accent-1) 18%, transparent);
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; gap: 4px;
}
.kpi-value {
  font: 400 36px/1 var(--font-display);
  letter-spacing: 0.02em;
  color: var(--text-primary);
}
.kpi-label {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--text-muted);
}
</style>
```

## Chart-with-legend pattern (donut variant)

```html
<div class="grid-2-asym">
  <!-- chart: donut from charts.md (60% width) -->
  <div class="chart-donut">…</div>
  <!-- legend: stacked rows (40% width) -->
  <div class="legend-stack">
    <div class="legend-row">
      <span class="legend-swatch" style="background: var(--accent-1);"></span>
      <span class="legend-label">Community</span>
      <span class="legend-value">30%</span>
    </div>
    <!-- repeat -->
  </div>
</div>

<style>
.grid-2-asym { display: grid; grid-template-columns: 60% 40%; gap: 24px; align-items: center; }
.legend-stack { display: flex; flex-direction: column; gap: 8px; }
.legend-row {
  display: grid;
  grid-template-columns: 16px 1fr auto;
  gap: 10px; align-items: center;
}
.legend-swatch { width: 12px; height: 12px; border-radius: 3px; }
.legend-label { font: 600 12px/1 var(--font-body); color: var(--text-primary); }
.legend-value { font: 700 12px/1 var(--font-body); color: var(--accent-1); }
</style>
```

## Adaptation rules

| Data | Response |
|---|---|
| 3 KPIs | `--kpi-count: 3`, larger chart |
| 4-5 KPIs | `--kpi-count: 4`, drop 5th into supporting card |
| 6+ KPIs | Two rows OR drop lowest-priority |
| 3-5 chart segments | Pie + legend (donut only on request) |
| 2 or 6-8 chart segments | Horizontal segmented bar full-width, legend below |
| Any segment > 75% | Segmented bar |

## Composition rules

- KPI values use display font; labels use body font uppercase.
- One chart per section, max. If two are needed, split into two snippets.
- Legend always paired with chart, never floating.
- Numbers must be either real or clearly placeholder (`{value}`) — never invented.

## Anti-patterns

- All-equal-weight KPIs with no hierarchy → bold the most important value 1.2× larger.
- Donut for > 8 segments → unreadable; switch to bar.
- Pie chart with one segment > 75% → use a bar with a delta call-out instead.

## File: references/snippets/step-connector.md

# Step Connector Snippet

Numbered linear sequence with visual emphasis on the connections between steps. Used for onboarding flows, protocol phases, and process sequences where the path between steps matters as much as the steps themselves.

Different from `process-flow`: process-flow uses icons and may branch. Step-connector uses number badges and emphasizes the spine connecting steps. No decision nodes.

## When to use

- Onboarding sequences (Step 1, Step 2, Step 3)
- Protocol phases or epochs (strictly ordered, no branching)
- Setup or installation sequences
- Claim / unlock / milestone flows

Do NOT use when:
- Steps can be skipped or reordered (not a sequence)
- There are decision branches (use `flowchart`)
- Steps have complex internal structure (use `swimlane`)

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| bento-box | card-wide (`1/-1`) | Horizontal strip, all steps in one row |
| bento-box | card-span-3 | Horizontal 3-5 steps |
| editorial | body-column | Vertical layout preferred |
| poster | centerpiece | Horizontal or vertical, max 5 steps |
| dashboard | panel | Vertical compact, 3-4 steps |

## Density cap

3-7 steps. Beyond 7, split into two sequences (Phase 1 / Phase 2).

## Required elements

`connectors.md`, `badges.md`, `text.md`

## HTML pattern — horizontal (default)

```html
<div class="step-connector step-connector-h">
  <div class="step-item">
    <div class="step-badge">1</div>
    <div class="step-content">
      <div class="step-title">Connect Wallet</div>
      <div class="step-body">Link your wallet to the protocol dashboard.</div>
    </div>
  </div>
  <div class="step-line" aria-hidden="true"></div>
  <div class="step-item">
    <div class="step-badge">2</div>
    <div class="step-content">
      <div class="step-title">Stake Tokens</div>
      <div class="step-body">Deposit a minimum of 100 tokens to enter the pool.</div>
    </div>
  </div>
  <div class="step-line" aria-hidden="true"></div>
  <div class="step-item">
    <div class="step-badge">3</div>
    <div class="step-content">
      <div class="step-title">Earn Rewards</div>
      <div class="step-body">Rewards accrue daily and can be claimed at any time.</div>
    </div>
  </div>
</div>

<style>
.step-connector-h {
  display: flex;
  align-items: flex-start;
  gap: 0;
}

.step-connector-h .step-item {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
  flex: 1;
  text-align: center;
}

.step-badge {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: var(--accent-1);
  color: var(--on-accent, #0F1115);
  display: flex;
  align-items: center;
  justify-content: center;
  font: 700 15px/1 var(--font-body);
  flex-shrink: 0;
  position: relative;
  z-index: 1;
}

.step-connector-h .step-line {
  flex: 0 0 auto;
  width: 60px;
  height: 2px;
  background: color-mix(in srgb, var(--accent-1) 40%, transparent);
  margin-top: 17px; /* vertically center on badge */
  position: relative;
}

/* Arrow tip on connector line */
.step-connector-h .step-line::after {
  content: '';
  position: absolute;
  right: -1px;
  top: 50%;
  transform: translateY(-50%);
  border: 5px solid transparent;
  border-left-color: color-mix(in srgb, var(--accent-1) 50%, transparent);
  border-right: none;
}

.step-title {
  font: 700 13px/1.2 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  color: var(--text-primary);
}

.step-body {
  font: 400 12px/1.5 var(--font-body);
  color: var(--text-secondary);
  max-width: 160px;
}
</style>
```

## HTML pattern — vertical

```html
<div class="step-connector step-connector-v">
  <div class="step-v-item">
    <div class="step-v-left">
      <div class="step-badge">1</div>
      <div class="step-v-spine" aria-hidden="true"></div>
    </div>
    <div class="step-content">
      <div class="step-title">Connect Wallet</div>
      <div class="step-body">Link your wallet to the protocol dashboard.</div>
    </div>
  </div>
  <div class="step-v-item">
    <div class="step-v-left">
      <div class="step-badge">2</div>
      <div class="step-v-spine" aria-hidden="true"></div>
    </div>
    <div class="step-content">
      <div class="step-title">Stake Tokens</div>
      <div class="step-body">Deposit a minimum of 100 tokens to enter the pool.</div>
    </div>
  </div>
  <div class="step-v-item step-v-last">
    <div class="step-v-left">
      <div class="step-badge">3</div>
      <!-- no spine on last item -->
    </div>
    <div class="step-content">
      <div class="step-title">Earn Rewards</div>
      <div class="step-body">Rewards accrue daily and can be claimed at any time.</div>
    </div>
  </div>
</div>

<style>
.step-connector-v { display: flex; flex-direction: column; }

.step-v-item {
  display: flex;
  gap: 16px;
  align-items: flex-start;
}

.step-v-left {
  display: flex;
  flex-direction: column;
  align-items: center;
  flex-shrink: 0;
}

.step-v-spine {
  width: 2px;
  flex: 1;
  min-height: 28px;
  background: color-mix(in srgb, var(--accent-1) 40%, transparent);
  margin-top: 4px;
}

.step-connector-v .step-content {
  padding-bottom: 24px;
}

.step-v-last .step-content { padding-bottom: 0; }
</style>
```

## Theme: terminal / forge / ash (square badges)

Replace circle badge with hard square. Monospace text throughout.

```css
/* Terminal/Forge/Ash square badge override */
.step-badge {
  border-radius: 0;        /* hard square */
  background: var(--accent-1);
  font-family: monospace;
  font-size: 14px;
}

/* Terminal: green badge */
.terminal-theme .step-badge { background: #3FB950; color: #0D1117; }
/* Forge: ember badge */
.forge-theme .step-badge { background: #E07B20; color: #0F0A04; }
/* Ash: gray badge */
.ash-theme .step-badge { background: #D0D0D0; color: #0E0E0E; }

/* Terminal connector line */
.terminal-theme .step-v-spine,
.terminal-theme .step-connector-h .step-line {
  background: #30363D;
}

/* Remove arrow tip in terminal (no rounded decoration) */
.terminal-theme .step-connector-h .step-line::after { display: none; }
```

## Active / completed step states

When the sequence shows progress (some steps done, one current):

```html
<div class="step-badge step-done">1</div>   <!-- completed -->
<div class="step-badge step-active">2</div> <!-- current step -->
<div class="step-badge step-pending">3</div> <!-- not yet -->

<style>
.step-done {
  background: color-mix(in srgb, var(--accent-1) 20%, transparent);
  border: 1px solid color-mix(in srgb, var(--accent-1) 40%, transparent);
  color: var(--accent-1);
}
.step-active {
  background: var(--accent-1);
  color: var(--on-accent, #0F1115);
  box-shadow: 0 0 0 3px color-mix(in srgb, var(--accent-1) 20%, transparent);
}
.step-pending {
  background: color-mix(in srgb, var(--text-muted) 15%, transparent);
  border: 1px solid color-mix(in srgb, var(--text-muted) 30%, transparent);
  color: var(--text-muted);
}
</style>
```

## Composition rules

- Number badges always show ordinal numbers (1, 2, 3) — never icons, letters, or bullets.
- One connector line between each consecutive pair of steps. Connector thickness: 2px.
- In horizontal layout, badge centers vertically align with the connector line.
- In vertical layout, the spine starts at the badge bottom and ends at the next badge top.
- No decision diamond, no branch — if the sequence branches, switch to `flowchart`.

## Anti-patterns

- Icons replacing numbers — defeats the sequential numbered purpose
- More than 7 steps in one connector sequence
- Decision branches or conditional paths — use `flowchart`
- Connector lines thicker than 2px — dominates over badge hierarchy
- Horizontal layout with more than 5 steps — labels become too narrow; switch to vertical

## File: references/snippets/swimlane.md

# Swimlane Snippet

Process broken across multiple actors / systems. Horizontal lanes, one actor per lane, time flowing left → right. Use when handoffs matter as much as the steps.

## When to use

- Multi-party protocols (user → frontend → wallet → contract → oracle)
- Cross-functional processes (product → design → eng → QA → release)
- Request/response choreographies
- Token flows where multiple contracts interact

## When NOT to use

- Linear single-actor → use `process-flow`.
- Branching trees → use `flowchart`.
- Events without actors → use `timeline`/`roadmap`.
- > 6 lanes → split per-phase.

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — swimlanes need wide horizontal space |
| bento-box | card-wide (`1/-1`) | Compact 3-4 lane swimlane, full-bleed |
| dashboard | panel-large (w-12) | Process across the panel |

## Required elements

`connectors.md` (arrows + masked labels mandatory), `text.md`, `layout.md`, `decorative.md`, `icons.md`. Optional `data-widgets.md`, `annotation.md`.

## HTML pattern (grid + SVG handoff overlay)

```html
<div class="swimlane-section">
  <div class="swimlane">
    <div class="lane-header">User</div>
    <div class="lane-header">Frontend</div>
    <div class="lane-header">Contract</div>
    <div class="lane-header">Oracle</div>

    <div class="lane-cells">
      <!-- Row: User -->
      <div class="lane-cell role-primary">
        <div class="step-num">01</div>
        <div class="step-body">Initiate claim</div>
      </div>
      <div class="lane-cell"></div>
      <div class="lane-cell"></div>
      <div class="lane-cell"></div>

      <!-- Row: Frontend -->
      <div class="lane-cell"></div>
      <div class="lane-cell role-primary">
        <div class="step-num">02</div>
        <div class="step-body">Sign + send tx</div>
      </div>
      <div class="lane-cell"></div>
      <div class="lane-cell"></div>

      <!-- Row: Contract -->
      <div class="lane-cell"></div>
      <div class="lane-cell"></div>
      <div class="lane-cell role-focal">
        <div class="step-num">03</div>
        <div class="step-body">Verify eligibility</div>
      </div>
      <div class="lane-cell"></div>

      <!-- Row: Oracle -->
      <div class="lane-cell"></div>
      <div class="lane-cell"></div>
      <div class="lane-cell"></div>
      <div class="lane-cell role-external">
        <div class="step-num">04</div>
        <div class="step-body">Provide proof</div>
      </div>
    </div>
  </div>

  <!-- Handoff overlay -->
  <svg class="handoff-overlay" viewBox="0 0 800 400" preserveAspectRatio="none">
    <defs>
      <marker id="ah" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto">
        <path d="M0,0 L8,4 L0,8 z" fill="color-mix(in srgb, var(--accent-1) 60%, transparent)"/>
      </marker>
    </defs>
    <path d="M 180 40 L 220 120"
          stroke="color-mix(in srgb, var(--accent-1) 60%, transparent)"
          stroke-width="1.5" fill="none" marker-end="url(#ah)"/>
    <g transform="translate(200, 80)">
      <rect x="-24" y="-8" width="48" height="14" rx="2" fill="var(--canvas)"/>
      <text x="0" y="3" text-anchor="middle"
            font-family="Montserrat" font-weight="700" font-size="9"
            letter-spacing="0.06em"
            fill="var(--text-secondary)">SIGNED TX</text>
    </g>
  </svg>
</div>

<style>
.swimlane-section { position: relative; }
.swimlane {
  display: grid;
  grid-template-columns: 120px 1fr;
  gap: 12px;
}
.lane-header {
  padding: 12px;
  font: 700 12px/1.2 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.06em;
  color: var(--text-secondary);
  border-right: 1px solid color-mix(in srgb, var(--text-muted) 30%, transparent);
  display: flex; align-items: center;
}
.lane-cells {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  grid-auto-rows: 80px;
  gap: 8px;
}
.lane-cell {
  padding: 12px;
  display: flex; gap: 8px; align-items: center;
  border-radius: var(--radius-card);
}
.lane-cell:empty { background: transparent; border: none; }
.lane-cell .step-num {
  flex: 0 0 auto;
  width: 28px; height: 28px;
  border-radius: 50%;
  background: color-mix(in srgb, var(--accent-1) 15%, var(--panel));
  color: var(--accent-1);
  font: 400 14px/28px var(--font-display);
  text-align: center; letter-spacing: 0.04em;
}
.lane-cell .step-body {
  font: 400 12px/1.3 var(--font-body);
  color: var(--text-primary);
}
.handoff-overlay { position: absolute; inset: 0; pointer-events: none; }
</style>
```

## Composition rules

- Apply `.role-focal` to the **single** step representing the highest-coupling/risk handoff. Never two focals.
- Handoff arrows cross lane boundaries only. Arrows inside a lane are redundant with column order.
- Every handoff arrow is labeled with the payload ("SIGNED TX", "CLAIM PROOF", "APPROVAL"), not the action. Labels carry masking rects per `connectors.md`.
- External actors (oracles, third-party services, bridges) use `.role-external` (dashed border).
- Lane order = call order. User at top, then frontend, then contract, then downstream services.
- Density budget: ≤ 6 lanes, ≤ 8 time columns, ≤ 12 populated cells.
- 4px grid + pixel-locked: cell width and gap divisible by 4. Arrow endpoints land on cell edges.

## Anti-patterns

- Two actors in one lane → use `flowchart`.
- Drawing arrows between every time-adjacent cell — only actual handoffs get arrows.
- Encoding meaning in arrow color (all handoffs use the same accent at 60%).
- Omitting the actor column — without left-hand labels it's just a confusing flowchart.

## File: references/snippets/timeline.md

# Timeline Snippet

Events or milestones arranged chronologically. Horizontal by default, vertical for dense lists or narrow slots.

## When to use

- Roadmap, release history, vesting schedule
- Historical retrospective ("year in review", "season recap")
- Any sequence of dated events (≥ 2 nodes, ≤ 8 horizontal / ≤ 12 vertical)

## Slot fit

| Canvas | Slot | Orientation | Notes |
|---|---|---|---|
| bento-box | card-wide (`1/3` or `1/-1`) | horizontal | 3-5 nodes fit in `1/3`; full-bleed for 6-8 |
| bento-box | card-tall | vertical | Best place for 8-12 events |
| editorial | body-column | horizontal | Inline figure between paragraphs, ≤ 5 nodes |
| editorial | sidebar | vertical | Mini timeline (3-4 dates) as supporting context |
| dashboard | panel-large (w-12) | horizontal | Period markers across the panel |
| poster | centerpiece | horizontal or vertical | Full timeline as the hero diagram |
| poster | support-card | vertical | Mini timeline supporting another centerpiece |

## Required elements

`connectors.md` (timeline spine, dots), `text.md`, `layout.md`. Optionally `data-widgets.md` for per-milestone metrics.

## Horizontal pattern

```html
<div class="timeline">
  <div class="timeline-spine"></div>
  <div class="timeline-nodes">
    <div class="tnode">
      <span class="tdot"></span>
      <span class="tlabel">Launch</span>
      <span class="tdate">Q1 2026</span>
    </div>
    <!-- repeat per event -->
  </div>
</div>

<!-- Optional event-detail cards row beneath the spine -->
<div class="timeline-details">
  <div class="event-card">
    <span class="badge">Q1 2026</span>
    <h3 class="card-title">Mainnet launch</h3>
    <p class="body">Network activation with initial validator set.</p>
  </div>
  <!-- repeat -->
</div>

<style>
.timeline-details {
  display: grid;
  grid-template-columns: repeat(var(--event-count, 5), 1fr);
  gap: var(--gap-card);
  margin-top: 8px;
}
.event-card {
  padding: 12px;
  background: var(--panel);
  border-radius: var(--radius-card);
  border: 1px solid color-mix(in srgb, var(--accent-1) 20%, transparent);
  display: flex; flex-direction: column; gap: 6px;
}
</style>
```

## Vertical pattern

```html
<div class="timeline-v">
  <div class="tv-item">
    <div class="tv-marker">
      <span class="tv-dot"></span>
      <span class="tv-line"></span>
    </div>
    <div class="tv-body">
      <div class="tv-date">Q1 2026</div>
      <h3 class="card-title">Mainnet launch</h3>
      <p class="body">Network activation with initial validator set.</p>
    </div>
  </div>
  <!-- repeat; last item drops .tv-line -->
</div>

<style>
.timeline-v { display: flex; flex-direction: column; gap: 0; }
.tv-item {
  display: grid;
  grid-template-columns: 32px 1fr;
  gap: 16px;
  min-height: 80px;
}
.tv-marker { position: relative; display: flex; flex-direction: column; align-items: center; }
.tv-dot {
  width: 14px; height: 14px;
  border-radius: 50%;
  background: var(--accent-1);
  box-shadow: 0 0 10px color-mix(in srgb, var(--accent-1) 40%, transparent);
  margin-top: 4px; flex-shrink: 0;
}
.tv-line {
  flex: 1; width: 1px;
  background: linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 40%, transparent),
    transparent);
  margin-top: 4px;
}
.tv-body { padding-bottom: 20px; }
.tv-date {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--accent-1);
  margin-bottom: 6px;
}
</style>
```

## Composition rules

- Every node has BOTH a date and a descriptor. Dates alone ("Q3") mean nothing.
- Past events: dimmed dot + `--text-secondary` label. Future: bright dot + full opacity.
- Spans > 18 months → chunk into phases (each phase = its own timeline segment).
- > 8 nodes horizontal → switch to vertical.

## Anti-patterns

- Ambiguous dates ("soon", "upcoming") → use quarter or month.
- Single-node timeline → that's a callout, not a timeline.
- Decorative arrows on the spine → the spine already implies direction.

## File: references/snippets/venn.md

# Venn Snippet

Overlapping sets with intersections. 2 or 3 circles, with labels for each set and shared regions.

## When to use

- Feature overlap (what 3 products have in common)
- Audience segmentation intersections
- Skill / domain intersections ("AI × Design = ...")
- Positioning ("we sit at the intersection of X and Y")

## Slot fit

| Canvas | Slot | Notes |
|---|---|---|
| poster | centerpiece | Best — Venn wants square space + side legend |
| bento-box | card-tall (square) | Compact 2-circle Venn |
| editorial | body-column | Inline figure with side legend |

## Required elements

`text.md`, `layout.md`, `decorative.md`, `icons.md`.

## HTML pattern (SVG for circle math)

```html
<div class="venn">
  <svg viewBox="0 0 400 400" class="venn-svg">
    <!-- 3-circle triangular arrangement -->
    <circle cx="160" cy="160" r="110"
            fill="color-mix(in srgb, var(--accent-1) 25%, transparent)"
            stroke="var(--accent-1)" stroke-width="1.5"/>
    <circle cx="240" cy="160" r="110"
            fill="color-mix(in srgb, var(--accent-2) 25%, transparent)"
            stroke="var(--accent-2)" stroke-width="1.5"
            style="mix-blend-mode: screen;"/>
    <circle cx="200" cy="240" r="110"
            fill="color-mix(in srgb, #7C3AED 25%, transparent)"
            stroke="#7C3AED" stroke-width="1.5"
            style="mix-blend-mode: screen;"/>

    <!-- set labels on outer edges -->
    <text x="70" y="110" font-family="Montserrat" font-weight="700"
          font-size="14" fill="var(--accent-1)">Speed</text>
    <text x="300" y="110" font-family="Montserrat" font-weight="700"
          font-size="14" fill="var(--accent-2)" text-anchor="end">Cost</text>
    <text x="200" y="370" font-family="Montserrat" font-weight="700"
          font-size="14" fill="#7C3AED" text-anchor="middle">Quality</text>

    <!-- intersection label at center -->
    <text x="200" y="205" font-family="Bebas Neue"
          font-size="18" fill="var(--text-primary)" text-anchor="middle"
          letter-spacing="0.04em">Our sweet spot</text>
  </svg>

  <ul class="venn-legend">
    <li><span class="swatch" style="background: var(--accent-1);"></span>
      <strong>Speed</strong> - sub-second finality</li>
    <li><span class="swatch" style="background: var(--accent-2);"></span>
      <strong>Cost</strong> - under $0.001 per tx</li>
    <li><span class="swatch" style="background: #7C3AED;"></span>
      <strong>Quality</strong> - enterprise reliability</li>
  </ul>
</div>

<style>
.venn { display: grid; grid-template-columns: 1fr 220px; gap: 32px; align-items: center; }
.venn-svg { width: 100%; max-width: 400px; }
.venn-legend {
  list-style: none; padding: 0; margin: 0;
  display: flex; flex-direction: column; gap: 10px;
  font: 400 13px/1.3 var(--font-body);
  color: var(--text-secondary);
}
.venn-legend strong {
  color: var(--text-primary);
  text-transform: uppercase;
  font-size: 12px; letter-spacing: 0.05em;
}
.venn-legend .swatch {
  display: inline-block; width: 12px; height: 12px;
  border-radius: 3px; margin-right: 8px; vertical-align: -0.1em;
}
</style>
```

## 2-circle variant

For binary overlap, two horizontally-positioned circles with three labels: A alone, A∩B (intersection), B alone.

## Composition rules

- 2 or 3 circles only. 4+ needs Euler diagrams; out of scope.
- Use `mix-blend-mode: screen` on circles 2 and 3 for natural intersection blending.
- Set names on outer circle edges; intersection labels in middle regions.
- Legend mandatory — intersection labels alone are cryptic.

## Anti-patterns

- Sets that don't actually overlap → use VS comparison block instead.
- 4+ circles.
- Venn for non-set-overlap content.

## File: references/social-media-copy.md

# Social Media Copy Generation

Companion copy for infographic distribution across social platforms. Triggered after export when the infographic serves marketing/growth purposes.

## When to Generate

- Growth-hacking, marketing, or business-focused infographics
- User explicitly requests social media copy
- Content is data-driven with shareable insights
- After successful export (§8) but before §8.5 standalone extraction

## Platform Templates

### X/Twitter (280 chars + link)
**Pattern:** Hook + 2-3 key stats + Call-to-action + Link

```
🚨 [Compelling hook about the crisis/opportunity]: [Top stat], [Second stat], and [Third stat]. [Brief implication]. 

📊 Full data: [source_link]
```

**Character budget:** 
- Hook: ~80 chars
- Stats: ~120 chars  
- CTA: ~40 chars
- Link: ~40 chars
- Total: ~280 chars

### LinkedIn (1300 chars)
**Pattern:** Problem statement + Bulleted key findings + Business implications + Discussion prompt + Hashtags

```
[Opening problem/trend statement in 1-2 sentences.]

Here's what the data shows:
• [Stat 1 with context]
• [Stat 2 with context]  
• [Stat 3 with context]
• [Stat 4 with context]
• [Notable insight with specific numbers]

[2-3 sentences on business implications and strategic recommendations.]

[Discussion question prompt]

Source: [Attribution]

#[6-8 relevant hashtags]
```

### Instagram Stories/Carousel Copy
**Pattern:** Slide-by-slide narrative with emoji bullets

```
Slide 1: 🚨 [Crisis/opportunity hook]
Slide 2: 📊 By the numbers: [3-4 key stats]
Slide 3: 💡 What this means: [Implications]
Slide 4: 🎯 What to do: [Actionable takeaways]
```

## Copy Rules

- **Lead with the most shocking/compelling stat** - Use the hero number from the infographic
- **Include specific numbers** - "60%" not "most", "2.5% decline" not "dropping"  
- **Cite sources** - Always include attribution to maintain credibility
- **Use platform-native formatting** - Bullets for LinkedIn, emoji for Instagram, concise for Twitter
- **Add relevant hashtags** - Research-backed hashtags for the vertical (SEO, GrowthHacking, etc.)
- **Include CTA** - Drive to source link, ask for engagement, or prompt discussion

## Generation Process

1. **Extract key stats** from the infographic (usually 3-5 numbers)
2. **Identify the hook** - What's the most compelling/alarming insight?
3. **Frame business implications** - Why should the audience care?
4. **Adapt to platform constraints** - Respect character limits and formatting norms
5. **Add proper attribution** - Match the infographic's source citations

## Quality Checks

- [ ] Hook creates urgency or curiosity within first 10 words
- [ ] 3+ specific numbers included with context  
- [ ] Platform character limits respected
- [ ] Source attribution matches infographic
- [ ] Hashtags are relevant and researched (not generic)
- [ ] Call-to-action is clear and specific

## File: references/styles/_custom-template.md

# _custom-template — Blank Style Scaffold

Copy this file to `references/styles/<your-style-name>.md` and fill in the values. Leading underscore keeps it sorted first in directory listings and marks it as a scaffold, not a usable style.

## When to use

Create a new style when:
- A specific brand has mandatory colors / fonts that the existing styles can't accommodate
- A content type has a distinct mood not covered (e.g., wedding announcement, medical infographic)
- You're doing a one-off piece that needs a unique visual identity

Do NOT create a new style just to tweak aizfographics slightly — override tokens inline instead.

## Required fields

Every style file must define:

1. **Header** — style name, one-line mood description
2. **When to use** — bullet list, 3–5 triggers
3. **CSS variables** — complete block matching the aizfographics-style token structure
4. **Typography** — font pair, Google Fonts link, per-role sizing table
5. **Decorative DNA** — borders, glow/no-glow, backgrounds, signature treatments
6. **Component DNA** — hero, badges, cards, connectors, footer treatments
7. **When to use / When NOT to use** — final two bullet lists

## CSS variable template

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: '______', sans-serif;
  --font-body:    '______', sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  /* canvas */
  --canvas:        #______;
  --panel:         #______;
  --elevated:      #______;

  /* text */
  --text-primary:   #______;
  --text-secondary: #______;
  --text-muted:     #______;
  --on-accent:      #______;

  /* accent pair (can be same value for single-accent styles) */
  --accent-1: #______;
  --accent-2: #______;

  /* semantic */
  --positive: #______;
  --negative: #______;

  /* spacing */
  --gap-section:   __px;
  --gap-element:   __px;
  --gap-card:      __px;
  --pad-container: __px;

  /* radius */
  --radius-card: __px;
  --radius-pill: __px;
  --radius-btn:  __px;
}
```

## Typography template

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=______&family=______&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | ______ | ___ | ______ | __–__px |
| Section title | ______ | ___ | ______ | __–__px |
| Card title | ______ | ___ | ______ | __–__px |
| Body | ______ | ___ | Sentence | __–__px |
| Caption | ______ | ___ | ______ | __–__px |

## Design decision checklist

Before publishing a new style, answer:

- [ ] Is dark or light the default canvas?
- [ ] Single accent or pair?
- [ ] Uppercase headers, or title case, or sentence case?
- [ ] Gradient text allowed, flat only, or disabled?
- [ ] Glow / shadow / flat?
- [ ] Gradient borders or hairline solid?
- [ ] Rounded corners, sharp, or irregular?
- [ ] Scan lines / noise / grid overlay?
- [ ] Phosphor icon weight (thin/regular/bold/fill/duotone)?

Each decision should be explicitly stated in the style doc — no "use your judgment" — otherwise two infographics under the same style will diverge.

## Publishing

1. Create `references/styles/<your-style-name>.md`
2. Fill every section — use other styles as reference
3. Test by generating one infographic in each of 2–3 template types (tokenomics, ecosystem, cheatsheet) to validate the style works across content shapes
4. Update this skill's SKILL.md if the new style deserves first-class routing (e.g., content type X always uses this style)

## Style review checklist

When reviewing outputs in a new style:

- [ ] Consistent typography — exactly 2 fonts throughout
- [ ] Consistent spacing — same gaps, same padding
- [ ] Consistent accent usage — same color story per infographic
- [ ] Readable body copy at 14–16px
- [ ] KPI values stand out from labels
- [ ] No surprise color introductions (off-palette hex)
- [ ] Decorative elements serve structure, not decoration

If any box is unticked, the style spec has a gap that needs filling in.

## File: references/styles/aizfographics-style.md

# aizfographics-style — Default Style

Source: 175-image DNA analysis, refined with April 2026 preferences.

Dark background, bold typography, one accent pair per infographic, gradient borders, restrained glow, no emoji ever. Compact density. Strong hierarchy, asymmetric balance, top-to-bottom flow.

## CSS variables (paste into every output)

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Bebas Neue', Impact, sans-serif;
  --font-body:    'Montserrat', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  /* canvas */
  --canvas:        #0F1115;
  --panel:         #161A20;
  --elevated:      #1C2028;

  /* text */
  --text-primary:   #F2F2F2;
  --text-secondary: #C8C8D0;
  --text-muted:     #8A8A92;
  --on-accent:      #0F1115;

  /* accent pair — chosen per infographic, defaulting to pair #1 */
  --accent-1: #F3A950;
  --accent-2: #F38150;

  /* semantic */
  --positive: #00D018;
  --negative: #D0002D;

  /* spacing */
  --gap-section: 32px;
  --gap-element: 16px;
  --gap-card:    12px;
  --pad-container: 20px;

  /* radius */
  --radius-card:  10px;
  --radius-pill:   6px;
  --radius-btn:    8px;
}
```

Light mode (apply when user explicitly requests):

```css
:root[data-theme="light"] {
  --canvas:        #F8F8F8;
  /* sub-boxes are tinted from --accent-1, NOT greyscale.
     Greyscale panels look dull and corporate in light mode —
     a faint accent wash keeps the surface feeling alive and on-brand. */
  --panel:         color-mix(in srgb, var(--accent-1) 8%,  #FFFFFF);
  --elevated:      color-mix(in srgb, var(--accent-1) 14%, #FFFFFF);
  --text-primary:   #1A1A1A;
  --text-secondary: #4A4A4A;
  --text-muted:     #5A5A5A;
  --on-accent:      #F5F5F5;
  /* accents darken slightly for contrast; apply per pair */
}
```

**Light-mode sub-box rule.** `--panel` and `--elevated` MUST be derived from `--accent-1` via `color-mix`, never flat greyscale. The canvas itself stays near-white, but every card / sub-box / nested container picks up a faint accent tint so the page reads as alive and on-brand. If a section's accent role (per the colored-roles table) already mixes accent into its bg, that mix layers on top of the already-tinted `--panel` — which is the intent.

## Typography

### Rule: Exactly 2 fonts

One display font + one body font. Never three. Never one.

### Default pair: Bebas Neue + Montserrat

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;700&display=swap">
```

| Role | Font | Weight | Case | Size | Letter-spacing |
|------|------|--------|------|------|----------------|
| Hero title | Bebas Neue | 400 | UPPERCASE | 88–120px | 0.04–0.08em |
| Section title | Montserrat | 700 | UPPERCASE | 28–36px | 0.05–0.08em |
| Card title / item label | Montserrat | 700 | UPPERCASE | 20–26px | 0.04–0.06em |
| Badge / tag | Montserrat | 700 | UPPERCASE | 12–14px | 0.05em |
| Body | Montserrat | 400 | Sentence | 17–20px | normal |
| Caption / footnote | Montserrat | 400 | Sentence | 13–15px | normal |

Body `line-height: 1.5`. Hero `line-height: 1`.

### Alternative pairs (on request or thematic match)

These replace BOTH fonts. Same role rules apply.

| Pair | Display | Body | When |
|------|---------|------|------|
| Retro / pixel | Press Start 2P | VT323 | 8-bit, arcade, pixel-art content |
| Playful / rounded | Jua | Capriola | Casual, fun, community, kids |
| Technical / code | Kode Mono | Space Mono | Devtools, code-heavy, protocol specs |

### Do NOT use

Teko, Orbitron, Rajdhani, Bungee, Space Grotesk, Barlow Condensed, Inter, Poppins, Avenir Next, IBM Plex Mono, Cinzel, Cinzel Decorative.

### Uppercase rule

- Hero titles, section headers, card titles, item labels, badges: **always uppercase**.
- Body text, descriptions, captions: **never uppercase**.

### Gradient text (titles and headers only)

Same-hue gradient, lighter → darker, 30° angle:

```css
.gradient-text {
  background: linear-gradient(30deg, var(--accent-1), var(--accent-2));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  color: transparent;
}
```

Apply sparingly. Full title or one key word. Never on body copy.

## Accent color system

### Rule: one accent pair per infographic

Unless the content genuinely needs two (comparing two brands, etc.). Apply with **60-30-10**: 60% canvas, 30% neutrals, 10% accent.

### Default pairs — pick by content

| # | `--accent-1` | `--accent-2` | Character | Best for |
|---|-------------|-------------|-----------|----------|
| 1 | `#F3A950` | `#F38150` | Warm amber → burnt orange | Finance, tokenomics, general-purpose |
| 2 | `#FFBB00` | `#FF8800` | Golden yellow → deep orange | Announcements, launches, energy |
| 3 | `#B2FF00` | `#FFCC00` | Lime → gold | Growth, ecosystems, DeFi |
| 4 | `#FF0048` | `#FF336D` | Hot red → pink | Alerts, competition, NFTs, bold statements |
| 5 | `#67B39F` | `#CEDFCC` | Sage → mint | Calm, educational, health, sustainability |
| 6 | `#00FF90` | `#00F6FF` | Green → cyan | Tech, protocol, futuristic, web3 |

Claude picks based on content when user has no preference. For branded work, match the brand's primary + secondary instead.

### Semantic (fixed, not paired)

- Positive: `#00D018` (gains, success, up)
- Negative: `#D0002D` (loss, error, down)

### Chart series

**Parts-of-a-whole charts (pie, donut, segmented bar, treemap, waffle): mono-accent only.** All segments are shades of `--accent-1` mixed with `--canvas` per the ladder in `references/elements/charts.md` §Mono-accent shade ladder. Never `--accent-2`, never any other hex.

**Multi-series charts (radar, bubble, multi-line, grouped bar): two-accent only.** Pull from `--accent-1` then `--accent-2`, then shades of each (`accent-1 @ 60%`, `accent-2 @ 60%`). Cap at 4 series — past that, split the chart.

Semantic colors (`--positive`, `--negative`) are reserved for status/delta indicators, not chart fills.

### Node / card roles (semantic token layer)

Used by `data-widgets`, `comparison`, `quadrant`, `swimlane`, `flowchart`, and any layout that has multiple typed nodes/cards. Each role maps to a fill + border recipe expressed in `color-mix` over the current accent pair — so swapping the accent via the creator tools still produces coherent results.

| Role | When to use | Fill | Border |
|------|-------------|------|--------|
| `focal` | The single most important node/card in the section (one per section). | `color-mix(in srgb, var(--accent-1) 10%, var(--panel))` | gradient border, `--accent-1` 30% → 50% |
| `primary` | Core nodes carrying the story; 2–5 per section. | `var(--panel)` | gradient border, `--accent-1` 20% → 40% |
| `secondary` | Supporting detail — referenced, not central. | `var(--panel)` | 1px `color-mix(in srgb, var(--text-muted) 40%, transparent)` |
| `external` | Out-of-scope / third-party / upstream systems. | transparent | 1px **dashed** `color-mix(in srgb, var(--text-muted) 50%, transparent)` |
| `optional` | Conditional or nice-to-have paths. | `var(--panel)` at 60% alpha | 1px dashed `color-mix(in srgb, var(--accent-1) 30%, transparent)` |
| `positive` | Gains, wins, unlocks, live state. | `color-mix(in srgb, var(--positive) 8%, var(--panel))` | 1px `color-mix(in srgb, var(--positive) 40%, transparent)` |
| `negative` | Losses, risks, deprecated, blocked. | `color-mix(in srgb, var(--negative) 8%, var(--panel))` | 1px `color-mix(in srgb, var(--negative) 40%, transparent)` |

Rules:

- **Max one `focal` per section**, max 2 per infographic. If everything is focal, nothing is.
- `primary` + `focal` combined should stay ≤ the density cap declared by the canvas / snippet being used (see the relevant `references/canvases/<name>.md` or `references/snippets/<name>.md`).
- `external` must always be dashed; never a hex color change alone — viewers rely on the stroke style to read "out of scope".
- Do NOT introduce new roles at generation time (no `warning`, `experimental`, etc.). If content needs a distinction not on this table, use `primary` + a badge label.
- When the role is color-mixed with `--positive` / `--negative`, those are fixed semantic colors from this style — they do not rotate with the accent pair.

Reference implementation available as class names in `references/elements/data-widgets.md` (`.role-focal`, `.role-primary`, etc.); reuse those rather than hand-writing per component.

## Spacing & density

**Compact is default.** See CSS variables. A portrait-3:4 canvas typically has 3–6 sections; sections internally gap at `--gap-element`.

## Border radius

- Cards / containers: 10px (`--radius-card`)
- Badges / tags: 6px (`--radius-pill`)
- Buttons / CTAs: 8px (`--radius-btn`)
- Small status pills (dot-sized): `border-radius: 999px`

## Decorative DNA

### Gradient borders (primary emphasis technique)

Never single-sided thick borders. Always full-perimeter gradient borders.

Rectangular (no radius):
```css
.card {
  border: 1px solid transparent;
  border-image: linear-gradient(135deg,
    color-mix(in srgb, var(--accent-1) 20%, transparent),
    color-mix(in srgb, var(--accent-1) 40%, transparent)) 1;
}
```

With rounded corners (border-image doesn't play with border-radius, use double-background):
```css
.card {
  border-radius: var(--radius-card);
  border: 1px solid transparent;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 20%, transparent),
      color-mix(in srgb, var(--accent-1) 40%, transparent)) border-box;
}
```

### Glow effects (restrained)

Same accent, low opacity:
```css
.hero-title  { text-shadow: 0 0 12px color-mix(in srgb, var(--accent-1) 25%, transparent); }
.key-card    { box-shadow:  0 0 24px color-mix(in srgb, var(--accent-1) 12%, transparent); }
```

### Gradient overlays (background cards, hero sections)

Same accent, ~5% opacity, fading to transparent:
```css
background:
  linear-gradient(180deg,
    color-mix(in srgb, var(--accent-1) 5%, transparent),
    transparent);
```

### Geometric shapes

Rectangular panels, angled dividers, pill badges, grid-like tables. Decorative, never arbitrary — always serves structure.

### Backgrounds

Dark mode default: solid `--canvas` (#0F1115). Optional radial vignette from center at 2–4% opacity. Optional noise overlay at 3–5% opacity for texture.

## Component DNA (applied consistently)

### Hero section

- Full-bleed (left-aligned title, full-width bg) — preferred
- Split-layout (image/illustration + text) — for illustrated content
- Boxed (contained, centered) — for short punchy statements
- Hero title uses gradient text (accent-1 → accent-2)

### Badges / tags

Pill shape, accent bg at 10–15% opacity, accent-1 border at 30%:
```css
.badge {
  display: inline-block;
  padding: 4px 10px;
  border-radius: var(--radius-pill);
  background: color-mix(in srgb, var(--accent-1) 12%, transparent);
  border: 1px solid color-mix(in srgb, var(--accent-1) 30%, transparent);
  color: var(--accent-1);
  font: 700 11px/1 'Montserrat', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
```

### Feature cards

Outlined (preferred): transparent bg + gradient border. Or flat: solid `--panel` bg. Or filled: accent at 5% + gradient border.

### Connectors

Straight arrows default. Color: `color-mix(in srgb, var(--accent-1) 60%, transparent)` or `var(--text-secondary)`. Curved used only for process flows that need it.

### Footer

`var(--text-muted)`, Montserrat 400, 11px. Small. Bottom-aligned. Never dominant.

## Icons

Phosphor Bold (primary), Iconify API (fallback). Never emoji. See `references/elements/icons.md`.

## Style verification checklist

Before finalizing:
- [ ] Exactly two fonts in use
- [ ] One accent pair (unless content needs two)
- [ ] All headers and labels uppercase
- [ ] No single-sided thick borders
- [ ] No emoji anywhere
- [ ] Dark background (unless light explicitly requested)
- [ ] Gradient text restricted to titles/headers
- [ ] Body copy uses flat colors only

## File: references/styles/ash.md

# ash — Monochrome Editorial Style

Concept: Monochrome editorial. Color is noise. Every piece of information earns its place through size and weight.

## When to use

- Executive summaries and annual reports
- Editorial infographics where color would distract
- Research findings that need maximum credibility
- Content where the data itself must carry all visual weight

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Inter', system-ui, sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-color);

  /* canvas */
  --canvas:        #0E0E0E;   /* near-black, no color cast */
  --panel:         #0E0E0E;   /* same as canvas — sections breathe via spacing */

  /* 4 gray stops — use only these */
  --text-primary:   #D0D0D0;  /* primary values, headlines */
  --text-secondary: #888888;  /* labels, section headers */
  --text-muted:     #7A7A7A;  /* metadata, secondary text */
  --border-color:   #333333;  /* borders, dividers, structure */
  --on-accent:      #0E0E0E;

  /* accent — none. No color. */
  --accent-1: #D0D0D0;        /* set to primary gray to avoid broken color-mix */
  --accent-2: #888888;

  /* semantic — kept as desaturated as viable */
  --positive: #D0D0D0;        /* no green in ash; use weight/size instead */
  --negative: #555555;        /* no red in ash; use weight/size instead */

  /* spacing — generous, Ash breathes */
  --gap-section:   48px;
  --gap-element:   24px;
  --gap-card:      16px;
  --pad-container: 32px;

  /* radius — minimal */
  --radius-card:  0px;
  --radius-pill:  2px;
  --radius-btn:   2px;
}
```

## Typography

Sans-serif for headlines and large numerics. Monospace for codes and IDs. Small-caps for category labels.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&family=JetBrains+Mono:wght@400;700&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero metric / large number | Inter | 900 | as-is | 48-96px |
| Section header | Inter | 700 | SMALL-CAPS | 16-20px |
| Card title | Inter | 700 | UPPERCASE | 13-15px |
| Body | Inter | 400 | Sentence | 14-15px |
| Code / ID | JetBrains Mono | 400 | as-is | 11-13px |
| Caption | Inter | 400 | Sentence | 11-12px |

### Large numeric (primary visual element)

One large number per section. At least 2x body size.

```html
<div class="ash-metric">
  <div class="ash-metric-label">REVENUE</div>
  <div class="ash-metric-value">$4.2M</div>
</div>

<style>
.ash-metric { display: flex; flex-direction: column; gap: 4px; }
.ash-metric-label {
  font: 700 11px/1 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.10em;
  color: #888888;
  font-variant-caps: small-caps;
}
.ash-metric-value {
  font: 900 48px/1 'Inter', sans-serif;
  color: #D0D0D0;
  font-variant-numeric: tabular-nums;
  letter-spacing: -0.02em;
}
</style>
```

## Layout rules

- Square bullets only: `■` (`U+25A0`) or `▪` (`U+25AA`) — no circles, no icons.
- Borders: `0.5px solid #333333` only. Never thicker.
- Spacing is generous — Ash breathes. Do not compress `--gap-section`.
- No color to convey meaning — use position, size, and weight instead.
- Major section breaks: `1px solid #333333` full-width horizontal rule.

```html
<hr class="ash-rule">
<style>
.ash-rule {
  border: none;
  border-top: 1px solid #333333;
  margin: var(--gap-section) 0;
}
</style>
```

### Delta notation

Weight, not color:

```html
<span class="ash-delta-up">+12%</span>
<span class="ash-delta-down">-3%</span>

<style>
.ash-delta-up   { font: 900 15px/1 'Inter', sans-serif; color: #D0D0D0; }
.ash-delta-down { font: 400 15px/1 'Inter', sans-serif; color: #555555; }
</style>
```

### Column table

```html
<div class="ash-table">
  <div class="ash-row ash-header-row">
    <span>CATEGORY</span>
    <span>VALUE</span>
    <span>SHARE</span>
  </div>
  <div class="ash-row">
    <span>Protocol fees</span>
    <span>$2.1M</span>
    <span>50%</span>
  </div>
</div>

<style>
.ash-table { display: flex; flex-direction: column; gap: 0; }
.ash-row {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr;
  padding: 10px 0;
  border-bottom: 0.5px solid #333333;
  font: 400 13px/1.4 'Inter', sans-serif;
  color: #D0D0D0;
}
.ash-header-row {
  font: 700 11px/1 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #888888;
  font-variant-caps: small-caps;
}
.ash-row span:not(:first-child) { text-align: right; font-variant-numeric: tabular-nums; }
</style>
```

## Decorative DNA

No color. No gradients. No glow. No icons. Dashes as the only ornamentation.

```html
<div class="ash-ornament">— Q3 2026 —</div>
<style>
.ash-ornament {
  font: 400 12px/1 'Inter', sans-serif;
  color: #555555;
  text-align: center;
  letter-spacing: 0.12em;
}
</style>
```

## Badge override

Grayscale only. Use `status-pill` variant but override all semantic colors to the 4 gray stops:

```css
.ash-theme .badge-active  { color: #D0D0D0; background: rgba(208,208,208,0.10); border-color: rgba(208,208,208,0.25); }
.ash-theme .badge-warning { color: #888888; background: rgba(136,136,136,0.10); border-color: rgba(136,136,136,0.25); }
.ash-theme .badge-error   { color: #555555; background: rgba(85,85,85,0.10);    border-color: rgba(85,85,85,0.25); }
```

## Step-connector override

Square badges, `#D0D0D0` background, `#0E0E0E` text. Connector line: `#333333`.

## Gradient text

Disabled. All text flat from the 4 gray stops.

## Style verification checklist

- [ ] Only 4 gray values used: `#D0D0D0`, `#888888`, `#555555`, `#333333`
- [ ] No color (no green, red, blue, orange) anywhere
- [ ] One large number per section (at least 48px)
- [ ] Square bullets `■` — no circles, no Phosphor icons
- [ ] Spacing generous: `--gap-section: 48px`
- [ ] Borders exactly `0.5px solid #333333`

## What to avoid

Any color (even subtle tints), gradients, icons, rounded shapes, decorative elements, pattern fills, compressed spacing.

## File: references/styles/blueprint.md

# blueprint — Engineering Schematic Style

Concept: Engineering schematic. Every element is a technical drawing. Data lives in annotation marks and dimensions.

> **Font-rule override.** This style uses 1 font (JetBrains Mono only), overriding the SKILL.md "2 fonts default." Schematic drawings use a single monospace face for every label, callout, and dimension — adding a body font would break the technical-drawing identity.

## When to use

- Technical architecture diagrams
- Protocol specs and internals
- Engineering-focused content
- Standards / RFC-style visuals
- System diagrams with components, relationships, and measurements

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'JetBrains Mono', ui-monospace, monospace;
  --font-body:    'JetBrains Mono', ui-monospace, monospace;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--line-structure);

  /* canvas */
  --canvas:        #0A1628;   /* deep engineering navy */
  --panel:         #0D1E38;   /* slightly lighter navy */
  --elevated:      #0F2545;

  /* lines */
  --line-structure: #1E3A5F;  /* structural lines */
  --line-active:    #5B9BD5;  /* highlighted / active lines */

  /* text */
  --text-primary:   #8AB4D4;  /* primary labels */
  --text-secondary: #528BAF;  /* secondary labels */
  --text-muted:     #5587C9;  /* dim / tertiary */
  --on-accent:      #0A1628;

  /* accent — blue line work only */
  --accent-1: #5B9BD5;
  --accent-2: #8AB4D4;

  /* semantic */
  --positive: #4A9B6E;
  --negative: #9B4A4A;

  /* spacing */
  --gap-section:   32px;
  --gap-element:   16px;
  --gap-card:      12px;
  --pad-container: 24px;

  /* radius — none */
  --radius-card:  0px;
  --radius-pill:  0px;
  --radius-btn:   0px;
}
```

## Typography

Monospace for all labels, codes, and dimensions. Small-caps for section headers. ALL CAPS for node and component names.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap">
```

| Role | Weight | Case | Size |
|------|--------|------|------|
| Hero title / drawing title | 700 | ALL CAPS | 20-28px |
| Section header | 700 | SMALL-CAPS | 13-16px |
| Node / component name | 700 | ALL CAPS | 12-14px |
| Label / dimension | 400 | as-is | 11-13px |
| Reference / code | 400 | as-is | 10-11px |

No serif, no decorative fonts. Letter-spacing: 0 for monospace (handled automatically).

## Layout rules

### Grid overlay (signature)

Faint 8px or 16px grid on the canvas background:

```css
.infographic-canvas {
  background-image:
    linear-gradient(color-mix(in srgb, var(--line-active) 4%, transparent) 1px, transparent 1px),
    linear-gradient(90deg, color-mix(in srgb, var(--line-active) 4%, transparent) 1px, transparent 1px);
  background-size: 16px 16px;
  background-color: var(--canvas);
}
```

### Shapes: outlines only

No fills anywhere. All shapes are outlines at 0.5-1px.

```css
.bp-node {
  background: transparent;
  border: 1px solid var(--line-structure, #1E3A5F);
  border-radius: 0;
  padding: 12px 16px;
}
.bp-node-active {
  border-color: var(--line-active, #5B9BD5);
}
```

### Reference numbers

```html
<span class="bp-ref">[REF-001]</span>
<span class="bp-ref">[DWG-A4]</span>

<style>
.bp-ref {
  font: 400 10px/1 'JetBrains Mono', monospace;
  color: var(--text-secondary, #4A7FA0);
  letter-spacing: 0.04em;
}
</style>
```

### Dimension annotations

```html
<div class="bp-dim">
  <span class="bp-dim-line">--- 240px ---</span>
</div>

<style>
.bp-dim-line {
  font: 400 10px/1 'JetBrains Mono', monospace;
  color: var(--text-secondary, #4A7FA0);
  letter-spacing: 0.04em;
}
</style>
```

### Crosshairs at key nodes

```html
<span class="bp-crosshair">+</span>
<!-- or use Unicode: ⊕ for filled crosshair -->

<style>
.bp-crosshair {
  color: var(--line-active, #5B9BD5);
  font: 700 14px/1 'JetBrains Mono', monospace;
}
</style>
```

### Grid coordinates

Margin labels (column A-F, row 1-6):

```html
<div class="bp-coord-label">A3</div>
<style>
.bp-coord-label {
  font: 400 9px/1 'JetBrains Mono', monospace;
  color: var(--text-muted, #1E3A5F);
  letter-spacing: 0.06em;
}
</style>
```

### Title block

Bottom of the canvas, always present:

```html
<div class="bp-title-block">
  <span class="bp-tb-project">PROTOCOL ARCHITECTURE</span>
  <span class="bp-tb-num">DWG-001</span>
  <span class="bp-tb-date">2026-05-20</span>
  <span class="bp-tb-rev">REV A</span>
</div>

<style>
.bp-title-block {
  display: grid;
  grid-template-columns: 1fr auto auto auto;
  gap: 16px;
  border-top: 1px solid var(--line-structure, #1E3A5F);
  padding: 8px 0 4px;
  font: 400 10px/1 'JetBrains Mono', monospace;
  color: var(--text-secondary, #4A7FA0);
  text-transform: uppercase;
  letter-spacing: 0.06em;
}
.bp-tb-project { color: var(--text-primary, #8AB4D4); }
</style>
```

### Annotation leaders

Thin dashed lines from label to element, for callouts:

```css
.bp-annotation {
  border: 1px dashed color-mix(in srgb, var(--line-active) 50%, transparent);
  padding: 6px 10px;
  font: 400 10px/1.4 'JetBrains Mono', monospace;
  color: var(--text-secondary);
}
```

### Dashed lines for secondary components

```css
.bp-secondary {
  border-style: dashed;
  border-width: 1px;
  border-color: var(--line-structure, #1E3A5F);
}
```

## Decorative DNA

No fills, no gradients, no glow, no rounded corners, no icons, no color beyond the blue ramp.

No glow:

```css
.hero-title { text-shadow: none; }
.kpi-card   { box-shadow: none; }
```

## Gradient text

Disabled. All text is flat from the blue ramp (`--text-primary`, `--text-secondary`, `--text-muted`).

## Badge override

Use `status-pill` variant from `badges.md` with 0 border-radius and monospace font. Reference-style text: `[NOMINAL]`, `[CRITICAL]`.

## Step-connector override

Square badges (outline only, no fill), `--line-active` border, monospace step numbers.

## Style verification checklist

- [ ] Canvas has grid overlay at 16px intervals
- [ ] All shapes outline-only (no fills, `background: transparent`)
- [ ] 0.5-1px lines only — no thick borders
- [ ] Monospace exclusively
- [ ] Reference numbers on key elements: `[REF-xxx]`
- [ ] Title block at canvas bottom
- [ ] No color beyond the blue ramp
- [ ] No rounded corners

## When NOT to use

- Marketing / consumer-facing content — use aizfographics-style
- Gaming / playful content — use retro
- Corporate reports — use corporate or ash

## File: references/styles/chalkboard.md

# chalkboard — Schoolroom Slate

Textured dark green "chalkboard", white hand-drawn marker strokes, casual educational feel. For explainers that want to feel like a teacher sketching on a board.

## When to use

- Tutorial / explainer content
- "Back to basics" educational infographics
- Informal protocol walkthroughs
- Kid/community-friendly content

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Caveat', cursive;
  --font-body:    'Patrick Hand', cursive;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  --canvas:        #2D3B2A;
  --panel:         #374735;
  --elevated:      #3F4F3D;

  --text-primary:   #F0EDE0;
  --text-secondary: #C4C0AE;
  --text-muted:     #B1AFA4;
  --on-accent:      #2D3B2A;

  --accent-1: #FFD166;
  --accent-2: #EF476F;

  --positive: #06D6A0;
  --negative: #EF476F;

  --gap-section: 32px;
  --gap-element: 18px;
  --gap-card:    14px;
  --pad-container: 28px;

  --radius-card: 0;
  --radius-pill: 4px;
  --radius-btn:  4px;
}
```

## Typography

### Pair: Caveat + Patrick Hand

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Caveat:wght@400;700&family=Patrick+Hand&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Caveat | 700 | Title Case | 56–72px |
| Section title | Caveat | 700 | Title Case | 24–30px |
| Card title | Patrick Hand | 400 | Title Case | 16–20px |
| Body | Patrick Hand | 400 | Sentence | 15–17px |
| Caption | Patrick Hand | 400 | Sentence | 12–13px |

Hand-drawn feel means normal sentence case, NOT uppercase. Deviates from aizfographics uppercase rule intentionally.

## Decorative DNA

### Chalkboard texture

```css
.infographic-canvas {
  background:
    radial-gradient(ellipse at top, rgba(255,255,255,0.04), transparent 50%),
    radial-gradient(ellipse at bottom, rgba(0,0,0,0.2), transparent 60%),
    var(--canvas);
  position: relative;
}
.infographic-canvas::before {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background-image:
    url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.85' numOctaves='2'/><feColorMatrix values='0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 0.08 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");
  mix-blend-mode: screen;
}
```

### Borders — rough hand-drawn

```css
.card {
  background: transparent;
  border: 2px solid var(--text-primary);
  border-radius: 4px;
  /* SVG filter approach for rough edges — optional */
  position: relative;
}
/* optional: add SVG filter="url(#roughen)" for sketchy edge effect */
```

### Underlines (emphasis)

Common chalkboard convention — underline important words in accent:

```css
.highlight {
  text-decoration: underline;
  text-decoration-color: var(--accent-1);
  text-decoration-thickness: 3px;
  text-underline-offset: 4px;
}
```

### Arrows — hand-drawn curves

Use SVG arrows with slightly wobbly paths instead of straight lines. Keep stroke-linecap round.

### No hard glow

Chalk doesn't glow. Use slight text-shadow to simulate chalk dust:

```css
.hero-title {
  text-shadow: 0 0 2px rgba(255, 255, 255, 0.3);
}
```

## Component DNA

- **Hero**: handwritten feel, underlined key word for emphasis. Scribbled border around text optional.
- **Badges**: small rounded pills with hand-drawn outline.
- **Cards**: white-outlined boxes, no fill.
- **Connectors**: curly hand-drawn arrows (SVG paths with slight irregularity).
- **Numbers**: circled (drawn-circle around the number).

## When to use

- Tutorials and "explain like I'm 5" content
- Community / educational workshops
- Lightweight, informal visual explainers
- Storytelling / narrative content

## When NOT to use

- Financial / serious content → use corporate or editorial
- Technical specs → use blueprint
- Consumer product launches → use aizfographics-style

## File: references/styles/claude-light.md

# claude-light — Warm Editorial Authority Style

Source: Anthropic brand guidelines — official palette `#FAF9F5`, `#D97757`, Poppins + Lora
Concept: Warm editorial authority. The only light style in the skill. Off-white parchment field, terracotta orange accent, serif body. Considered, not cold.

```
canvas-fit: [bento-box, editorial, poster]
```

## When to use

- Claude or Anthropic product infographics
- AI safety, alignment, or Anthropic research explainers
- Any content explicitly requesting the Claude or Anthropic brand style
- Auto-selected when content is primarily about Claude models, Anthropic research, or the Claude ecosystem

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Poppins', system-ui, sans-serif;
  --font-body:    'Lora', Georgia, serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-default);

  /* canvas — official Anthropic light, warm off-white */
  --canvas:        #FAF9F5;
  --panel:         #F0EDE5;   /* card background */
  --elevated:      #E8E4DC;   /* nested surfaces */

  /* accent — Anthropic orange */
  --accent-1:      #D97757;
  --accent-2:      #C86040;   /* darker variant for gradient */
  --accent-dim:    rgba(217,119,87,0.12);
  --accent-muted:  rgba(217,119,87,0.06);
  --on-accent:     #FAF9F5;

  /* text */
  --text-primary:   #141413;  /* official Anthropic dark */
  --text-secondary: #736B5D;  /* warm gray */
  --text-muted:     #6E6C61;  /* official Anthropic mid-gray */

  /* borders — warm, never cool gray */
  --border-default: #E8E4DC;
  --border-accent:  rgba(217,119,87,0.25);

  /* semantic */
  --positive: #2E7D32;        /* warm green — not the default neon */
  --negative: #C0392B;        /* warm red */

  /* spacing — generous editorial */
  --gap-section:   40px;
  --gap-element:   24px;
  --gap-card:      16px;
  --pad-container: 28px;

  /* radius */
  --radius-card:  10px;
  --radius-pill:  6px;
  --radius-btn:   8px;
}
```

## Typography

Two fonts: Poppins (headers/UI) + Lora (body copy). The Lora serif body is the fingerprint of this style.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700&family=Lora:wght@400;700&display=swap">
```

| Role | Font | Weight | Case | Size | Notes |
|------|------|--------|------|------|-------|
| Hero title | Poppins | 700 | UPPERCASE | 56-72px | letter-spacing 0.02em |
| Section label | Poppins | 700 | UPPERCASE | 11px | letter-spacing 0.14em, accent |
| Card title | Poppins | 700 | UPPERCASE | 16px | letter-spacing 0.06em |
| Body | Lora | 400 | Sentence | 14px | line-height 1.65 — MUST be Lora |
| Feature text | Lora | 400 | Sentence | 13px | line-height 1.6, text-secondary |
| Metadata | Poppins | 400 | Sentence | 11px | text-muted, letter-spacing 0.06em |
| Badge | Poppins | 700 | UPPERCASE | 11px | letter-spacing 0.05em |

**Body copy MUST be Lora.** Never swap Lora for a sans-serif body. This is the non-negotiable rule.

**No Bebas Neue.** Display type is Poppins only.

## Decorative DNA

### Gradient text (permitted on hero and major section headers)

```css
.gradient-text {
  background: linear-gradient(135deg, #D97757 30%, #C86040 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  color: transparent;
}
```

### Cards

Warm surface with gentle shadow — the Anthropic card feel:

```css
.card {
  background: var(--panel);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-card, 10px);
  padding: 24px;
  box-shadow: 0 2px 12px rgba(0,0,0,0.06);
}
```

No gradient borders — Anthropic uses solid warm borders.

### Badges

```css
.badge {
  background: var(--accent-dim);
  border: 1px solid var(--border-accent);
  border-radius: var(--radius-pill, 6px);
  color: var(--accent-1);
  font: 700 11px/1 'Poppins', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 4px 10px;
}
```

### Feature dots

```css
.feat-dot {
  width: 5px;
  height: 5px;
  border-radius: 50%;
  background: var(--accent-1);
  flex-shrink: 0;
  margin-top: 6px;
}
```

### Section dividers

```css
.section-divider {
  border: none;
  border-top: 1px solid var(--border-default);
  margin: 0;
}
```

### Footer

```css
.footer {
  border-top: 1px solid var(--border-default);
  padding-top: 16px;
  font: 400 11px/1 'Poppins', sans-serif;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.06em;
  font-variant-caps: small-caps;
}
```

## Layout rules

```
alignment:    left-aligned
canvas-feel:  warm, open, editorial — generous padding
hero:         large Poppins headline + Lora subtext, accent on key terms
cards:        surface bg, border-default, generous internal padding (24-28px)
sections:     separated by border-default horizontal rules
grid:         max 4-col, but 2-col is the Anthropic preference for readability
```

## Style verification checklist

- [ ] Canvas is `#FAF9F5` — must have warm cream cast, never pure white or cool white
- [ ] Body copy is Lora serif — never swapped for sans-serif
- [ ] All borders use warm grays (`#E8E4DC` range) — never cool grays
- [ ] `box-shadow: 0 2px 12px rgba(0,0,0,0.06)` on cards — gentle, not heavy
- [ ] Accent (`#D97757`) on labels and key terms only — not large fills
- [ ] No Bebas Neue, no dark backgrounds

## Forbidden

No dark backgrounds. No cool grays. No sans-serif body copy (Lora is non-negotiable for paragraph text). No second accent color. No high-contrast harsh edges. No Bebas Neue. No gradient borders — Anthropic uses solid warm borders.

## File: references/styles/clean-minimal.md

# clean-minimal — Alternative Style

Light background, single accent, generous whitespace, no glow, thin neutral borders. Use when the user wants an editorial, magazine, or corporate feel — or explicitly asks for "minimal", "clean", "airy", "editorial".

Proves the token-swap mechanism: same token structure as `aizfographics-style`, different values.

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'IBM Plex Serif', Georgia, serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  /* canvas — light by default */
  --canvas:        #FAFAFA;
  --panel:         #FFFFFF;
  --elevated:      #F2F2F2;

  /* text */
  --text-primary:   #111111;
  --text-secondary: #4A4A4A;
  --text-muted:     #747474;
  --on-accent:      #FFFFFF;

  /* accent — single color, no pair */
  --accent-1: #0F6E56;
  --accent-2: #0F6E56;   /* identical on purpose — no gradient text */

  /* semantic */
  --positive: #1B8A3B;
  --negative: #B0202F;

  /* spacing — generous */
  --gap-section: 56px;
  --gap-element: 24px;
  --gap-card:    20px;
  --pad-container: 32px;

  /* radius — slight */
  --radius-card: 4px;
  --radius-pill: 2px;
  --radius-btn:  4px;
}
```

Dark mode variant available on request, but the style's intent is light.

## Typography

### Default pair: Inter + IBM Plex Serif

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Serif:wght@400;700&family=Inter:wght@400;500;700&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | IBM Plex Serif | 700 | Title Case | 44–56px |
| Section title | Inter | 700 | Title Case | 20–24px |
| Card title | Inter | 700 | Title Case | 15–18px |
| Body | Inter | 400 | Sentence | 14–16px |
| Caption | Inter | 400 | Sentence | 11–12px |

Notice: **NOT uppercase** — editorial uses title case. This is the intentional deviation from aizfographics-style.

### No gradient text

`.gradient-text` renders as flat `var(--accent-1)`. Minimalism means no decorative text treatments.

## Accent

Single color. No pair. One-brand feel.

Defaults to a deep teal `#0F6E56`. User can supply a brand color. `--accent-1` and `--accent-2` hold the same value so style-agnostic element code (which references both) still works.

## Decorative DNA

### Borders

1px solid `--elevated` or 1px solid `color-mix(in srgb, var(--text-primary) 10%, transparent)`. Full perimeter. No gradient, no glow.

```css
.card {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--text-primary) 10%, transparent);
  border-radius: var(--radius-card);
}
```

### No glow

```css
.hero-title { text-shadow: none; }
.key-card   { box-shadow: none; }
```

### No gradient overlays

Solid `--panel` on all containers. Rely on spacing and typography for hierarchy, not color layering.

### Background

Solid `--canvas`. Never vignette, never noise.

## Component DNA

- **Hero**: boxed or full-bleed with plenty of top/bottom padding.
- **Badges**: thin 1px border, no fill, `var(--accent-1)` text.
- **Cards**: outlined only, never filled, never gradient-border.
- **Connectors**: `var(--text-muted)` straight lines. Very thin (1px).
- **Footer**: `var(--text-muted)`, bottom-right.

## When to use

- Editorial layouts (long-form, article-style)
- Corporate or B2B infographics
- Print-oriented output
- Any time the user says "minimal", "clean", "airy", "editorial", "print"

## When NOT to use

- High-energy launch graphics → use aizfographics-style
- Gaming / crypto-native / web3 content → use aizfographics-style
- Content requiring multiple accent colors → use aizfographics-style

## File: references/styles/corporate.md

# corporate — Professional / B2B Style

Conservative, clean, boardroom-presentation feel. Navy + gold accents, Inter, moderate density. Approachable for stakeholders who don't want "crypto energy".

## When to use

- Investor decks translated to infographic
- Enterprise / B2B reports
- Regulatory-compliant content
- Formal partnership announcements
- Content for traditional finance audiences

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Merriweather', Georgia, serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  --canvas:        #FFFFFF;
  --panel:         #F7F8FA;
  --elevated:      #EDEFF3;

  --text-primary:   #0F1E3D;
  --text-secondary: #3A4A6B;
  --text-muted:     #617394;
  --on-accent:      #FFFFFF;

  --accent-1: #0F1E3D;
  --accent-2: #C5A046;

  --positive: #1B8A3B;
  --negative: #B0302D;

  --gap-section: 36px;
  --gap-element: 18px;
  --gap-card:    14px;
  --pad-container: 32px;

  --radius-card: 4px;
  --radius-pill: 12px;
  --radius-btn:  4px;
}
```

## Typography

### Pair: Inter + Merriweather (for display emphasis)

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Merriweather:wght@700;900&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Merriweather | 900 | Title Case | 42–56px |
| Section title | Inter | 700 | Title Case | 18–22px |
| Card title | Inter | 600 | Title Case | 15–17px |
| Body | Inter | 400 | Sentence | 14–16px |
| Caption | Inter | 500 | Sentence | 11–12px |
| KPI value | Merriweather | 700 | Sentence | 32–44px |

## Decorative DNA

### Borders

Simple 1px borders in a soft neutral. Rounded 4px corners. Gold accent line above cards for emphasis where needed.

```css
.card {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--text-primary) 8%, transparent);
  border-radius: 4px;
}
.card-featured {
  border-top: 3px solid var(--accent-2);
}
```

Note: single-sided border allowed here — corporate convention (hero card with a gold top rule is a specific visual idiom).

### No glow, subtle shadows only

```css
.card {
  box-shadow: 0 1px 3px rgba(15, 30, 61, 0.06);
}
.card-featured {
  box-shadow: 0 2px 8px rgba(15, 30, 61, 0.08);
}
```

### Dividers

Full-width horizontal rule at section boundaries, very light gray.

```css
.divider {
  height: 1px;
  background: color-mix(in srgb, var(--text-primary) 8%, transparent);
  margin: 24px 0;
}
```

## Component DNA

- **Hero**: boxed with generous padding. Subtitle below. Optional date/ID stamp top-right.
- **Badges**: rounded pill, navy border, navy text (or gold accent for featured status).
- **Cards**: white bg, subtle shadow, thin border. "Featured" cards get gold top-rule.
- **KPI values** in Merriweather for presence; labels in Inter for clarity.
- **Connectors**: navy thin lines. No accent color on flow arrows.
- **Footer**: horizontal rule above, attribution in `--text-muted` uppercase tiny.

## Charts

Navy primary, gold secondary. No gradients on chart elements — flat fills only.

## When to use

- Corporate reports
- Investor / board materials
- Regulatory-conservative content
- B2B partnership announcements

## When NOT to use

- Consumer-facing marketing → use aizfographics-style
- Gaming content → use retro or aizfographics
- Technical specs → use blueprint

## File: references/styles/cyberpunk.md

# cyberpunk — Neon Dystopia

Magenta + cyan neon on black. Scan lines, glitches, hard shadows. Maximalist accent usage. Use when the subject IS cyberpunk-coded (cyberpunk games, dystopian themes, synth/vaporwave content).

## When to use

- Cyberpunk games / lore content
- Synth / vaporwave aesthetic
- "Neon city" themed projects
- Hacking / security-themed content (ethically framed)
- Album art, event posters

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Orbitron', system-ui, sans-serif;
  --font-body:    'Share Tech Mono', ui-monospace, monospace;
  --font-mono:    'Share Tech Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  --canvas:        #0A0014;
  --panel:         #14001F;
  --elevated:      #1F002E;

  --text-primary:   #F0E6FF;
  --text-secondary: #B399CC;
  --text-muted:     #886BA6;
  --on-accent:      #0A0014;

  --accent-1: #FF00E6;
  --accent-2: #00F0FF;

  --positive: #00FF88;
  --negative: #FF3366;

  --gap-section: 28px;
  --gap-element: 16px;
  --gap-card:    12px;
  --pad-container: 24px;

  --radius-card: 0;
  --radius-pill: 0;
  --radius-btn:  0;
}
```

## Typography

### Pair: Orbitron + Share Tech Mono

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Share+Tech+Mono&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Orbitron | 900 | UPPERCASE | 56–76px |
| Section title | Orbitron | 700 | UPPERCASE | 18–22px |
| Card title | Orbitron | 700 | UPPERCASE | 14–16px |
| Body | Share Tech Mono | 400 | Sentence | 13–15px |
| Caption | Share Tech Mono | 400 | UPPERCASE | 10–11px |

## Decorative DNA

### Gradient text — cross-hue

Unlike aizfographics (same-hue), cyberpunk uses full magenta-cyan cross-hue gradient:

```css
.hero-title {
  background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  text-shadow: 0 0 20px color-mix(in srgb, var(--accent-1) 50%, transparent);
}
```

### Hard neon glows

```css
.card-featured {
  box-shadow:
    0 0 20px color-mix(in srgb, var(--accent-1) 40%, transparent),
    0 0 40px color-mix(in srgb, var(--accent-1) 20%, transparent),
    inset 0 0 10px color-mix(in srgb, var(--accent-1) 15%, transparent);
}
```

### Scan lines overlay

```css
.infographic-canvas::before {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(255, 255, 255, 0.025) 2px,
    rgba(255, 255, 255, 0.025) 3px
  );
  z-index: 1;
}
```

### Sharp borders, high contrast

```css
.card {
  background: var(--panel);
  border: 1px solid var(--accent-1);
  border-radius: 0;
  position: relative;
}
.card::before {
  content: '';
  position: absolute;
  top: -1px; left: -1px; right: -1px; bottom: -1px;
  border: 1px solid var(--accent-2);
  opacity: 0.4;
  transform: translate(3px, 3px);
  pointer-events: none;
}
```

The "double border offset" creates a chromatic-aberration feel.

### Glitch text (sparingly)

```css
.glitch {
  position: relative;
  color: var(--text-primary);
}
.glitch::before,
.glitch::after {
  content: attr(data-text);
  position: absolute;
  inset: 0;
}
.glitch::before {
  color: var(--accent-1);
  transform: translate(-2px, 0);
  clip-path: inset(0 0 50% 0);
}
.glitch::after {
  color: var(--accent-2);
  transform: translate(2px, 0);
  clip-path: inset(50% 0 0 0);
}
```

## Component DNA

- **Hero**: large, glitchy, magenta-cyan gradient. Often with scan lines in the background.
- **Badges**: sharp rectangular, magenta or cyan border, uppercase mono text.
- **Cards**: black panel, neon border, offset double-border for chromatic aberration.
- **Connectors**: bright accent lines, often dashed for "digital signal" feel.
- **Charts**: magenta + cyan palette, glow on key segments.

## When to use

- Cyberpunk games / media
- Synthwave / vaporwave content
- Dystopian / near-future themes
- Edgy product launches in crypto/tech

## When NOT to use

- Professional / enterprise content → use corporate
- Calm / educational content → use editorial or clean-minimal
- Most crypto projects (even "futuristic" ones read better in aizfographics default)

## File: references/styles/editorial.md

# editorial — Magazine-Style Layout

Long-form article feel. Serif display type, generous whitespace, single-column body. Evokes thoughtful analysis and newsroom authority.

## When to use

- Research reports
- Market commentary
- Thought-leadership pieces
- Explainers with narrative arc
- Print-oriented output

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Playfair Display', Georgia, serif;
  --font-body:    'Source Sans Pro', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  --canvas:        #F8F6F0;
  --panel:         #FFFFFF;
  --elevated:      #EFEAE0;

  --text-primary:   #1A1A1A;
  --text-secondary: #3A3A3A;
  --text-muted:     #717171;
  --on-accent:      #F8F6F0;

  --accent-1: #B0352A;
  --accent-2: #B0352A;

  --positive: #1B8A3B;
  --negative: #B0352A;

  --gap-section: 48px;
  --gap-element: 20px;
  --gap-card:    16px;
  --pad-container: 40px;

  --radius-card: 0;
  --radius-pill: 0;
  --radius-btn:  0;
}
```

## Typography

### Pair: Playfair Display + Source Sans Pro

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400&family=Source+Sans+Pro:wght@400;600;700&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Playfair Display | 900 | Title Case | 48–64px |
| Subtitle / deck | Playfair Display | 400 italic | Sentence | 18–22px |
| Section title | Source Sans Pro | 700 | UPPERCASE | 13–14px (small caps vibe) |
| Card title | Playfair Display | 700 | Title Case | 20–24px |
| Body | Source Sans Pro | 400 | Sentence | 15–17px |
| Byline / meta | Source Sans Pro | 600 | UPPERCASE | 10–11px |
| Pull quote | Playfair Display | 400 italic | Sentence | 22–28px |

Body line-height: 1.55 (airier than default 1.5).

## Decorative DNA

### Borders

Hairlines. 1px solid in neutral gray, never accent.

```css
.divider {
  height: 1px;
  background: color-mix(in srgb, var(--text-primary) 15%, transparent);
  margin: 32px 0;
}
.card {
  border-top: 1px solid color-mix(in srgb, var(--text-primary) 12%, transparent);
  border-bottom: 1px solid color-mix(in srgb, var(--text-primary) 12%, transparent);
  padding: 16px 0;
  background: transparent;
}
```

Note: the "never single-sided" rule from aizfographics-style is relaxed here — editorial tradition uses top/bottom rules for article dividers.

### Drop caps (signature)

```css
.lead-para::first-letter {
  font-family: 'Playfair Display', serif;
  font-weight: 900;
  font-size: 4em;
  line-height: 0.85;
  float: left;
  margin: 0.05em 0.1em 0 0;
  color: var(--accent-1);
}
```

### No glow, no gradients

```css
.hero-title { text-shadow: none; }
.kpi-card   { box-shadow: none; }
.gradient-text {
  background: none;
  -webkit-text-fill-color: var(--accent-1);
  color: var(--accent-1);
}
```

### Pull-quote treatment

```css
.pull-quote {
  border-left: 4px solid var(--accent-1);
  padding-left: 20px;
  font: italic 400 22px/1.4 'Playfair Display', serif;
  color: var(--text-primary);
  margin: 24px 0;
}
```

This is the one place single-sided borders are allowed in editorial — it's a typographic convention.

## Component DNA

- **Hero**: boxed or centered, always with a subtitle/deck below. Byline and date above or below title.
- **Badges**: thin border + uppercase tiny text. Rectangular.
- **Cards**: mostly borderless; dividers between instead.
- **Charts**: simple, restrained. Single color, minimal legend.
- **Footer**: attribution + date + author.

## When to use

- Long-form articles
- Research and analysis
- "Annual report" style pieces
- Narrative-driven explainers

## When NOT to use

- Dashboard / data-heavy content → use aizfographics-style
- Technical specs → use blueprint
- Gaming content → use retro or aizfographics

## File: references/styles/forge.md

# forge — Industrial Smelting Style

Concept: Industrial smelting floor. Data is a batch report from a furnace. Dense, compressed, zero waste.

> **Font-rule override.** This style uses 1 font (JetBrains Mono only), overriding the SKILL.md "2 fonts default." Industrial batch reports are monospace top-to-bottom — units, values, timestamps all share the same face. Adding a body font softens the dense-data identity.

## When to use

- Industrial data, manufacturing metrics
- Batch processing / pipeline reports
- Dense financial or operational dashboards
- Protocol yield and throughput metrics
- Any content that benefits from a heavy, compressed, no-whitespace aesthetic

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'JetBrains Mono', ui-monospace, monospace;
  --font-body:    'JetBrains Mono', ui-monospace, monospace;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;

  /* canvas */
  --canvas:        #0F0A04;   /* warm brown-black */
  --panel:         #150D05;
  --elevated:      #1C1205;

  /* text */
  --text-primary:   #F0A050;  /* primary values — amber */
  --text-secondary: #C06010;  /* labels */
  --text-muted:     #A37131;  /* metadata */
  --on-accent:      #0F0A04;

  /* accent */
  --accent-1: #E07B20;        /* ember orange — active values and yield metrics */
  --accent-2: #E07B20;        /* single accent, no pair rotation in this theme */

  /* borders */
  --border: #2A1800;

  /* semantic */
  --positive: #8BC34A;        /* yield up, nominal */
  --negative: #D84315;        /* critical, failure */

  /* dim structural */
  --dim: #3A1800;

  /* spacing — compressed, no whitespace decoration */
  --gap-section:   16px;
  --gap-element:   8px;
  --gap-card:      4px;
  --pad-container: 12px;

  /* radius — none */
  --radius-card:  0px;
  --radius-pill:  0px;
  --radius-btn:   0px;
}
```

## Typography

Monospace only. Compressed line-height. Units always attached to values.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap">
```

| Role | Weight | Case | Size | Line-height |
|------|--------|------|------|-------------|
| Batch header / title | 700 | UPPERCASE | 16-20px | 1.2 |
| Item label | 700 | UPPERCASE | 11-12px | 1.2 |
| Value | 400 | as-is | 14-16px | 1.2 |
| Metadata | 400 | as-is | 10-11px | 1.2 |

Units always abbreviated and attached: `1,420C`, `68% YIELD`, `284 atm`.

## Layout rules

### Dense grid (primary structure)

Two-column key/value layout as the default unit. No whitespace as decoration.

```html
<div class="forge-batch">
  <div class="forge-header">
    <span class="forge-id">BATCH-2047</span>
    <span class="forge-temp">1,420C</span>
    <span class="forge-pressure">284 atm</span>
    <span class="forge-status badge-pill badge-active">NOMINAL</span>
  </div>
  <div class="forge-divider">━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━</div>
  <div class="forge-rows">
    <div class="forge-row">
      <span class="forge-key">RUN TIME</span>
      <span class="forge-val">04:22:18</span>
    </div>
    <div class="forge-row">
      <span class="forge-key">YIELD</span>
      <span class="forge-val">68%</span>
    </div>
    <div class="forge-row">
      <span class="forge-key">OUTPUT</span>
      <span class="forge-val">2,840 kg</span>
    </div>
  </div>
</div>

<style>
.forge-batch {
  background: var(--panel, #150D05);
  border: 1px solid var(--border, #2A1800);
  border-radius: 0;
  padding: 12px;
  font-family: 'JetBrains Mono', monospace;
}

.forge-header {
  display: flex;
  gap: 16px;
  align-items: center;
  margin-bottom: 6px;
}

.forge-id {
  font: 700 12px/1 monospace;
  color: var(--text-primary, #F0A050);
  letter-spacing: 0.04em;
}

.forge-temp, .forge-pressure {
  font: 400 11px/1 monospace;
  color: var(--text-secondary, #C06010);
}

.forge-divider {
  font: 400 10px/1 monospace;
  color: var(--dim, #3A1800);
  margin: 6px 0;
  letter-spacing: -0.02em;
}

.forge-rows { display: flex; flex-direction: column; gap: 4px; }

.forge-row {
  display: grid;
  grid-template-columns: 1fr auto;
  gap: 8px;
}

.forge-key {
  font: 700 11px/1.2 monospace;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--text-secondary, #C06010);
}

.forge-val {
  font: 400 13px/1 monospace;
  color: var(--text-primary, #F0A050);
  font-variant-numeric: tabular-nums;
  text-align: right;
}
</style>
```

### Yield / fill bars

No rounded ends. Flat rectangle. No gradient on fill. Use `flat-bar` from `progress-bars.md`.

For text-mode yield bars (like batch summary header):

```html
<div class="forge-yield-bar">
  <span class="forge-key">YIELD</span>
  <span class="forge-fill">[████████░░░░]</span>
  <span class="forge-val">68%</span>
</div>

<style>
.forge-yield-bar {
  display: flex;
  gap: 10px;
  align-items: center;
  font-family: monospace;
}
.forge-fill { color: var(--accent-1, #E07B20); letter-spacing: -0.02em; }
</style>
```

### Status labels

ALL CAPS in small-caps style. Use `status-pill` badge variant from `badges.md`.

```css
.badge-pill {
  font: 700 10px/1 monospace;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  border-radius: 0;    /* hard edge in forge */
}
```

## Decorative DNA

Hard rectangles only. No rounding anywhere. Dense column grids.

```css
/* All cards */
.card {
  background: var(--panel);
  border: 1px solid var(--border, #2A1800);
  border-radius: 0;
  padding: 12px;
}
```

No gradient borders. No glow. No glow. No icons (weight carried by data density).

## Gradient text

Disabled.

## Progress bar override

Use `flat-bar` variant from `progress-bars.md`. No rounded ends. Fill color: `var(--accent-1)` (#E07B20). No gradient.

## Badge override

Use `status-pill` variant. ALL CAPS, border-radius 0, monospace font.

## Step-connector override

Square badges, monospace labels, ember orange fill.

## Style verification checklist

- [ ] All borders use `#2A1800`, not generic dark colors
- [ ] No rounded corners anywhere
- [ ] Monospace only — no sans-serif, no serif
- [ ] Dense layout: `--gap-card: 4px`, `--pad-container: 12px`
- [ ] No gradients on fills or borders
- [ ] No icons
- [ ] Units attached to values (`1,420C`, `68%`, not `1420` and `°C`)

## What to avoid

Whitespace as decoration, rounded corners, soft colors, blue tones, any non-orange accent, gradients, icons, glow effects.

## File: references/styles/glassmorphism.md

# glassmorphism — Glassmorphism Dark Style

Dark background with frosted-glass card effects, gold accent for KPIs. User's preferred style for growth hacking social infographics.

## When to Use

- Growth hacking case study infographics (default for this content type)
- Any compact social media infographic where the user hasn't specified another style
- When the user says "glassmorphism" or "glass style"

## When NOT to Use

- Full-size bento-box infographics with many sections (use `aizfographics-style`)
- Technical/developer-focused content (use `blueprint`)
- Editorial long-form (use `editorial`)

## CSS Variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Libre Baskerville', Georgia, serif;
  --font-body:    'DM Sans', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--glass-border);

  --canvas:        #080808;
  --body-bg:       #050505;
  --text-primary:   #FFFFFF;
  --text-secondary: rgba(255, 255, 255, 0.6);
  --text-muted:     rgba(255, 255, 255, 0.45);
  --text-dim:       rgba(255, 255, 255, 0.2);
  --accent-1: #D4A843;
  --accent-2: #B8922F;
  --glass-bg:       rgba(255, 255, 255, 0.05);
  --glass-bg-deep:  rgba(255, 255, 255, 0.01);
  --glass-bg-end:   rgba(255, 255, 255, 0.03);
  --glass-border:   rgba(255, 255, 255, 0.07);
  --glass-shine:    rgba(255, 255, 255, 0.04);
  --glass-inner-top: rgba(255, 255, 255, 0.06);
  --canvas-border:  rgba(255, 255, 255, 0.04);
  --divider:        rgba(255, 255, 255, 0.06);
  --footer-divider: rgba(255, 255, 255, 0.04);
}
```

## Typography

### Fonts: Libre Baskerville (serif display) + DM Sans (body)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:wght@400;700&family=DM+Sans:wght@400;500;700&display=swap" rel="stylesheet">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Libre Baskerville | 700 | Sentence | 42px |
| Hero gold highlight | Libre Baskerville | 700 | Sentence | 42px (gradient text) |
| KPI number | Libre Baskerville | 700 | As-is | 56px |
| Card title / label | DM Sans | 700 | UPPERCASE | 14px, letter-spacing 0.1em |
| Card body | DM Sans | 400 | Sentence | 16px, line-height 1.55 |
| Source / footer | DM Sans | 400 | Sentence | 12px |

## Glassmorphism Card DNA

The signature visual element. Three layered effects create the frosted-glass look:

```css
.card {
  background: linear-gradient(165deg,
    rgba(255,255,255,0.05) 0%,
    rgba(255,255,255,0.01) 60%,
    rgba(255,255,255,0.03) 100%);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-radius: 12px;
  border: 1px solid rgba(255,255,255,0.07);
  box-shadow: inset 0 1px 0 rgba(255,255,255,0.06);
  position: relative;
  overflow: hidden;
}
.card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 200%;
  background: linear-gradient(135deg, rgba(255,255,255,0.04) 0%, transparent 100%);
  pointer-events: none;
}
```

**Critical:** Card child elements must have `position: relative` to render above the `::before` pseudo-element.

## Gold Gradient Text

```css
.hero span {
  background: linear-gradient(135deg, #D4A843 0%, #B8922F 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
```

## Canvas Background

```css
body { background: #050505; }
.canvas {
  background: radial-gradient(ellipse at 50% 0%, rgba(30,30,27,0.4) 0%, #080808 50%, #000000 100%);
  border: 1px solid rgba(255,255,255,0.04);
  border-radius: 12px;
}
```

## Dividers

Hero-to-content: `1px solid rgba(255,255,255,0.06)`, `padding-bottom: 28px`, `margin-bottom: 36px`
Footer: `1px solid rgba(255,255,255,0.04)`, `margin-top: 28px`, `padding-top: 14px`

## Export Notes

- Root element class: `.canvas` (not `.infographic-canvas`)
- Export requires `--selector ".canvas"` flag
- Width: 1920px, content-driven height

## Verification Checklist

- [ ] Dark body (#050505) with radial gradient canvas (#080808)
- [ ] All cards have backdrop-filter blur(12px)
- [ ] Card `::before` pseudo-element for diagonal shine
- [ ] Card children have `position: relative`
- [ ] Gold accent (#D4A843) on KPI numbers only
- [ ] Hero highlight uses gradient text
- [ ] No emoji anywhere
- [ ] No em dashes anywhere
- [ ] Source attribution bottom-right, rgba(255,255,255,0.2)

## File: references/styles/glasspaper.md

# glasspaper — Frosted Panel Style

Concept: Frosted panels floating on a deep dark field. Depth through opacity layering, never blur.

Semi-transparent cards on a deep blue-navy or purple-navy base. Hierarchy built entirely from fill opacity — no visible dividers. No backdrop-filter. No glow.

## When to use

- Dashboard-style layouts with layered data
- Data with natural hierarchy (nested metrics, contained sub-sections)
- Elegant, modern dark-theme infographics without the density of forge/terminal
- Any context where depth and layering matter more than precision

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Inter', system-ui, sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-primary);

  /* canvas — two valid base colors, choose by warmth */
  --canvas:          #0D1B2A;   /* default: cool blue-navy */
  /* --canvas:       #1A0A2E;   warm variant: purple-navy */

  /* card fills — opacity only, never flat colors */
  --panel:           rgba(255,255,255,0.06);
  --elevated:        rgba(255,255,255,0.03);

  /* card borders */
  --border-primary:  rgba(255,255,255,0.12);
  --border-secondary: rgba(255,255,255,0.06);

  /* text — always tinted, never pure white */
  --text-primary:    #C9B8F0;   /* pale violet-white */
  --text-secondary:  #8AB4D4;   /* pale blue */
  --text-muted:      rgba(255,255,255,0.48);
  --on-accent:       #0D1B2A;

  /* accent — chosen per infographic from the standard pairs */
  --accent-1: #C9B8F0;          /* default: pale violet */
  --accent-2: #8AB4D4;          /* default: pale blue */

  /* semantic */
  --positive: #00D018;
  --negative: #D0002D;

  /* spacing */
  --gap-section:     32px;
  --gap-element:     16px;
  --gap-card:        12px;
  --pad-container:   24px;

  /* radius — the one theme where soft edges are correct */
  --radius-card:  7px;
  --radius-pill:  5px;
  --radius-btn:   6px;
}
```

## Typography

Sans-serif for body. Monospace for values and codes. Hierarchy via opacity, not size.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=JetBrains+Mono:wght@400;700&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Inter | 700 | UPPERCASE | 48-64px |
| Section title | Inter | 700 | UPPERCASE | 18-22px |
| Card title | Inter | 600 | UPPERCASE | 14-16px |
| Value / metric | JetBrains Mono | 700 | as-is | 20-36px |
| Body | Inter | 400 | Sentence | 13-15px |
| Caption / code | JetBrains Mono | 400 | as-is | 11-12px |

## Decorative DNA

### Card layering (primary depth technique)

Two levels of opacity. Never more than 2.

```css
/* Outer card */
.card-outer {
  background: rgba(255,255,255,0.06);
  border: 1px solid rgba(255,255,255,0.12);
  border-radius: 7px;
  padding: 20px;
}

/* Inner card (nested) */
.card-inner {
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.06);
  border-radius: 5px;
  padding: 14px;
}
```

### No backdrop-filter

```css
/* NEVER */
/* backdrop-filter: blur(12px); */
/* -webkit-backdrop-filter: blur(12px); */
```

Frosted effect is achieved through fill opacity alone.

### No glows or drop shadows

```css
/* NEVER */
/* box-shadow: 0 0 20px rgba(var(--accent-1), 0.3); */
/* filter: drop-shadow(...); */
```

### Spacing as separator

Sections are separated by gap only. No visible divider lines, no `<hr>`, no border-bottom between sections.

### Gradient text (permitted)

Subtle, same-hue:

```css
.gradient-text {
  background: linear-gradient(135deg, #C9B8F0, #8AB4D4);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
```

## Badge / status pill

Use `inline-tag` variant from `badges.md`. Opacity-based, no border.

```css
.inline-tag {
  background: rgba(255,255,255,0.10);
  color: var(--text-primary, #C9B8F0);
  border-radius: 4px;
  padding: 3px 8px;
}
```

## Progress bar

Use `rounded-bar` variant from `progress-bars.md`. Accent fill with soft radius.

## Step-connector

Circle badges, semi-transparent connector line at `rgba(255,255,255,0.20)`.

## Style verification checklist

- [ ] Canvas is `#0D1B2A` or `#1A0A2E` — not pure black, not generic dark
- [ ] Card fills are `rgba(255,255,255,x)` — never flat `#hex` backgrounds on cards
- [ ] Text is tinted, not pure white (`#C9B8F0` or `#8AB4D4`)
- [ ] `border-radius` on all cards: 6-8px
- [ ] No `backdrop-filter: blur` anywhere
- [ ] No glow effects, no drop shadows
- [ ] Spacing separates sections — no visible divider elements

## What to avoid

`backdrop-filter: blur`, glow effects, pure white text, pure black background (#000 or #111), hard borders on cards, monospace-only typography.

## File: references/styles/grok-dark.md

# grok-dark — Brutalist Monochrome Style

Source: xAI brand identity — monochrome, brutalist by design, rejects all tech-brand softness
Concept: Absolute monochrome. True black field, maximum-weight condensed type, zero color. Raw capability through contrast alone.

```
canvas-fit: [bento-box, poster, editorial]
```

## When to use

- Grok or xAI product and model infographics
- Analyses of Grok capabilities or xAI research
- Any content explicitly requesting the Grok or xAI brand style
- Auto-selected when content is primarily about Grok models or xAI products

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Inter', system-ui, sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-default);

  /* canvas — as close to true black as exists without being #000 */
  --canvas:        #080808;
  --panel:         #111111;
  --elevated:      #1A1A1A;

  /* no color — pure monochrome */
  --accent-1:      #F5F5F5;   /* set to primary text to avoid broken color-mix calls */
  --accent-2:      #888888;
  --on-accent:     #080808;

  /* text */
  --text-primary:   #F5F5F5;
  --text-secondary: #888888;
  --text-muted:     #7C7C7C;

  /* borders */
  --border-default: rgba(255,255,255,0.08);
  --border-strong:  rgba(255,255,255,0.16);

  /* semantic — no color; convey via position and weight only */
  --positive: #F5F5F5;
  --negative: #888888;

  /* spacing — compressed */
  --gap-section:   20px;
  --gap-element:   12px;
  --gap-card:      8px;
  --pad-container: 20px;

  /* radius — ZERO everywhere */
  --radius-card:  0px;
  --radius-pill:  0px;
  --radius-btn:   0px;
}
```

## Typography

Condensed heavy sans. Inter at weight 900, or system-ui at weight 900 for true condensed effect.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700;900&display=swap">
```

| Role | Font | Weight | Case | Size | Notes |
|------|------|--------|------|------|-------|
| Hero | Inter | 900 | ALL CAPS | 48-64px | letter-spacing 0.10-0.14em |
| Section label | Inter | 700 | ALL CAPS | 11px | letter-spacing 0.12em, text-secondary |
| Card title | Inter | 700 | ALL CAPS | 14-16px | letter-spacing 0.08em |
| Body | Inter | 400 | Sentence | 13px | line-height 1.5, text-secondary |
| Metadata | Inter | 500 | Sentence | 10px | text-muted, letter-spacing 0.08em |
| Code | monospace | 400 | as-is | 12px | for data or code refs |

ALL CAPS for all headlines — no exceptions. Weight 900 for display type.

## Decorative DNA

### Vertical bar dividers (signature element)

Between major section columns — the canonical Grok structural marker:

```css
.grok-vbar {
  width: 2px;            /* or 3px for major section separation */
  background: var(--text-primary);
  align-self: stretch;
  flex-shrink: 0;
}
```

Not horizontal rules. Vertical bars at 2-3px solid text-primary between columns.

### Cards

Hard rectangles. No softness.

```css
.card {
  background: var(--panel);
  border: 1px solid var(--border-default);
  border-radius: 0;      /* ZERO — absolute rule */
  padding: 16px;
}
```

### Tags / badges

Hard rectangle, text-primary border, no fill:

```css
.tag {
  background: transparent;
  border: 1px solid var(--text-primary);
  border-radius: 0;      /* no rounding */
  color: var(--text-primary);
  font: 700 10px/1 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 3px 8px;
}
```

No pill shapes, no circles, no status dots — squares only.

### No gradient, no glow, no shadow

```css
/* NEVER in grok-dark */
/* text-shadow, box-shadow, background gradient, filter */
```

## Layout rules

```
alignment:     left-aligned, no centering
border-radius: ZERO everywhere — absolute, no exceptions
dividers:      2-3px solid text-primary VERTICAL bars between major sections
cards:         hard rectangles, no softness
spacing:       compressed — no breathing room
hero:          ALL CAPS, weight 900, full width
```

## Gradient text

Disabled entirely. No gradient text anywhere.

## Style verification checklist

- [ ] Canvas is `#080808` — cool near-black, no warmth
- [ ] Zero border-radius everywhere — no exceptions
- [ ] ALL CAPS for all headline text
- [ ] Weight 900 for display type
- [ ] Vertical bar dividers (2-3px) between sections — not horizontal rules
- [ ] No color of any kind
- [ ] No glow, shadow, or gradient

## Forbidden

No color accent of any kind. No border-radius anywhere (0 is absolute). No gradient text. No rounded shapes (including pills, circles, status dots). No warmth. No shadow or glow. No lowercase display type.

## File: references/styles/growth-hacking.md

# growth-hacking — Growth Hacking Infographic Style

Dark charcoal canvas, refined gold accent, serif headings. Professional, authoritative, data-confident. Inspired by editorial finance/GEO infographics.

## When to Use

- Growth hacking tactics, metrics, A/B testing frameworks
- Marketing strategy visuals with authoritative tone
- Startup/business growth data
- Comparison tables (what works vs what doesn't)

## When NOT to Use

- Playful or casual content (use `bold-graphic`)
- Code-heavy / technical deep-dives (use `blueprint`)
- Educational / academic (use `hand-drawn-edu`)

## CSS Variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Libre Baskerville', Georgia, serif;
  --font-body:    'DM Sans', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  /* canvas — charcoal, not near-black */
  --canvas:        #1A1A1A;
  --panel:         #222222;
  --elevated:      #2A2A2A;

  /* text */
  --text-primary:   #FFFFFF;
  --text-secondary: #B0B0B0;
  --text-muted:     #888888;
  --on-accent:      #1A1A1A;

  /* accent pair — refined gold, not amber */
  --accent-1: #D4A843;
  --accent-2: #C4963A;

  /* semantic */
  --positive: #4ADE80;
  --negative: #F87171;

  /* spacing */
  --gap-section: 36px;
  --gap-element: 18px;
  --gap-card:    14px;
  --pad-container: 24px;

  /* radius */
  --radius-card:  8px;
  --radius-pill:  4px;
  --radius-btn:   6px;
}
```

## Typography

### Fonts: Libre Baskerville (serif display) + DM Sans (body)

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Libre+Baskerville:wght@400;700&family=DM+Sans:wght@400;500;700&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Libre Baskerville | 700 | Sentence (title case) | 64–88px |
| Section title | Libre Baskerville | 700 | Sentence | 24–32px |
| Card title / label | DM Sans | 700 | UPPERCASE | 14–18px |
| Body | DM Sans | 400 | Sentence | 14–16px |
| Caption / footnote | DM Sans | 400 | Sentence | 11–13px |
| KPI number | Libre Baskerville | 700 | — | 56–80px |
| Badge / tag | DM Sans | 700 | UPPERCASE | 10–12px |

Body `line-height: 1.6`. Hero `line-height: 1.1`.

### Accent Color Pairs

| # | `--accent-1` | `--accent-2` | Character | Best for |
|---|-------------|-------------|-----------|----------|
| 1 | `#D4A843` | `#C4963A` | Refined gold | Default — growth, marketing, business |
| 2 | `#D4A843` | `#4ADE80` | Gold + green | A/B test results, positive wins |
| 3 | `#D4A843` | `#60A5FA` | Gold + blue | Social proof, channel comparisons |

### Gradient Text

```css
.gradient-text {
  background: linear-gradient(30deg, var(--accent-1), var(--accent-2));
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}
```

## Decorative DNA

### Cards

Gradient border with gold accent — rounded corners (8px). Never single-sided borders.

```css
.card {
  border-radius: var(--radius-card);
  border: 1px solid transparent;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 15%, transparent),
      color-mix(in srgb, var(--accent-1) 35%, transparent)) border-box;
}
```

### KPI Number Highlight

Large serif numerals in gold, adjacent to white label:

```css
.kpi-number {
  font-family: 'Libre Baskerville', serif;
  font-size: 64px;
  font-weight: 700;
  color: var(--accent-1);
  line-height: 1;
}
```

### Section Dividers

Thin gold horizontal rules (1px, 20% opacity):

```css
.section-divider {
  height: 1px;
  background: linear-gradient(90deg,
    transparent,
    color-mix(in srgb, var(--accent-1) 20%, transparent) 30%,
    color-mix(in srgb, var(--accent-1) 20%, transparent) 70%,
    transparent);
  margin: var(--gap-section) 0;
}
```

### Badges

Gold text on gold-tinted bg, pill shape:

```css
.badge {
  display: inline-block;
  padding: 3px 10px;
  border-radius: var(--radius-pill);
  background: color-mix(in srgb, var(--accent-1) 12%, transparent);
  border: 1px solid color-mix(in srgb, var(--accent-1) 35%, transparent);
  color: var(--accent-1);
  font: 700 11px/1 'DM Sans', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.06em;
}
```

### Footer

`var(--text-muted)`, DM Sans 400, 11px, bottom-aligned. Source attribution right-aligned.

## Component DNA

### Hero Section

Left-aligned title, full-width charcoal bg. Gold badge above title. Subtitle in white. Optional gold divider below.

### Comparison Tables

Two-column bento-box. Left column: gold accent border. Right column: muted gray border. Clear "WHAT WORKS" vs "WHAT DOESN'T" headers.

### Action Cards

Numbered 1–4. Each card: dark panel, gold number, white title, grey description. Bordered with gold gradient.

### Copy Patterns Section

3-column grid of dark grey cards with gold top border. Monospace for template text examples.

## Verification Checklist

- [ ] Serif (Baskerville) headings, sans (DM Sans) body — never one font
- [ ] Gold accent throughout (#D4A843)
- [ ] All section/card headers: sentence case (not ALL CAPS)
- [ ] KPI numbers: large serif in gold
- [ ] Badges: uppercase DM Sans
- [ ] No emoji anywhere
- [ ] Dark charcoal background (#1A1A1A), not near-black
- [ ] Body copy flat colors (no gradients on text)

## File: references/styles/hand-drawn.md

# hand-drawn — Sketchnote Style

Casual, sketched, slightly imperfect. Cream paper, muted colors, Kalam/Caveat typography. For content that benefits from a personal, handmade feel.

## When to use

- Personal notes / "my take on X" content
- Workshop handouts, zine-style pieces
- Informal walkthroughs
- Creative / indie project announcements

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Kalam', cursive;
  --font-body:    'Architects Daughter', cursive;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  --canvas:        #F5EFE0;
  --panel:         #FFFBF0;
  --elevated:      #EDE5D0;

  --text-primary:   #2B2420;
  --text-secondary: #5A4E44;
  --text-muted:     #766B5F;
  --on-accent:      #F5EFE0;

  --accent-1: #D84B20;
  --accent-2: #3B7A9E;

  --positive: #2D8659;
  --negative: #B03030;

  --gap-section: 36px;
  --gap-element: 20px;
  --gap-card:    16px;
  --pad-container: 32px;

  --radius-card: 6px;
  --radius-pill: 12px;
  --radius-btn:  6px;
}
```

## Typography

### Pair: Kalam + Architects Daughter

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Kalam:wght@400;700&family=Architects+Daughter&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Kalam | 700 | Title Case | 44–56px |
| Section title | Kalam | 700 | Title Case | 22–26px |
| Card title | Architects Daughter | 400 | Title Case | 18–20px |
| Body | Architects Daughter | 400 | Sentence | 15–17px |
| Caption | Architects Daughter | 400 | Sentence | 12–13px |

> **Case-rule override.** Title Case + Sentence case, NOT UPPERCASE. Deviates from the SKILL.md "uppercase headers" default — the handmade aesthetic is broken by all-caps geometry.

Slight rotation on some elements adds handmade feel:
```css
.badge { transform: rotate(-1.5deg); }
.card { transform: rotate(0.3deg); }
```

## Decorative DNA

### Paper texture

```css
.infographic-canvas {
  background: var(--canvas);
  position: relative;
}
.infographic-canvas::before {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  opacity: 0.04;
  background-image: url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='200' height='200'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='0.7' numOctaves='2'/><feColorMatrix values='0 0 0 0 0.1  0 0 0 0 0.1  0 0 0 0 0.1  0 0 0 1 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>");
  mix-blend-mode: multiply;
}
```

### Hand-drawn borders (SVG-based)

Use SVG `<rect>` with wobbly path or CSS `border-radius: 255px 15px 225px 15px/15px 225px 15px 255px;` to approximate:

```css
.card {
  background: var(--panel);
  border: 2px solid var(--text-primary);
  border-radius: 255px 15px 225px 15px/15px 225px 15px 255px;
  padding: 16px 20px;
}
.card:nth-child(even) {
  border-radius: 15px 225px 15px 255px/255px 15px 225px 15px;
}
```

### Highlighter-style highlights

```css
.highlight {
  background: linear-gradient(180deg,
    transparent 55%,
    color-mix(in srgb, var(--accent-1) 35%, transparent) 55%,
    color-mix(in srgb, var(--accent-1) 35%, transparent) 90%,
    transparent 90%);
  padding: 0 2px;
}
```

### Doodle accents

Small hand-drawn arrows, stars, or underlines (inline SVG) placed as decorative accents near key elements. Keep sparse.

### No glow

Sketched content doesn't glow. Zero box-shadow on decorative elements.

## Component DNA

- **Hero**: Kalam bold title with a hand-drawn underline accent.
- **Badges**: rounded pills with irregular radius, slight rotation.
- **Cards**: paper-colored bg, dark outline, irregular border-radius.
- **Connectors**: wobbly SVG arrows with round stroke-linecap.
- **Numbers**: circled with hand-drawn circle outlines.

## When to use

- Personal blog graphics
- Indie project announcements
- Tutorial / sketchnote content
- Zine-style, low-fi pieces

## When NOT to use

- Financial / regulated content → corporate or editorial
- Product launches with serious positioning → aizfographics
- Technical specs → blueprint

## File: references/styles/hermes.md

# hermes — Dark Forest Terminal Style

Source: `hermes-v2026-4-30-highlights.html` (canonical release infographic, Nous Research)
Concept: Dark forest terminal. Data is a CLI agent release. Two-accent gold+sage system, gradient borders on every card, three-font stack.

> **Font-rule override.** This style intentionally uses 3 fonts (Bebas Neue + Montserrat + JetBrains Mono), overriding the SKILL.md "2 fonts default." Bebas for hero, Montserrat for body, JetBrains Mono for terminal/code/timestamps — the third font carries the "CLI release" identity and removing it collapses the aesthetic.

```
canvas-fit: [bento-box, dashboard, poster]
```

## When to use

- Hermes / Nous Research release infographics
- AI agent or model capability comparisons
- Any content explicitly requesting the Hermes brand style
- Auto-selected when content is about Hermes models, Nous Research, or Hermes agent features

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Bebas Neue', Impact, sans-serif;
  --font-body:    'Montserrat', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  /* canvas — darkest green-black */
  --canvas:        #060D0A;
  --panel:         #0F2018;
  --elevated:      #172B1E;
  --on-accent:     #060D0A;

  /* accent pair — antique gold + sage green */
  --accent-1:      #CEBF85;
  --accent-2:      #72A888;

  /* text — warm parchment */
  --text-primary:   #E8D9B0;
  --text-secondary: #C8BB90;
  --text-muted:     #8E8363;

  /* semantic */
  --positive: #00D018;
  --negative: #D0002D;

  /* spacing */
  --gap-section:   24px;
  --gap-element:   16px;
  --gap-card:      14px;
  --pad-container: 28px;

  /* radius */
  --radius-card:  10px;
  --radius-pill:  6px;
  --radius-btn:   8px;
}
```

## Typography

Three-font stack: display + body + mono.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Montserrat:wght@400;700&family=JetBrains+Mono:wght@400;700&display=swap">
```

| Role | Font | Weight | Case | Size | Notes |
|------|------|--------|------|------|-------|
| Hero title | Bebas Neue | 400 | UPPERCASE | 96px | gradient text, letter-spacing 0.03em |
| Hero eyebrow | Montserrat | 700 | UPPERCASE | 11px | letter-spacing 0.18em, accent-1 |
| Hero subtitle | Montserrat | 700 | UPPERCASE | 16px | letter-spacing 0.12em, text-secondary |
| KPI value | Bebas Neue | 400 | as-is | 56px | accent-1 |
| KPI label | Montserrat | 700 | UPPERCASE | 10px | letter-spacing 0.12em, text-secondary |
| Card number | Bebas Neue | 400 | as-is | 52px | gradient accent-1→accent-2, opacity 0.7 |
| Card title | Montserrat | 700 | UPPERCASE | 18px | letter-spacing 0.06em, text-primary |
| Body | Montserrat | 400 | Sentence | 13px | line-height 1.55 |
| Feature text | Montserrat | 400 | Sentence | 12px | line-height 1.55 |
| Badge | Montserrat | 700 | UPPERCASE | 11px | letter-spacing 0.05em |
| Code block | JetBrains Mono | 700 | as-is | 13px | letter-spacing 0.02em, accent-1 |
| Big stat | Bebas Neue | 400 | as-is | 80px | gradient text |

**No Inter font.** Body is Montserrat, code is JetBrains Mono.

## Gradient text

Used on: hero title, card numbers, big stats, section labels. Direction: `linear-gradient(28deg, var(--accent-1) 30%, var(--accent-2) 100%)`.

```css
.gradient-text {
  background: linear-gradient(28deg, #CEBF85 30%, #72A888 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
  color: transparent;
}
```

## Decorative DNA

### Gradient border — the key Hermes signature

Every card uses a gradient border via the `padding-box / border-box` technique:

```css
/* Standard card */
.card {
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-2) 40%, transparent),
      color-mix(in srgb, var(--accent-1) 20%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card, 10px);
  box-shadow: 0 0 28px color-mix(in srgb, var(--accent-1) 5%, transparent);
}

/* Focal card (hero-level) */
.card-focal {
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg, #CEBF85 35%, #72A888 55%) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card, 10px);
  box-shadow: 0 0 52px color-mix(in srgb, var(--accent-1) 14%, transparent);
}
```

No card without a gradient border — this is non-negotiable.

### Canvas background

```css
.infographic-canvas {
  background-color: var(--canvas);
  background-image:
    /* Soft top green glow */
    radial-gradient(ellipse 70% 30% at 50% 0%,
      color-mix(in srgb, var(--accent-2) 7%, transparent), transparent),
    /* Soft bottom green glow */
    radial-gradient(ellipse 60% 20% at 50% 100%,
      color-mix(in srgb, var(--accent-2) 4%, transparent), transparent);
}
```

### Noise texture

```html
<svg style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:0.04;mix-blend-mode:screen;" aria-hidden="true">
  <filter id="noise"><feTurbulence type="fractalNoise" baseFrequency="0.65" numOctaves="3" stitchTiles="stitch"/></filter>
  <rect width="100%" height="100%" filter="url(#noise)"/>
</svg>
```

### Card anatomy

```html
<div class="card">
  <div class="card-header">
    <div class="card-left">
      <i class="ph-bold ph-lightning" style="font-size:22px;color:var(--accent-1);opacity:0.9;"></i>
      <span class="card-title">Feature Name</span>
    </div>
    <div class="card-num gradient-text">01</div>
  </div>
  <div class="card-body">
    <!-- body-text or feat-list or code-block or big-stat -->
  </div>
</div>

<style>
.card-header { display:flex; justify-content:space-between; align-items:flex-start; margin-bottom:12px; }
.card-left { display:flex; align-items:center; gap:8px; }
.card-title { font:700 18px/1.2 'Montserrat',sans-serif; text-transform:uppercase; letter-spacing:0.06em; color:var(--text-primary); }
.card-num { font:400 52px/1 'Bebas Neue',sans-serif; opacity:0.7; }
</style>
```

### Feature list

```css
.feat-item { display:flex; align-items:flex-start; gap:8px; }
.feat-dot {
  width: 5px; height: 5px;
  border-radius: 50%;
  background: var(--accent-1);
  flex-shrink: 0;
  margin-top: 5px;
}
.feat-text { font:400 12px/1.55 'Montserrat',sans-serif; color:var(--text-primary); }
```

### Tool / platform badge

```css
.tool-badge {
  display:inline-flex; align-items:center; gap:6px;
  border-radius: 999px;
  border: 1px solid color-mix(in srgb, var(--accent-1) 25%, transparent);
  background: color-mix(in srgb, var(--accent-1) 8%, transparent);
  padding: 4px 10px;
}
.tool-num { font:400 14px/1 'Bebas Neue',sans-serif; color:var(--accent-1); }
.tool-label { font:700 10px/1 'Montserrat',sans-serif; text-transform:uppercase; letter-spacing:0.06em; color:var(--text-secondary); }
```

### Code block

```css
.code-block {
  background: var(--elevated);
  border-radius: 6px;
  padding: 10px 14px;
  font:700 13px/1.5 'JetBrains Mono',monospace;
  letter-spacing: 0.02em;
}
.code-prefix { color:var(--text-secondary); font-weight:400; }
.code-cmd    { color:var(--accent-1); }
```

## Layout rules

```
canvas-structure:  bento-grid, 4-column, gap 14px, padding 0 28px 28px
hero (s1):         full-width transparent row, border-bottom only — NO card bg
                   flex-row: hero-brand left, kpis right
row 2 (s2,s3):     2-col split (half + half)
row 3 (s4-s7):     4-col equal
row 4 (s8-s11):    4-col equal
row 5 (s12,s13):   2-col split
footer:            full-width, border-top, 3-column flex, all text muted uppercase
```

The hero row must have NO card background — it sits directly on the canvas.

## Style verification checklist

- [ ] Canvas is `#060D0A` — must have green cast, never pure black
- [ ] Every non-hero card has a gradient border (standard or focal version)
- [ ] Hero row has no card background
- [ ] Three fonts loaded: Bebas Neue, Montserrat, JetBrains Mono
- [ ] Gradient text on: hero title, card numbers, big stats
- [ ] No Inter font used anywhere

## Forbidden

No pure black canvas. No third accent color. No card without gradient border (except the hero row). No Inter font. No border-radius above 10px on cards, 6px on pills. No hero card background.

## File: references/styles/oakmont.md

# oakmont — Cream Parchment Finance Style

Source: the Oakmont Vault banner (`HPeKHClX0AELCyG.jpg`). Every base color below was sampled from
that file with Pillow, not eyeballed.
Concept: old-money brokerage on parchment. Warm cream field inside a hard navy frame, antique gold
as the only accent, all-serif typography. Reads as a printed prospectus, not a crypto dashboard.

```
canvas-fit: [bento-box, poster, editorial]
```

## When to use

- Oakmont Vault protocol content (thesis, tokenomics, credit mechanics, risk)
- Tokenized-equity / RWA content that wants an established-finance register
- Any piece that must sit next to the Oakmont banner without a visual break
- Content where a dark crypto aesthetic would undercut the "real equity" claim

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Playfair Display', Georgia, serif;
  --font-body:    'Lora', Georgia, serif;
  --font-mono:    'Lora', Georgia, serif;
  --border:       var(--border-default);

  /* canvas — sampled cream field */
  --canvas:        #F6F0E4;
  --panel:         #FBF7EE;   /* raised card, lighter than the field */
  --elevated:      #EFE7D7;   /* nested surfaces, table stripes */
  --ink-band:      #151329;   /* full-bleed navy strip + canvas frame */

  /* accent — sampled gold coin core */
  --accent-1:      #D4AD24;
  --accent-2:      #A07C1A;   /* deeper gold, gradient partner only */
  --accent-dim:    rgba(212,173,36,0.14);
  --accent-muted:  rgba(212,173,36,0.06);
  --on-accent:     #151329;   /* navy on gold, never cream */

  /* text — sampled navy */
  --text-primary:   #151329;
  --text-secondary: #4A4763;
  --text-muted:     #706B7D;
  --on-ink:         #F6F0E4;  /* cream on the navy band */

  /* borders — warm, never cool gray */
  --border-default: #DED4C0;
  --border-accent:  rgba(212,173,36,0.32);

  /* semantic */
  --positive:      #3E9A6B;   /* legible green derived from the banner mint */
  --positive-tint: #C3EBD0;   /* sampled banner mint, decorative marks only */
  --negative:      #B4392F;   /* warm red, risk sections */

  /* spacing — 4px grid */
  --gap-section:   40px;
  --gap-element:   24px;
  --gap-card:      16px;
  --pad-container: 32px;
  --pad-card:      28px;

  /* radius */
  --radius-card: 8px;
  --radius-pill: 4px;
  --radius-btn:  8px;
}
```

## Typography

Two fonts, both serif. This is the fingerprint of the style and matches the banner exactly.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;0,900;1,400&family=Lora:ital,wght@0,400;0,600;0,700;1,400&display=swap">
```

| Role | Font | Weight | Case | Size | Notes |
|------|------|--------|------|------|-------|
| Hero title | Playfair Display | 700 | Title Case | 64-76px | line-height 1.06, solid `--text-primary` (or `--on-ink` on the band) |
| Section title | Playfair Display | 700 | Title Case | 30-34px | gold rule beneath, never gradient text |
| Card title | Playfair Display | 700 | Title Case | 20px | line-height 1.2 |
| Eyebrow / label | Lora | 700 | UPPERCASE | 11px | letter-spacing 0.16em, `--text-muted` or `--accent-2` |
| Body | Lora | 400 | Sentence | 15px | line-height 1.6, `--text-secondary` |
| KPI numeral | Playfair Display | 700 | n/a | 44-56px | `--text-primary`, tabular feel |
| KPI label | Lora | 700 | UPPERCASE | 10px | letter-spacing 0.14em, `--text-muted` |
| Table cell | Lora | 400 | Sentence | 14px | numerals in Playfair 700 |
| Caption / footnote | Lora | 400 italic | Sentence | 12px | `--text-muted`, matches the banner's italic URL |

**Title case, not uppercase.** The banner's headline is title case. Only eyebrows, KPI labels, and
badges go uppercase, and always with wide letter-spacing.

**No sans-serif anywhere.** Playfair Display and Lora only.

## Decorative DNA

### Canvas frame (signature)

The banner is framed on all four edges by a hard navy border. Every canvas repeats it.

```css
.infographic-canvas {
  background: var(--canvas);
  border: 8px solid var(--ink-band);
  position: relative;
  overflow: hidden;
}
```

### Navy band (hero and closing statement)

```css
.ink-band {
  background: var(--ink-band);
  color: var(--on-ink);
  margin: -8px -8px 0;      /* bleeds past the frame */
  padding: 48px var(--pad-container);
}
.ink-band .kpi-value { color: var(--accent-1); }
```

### Ghost grid

Faint navy ruling under the whole field, echoing the banner's line-art plane.

```css
.infographic-canvas::before {
  content: '';
  position: absolute; inset: 0;
  background-image:
    linear-gradient(to right,  rgba(21,19,41,0.04) 1px, transparent 1px),
    linear-gradient(to bottom, rgba(21,19,41,0.04) 1px, transparent 1px);
  background-size: 56px 56px;
  pointer-events: none;
  z-index: 0;
}
```

### Mint ticker marks (signature)

The banner scatters pale mint `6.9%` marks with a triangle. Reproduce as decorative corner marks,
**2-3 per canvas maximum**, always behind content, never carrying real data.

```css
.ghost-tick {
  position: absolute;
  color: var(--positive-tint);
  font: 400 44px/1 'Playfair Display', serif;
  pointer-events: none;
  user-select: none;
  z-index: 0;
}
.ghost-tick::before { content: '\25B2'; font-size: 0.5em; margin-right: 0.24em; }
```

### Cards

Hairline warm border and a gentle shadow. **No gradient borders** — this is a light style.

```css
.bento-card {
  position: relative;
  z-index: 1;
  background: var(--panel);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-card);
  padding: var(--pad-card);
  box-shadow: 0 2px 10px rgba(21,19,41,0.06);
}
```

### Gold rule (primary emphasis technique)

Replaces gradient text. A short gold bar under each section title.

```css
.rule-gold {
  width: 48px; height: 3px;
  background: linear-gradient(90deg, var(--accent-1), var(--accent-2));
  border-radius: 2px;
}
```

Full-perimeter or none — never a single thick edge border on a card.

### Badges

```css
.badge {
  background: var(--accent-dim);
  border: 1px solid var(--border-accent);
  border-radius: var(--radius-pill);
  color: var(--accent-2);
  font: 700 10px/1 'Lora', serif;
  text-transform: uppercase;
  letter-spacing: 0.14em;
  padding: 5px 10px;
}
```

### Dividers

```css
.divider { border: none; border-top: 1px solid var(--border-default); margin: 0; }
```

### Footer

```css
.footer {
  border-top: 1px solid var(--border-default);
  padding-top: 16px;
  font: 400 italic 12px/1.4 'Lora', serif;
  color: var(--text-muted);
}
```

## Component DNA

```
hero:        navy full-bleed band, cream title, gold KPI numerals, cream eyebrow
cards:       cream panel, warm hairline, soft shadow, 28px padding
titles:      solid navy Playfair, 48px gold rule beneath
numerals:    Playfair 700, gold only inside the navy band, navy on cream
connectors:  1px solid var(--border-default) with a gold arrowhead
tables:      alternating var(--elevated) rows, no vertical rules
risk blocks: --negative for the label and rule only, body stays --text-secondary
icons:       Phosphor Bold, gold or navy glyph, never in a badge or container
```

## Layout rules

```
alignment:    left-aligned
canvas-feel:  printed prospectus — generous margins, quiet field, one loud band
hero:         navy band with title + 3-4 gold KPI numerals
grid:         4-col bento base at 1920w; 2-col is the readable minimum
sections:     separated by gap, not by rules; rules belong under titles
accent cap:   gold on labels, rules, numerals, and thin fills only. Never a large gold area.
```

## Style verification checklist

- [ ] Canvas is `#F6F0E4` with an 8px `#151329` frame
- [ ] Exactly two fonts: Playfair Display and Lora, both serif
- [ ] Headers are title case, not uppercase; only eyebrows and labels go uppercase
- [ ] No gradient text anywhere; section emphasis is the gold rule
- [ ] No gradient borders; cards use `1px solid var(--border-default)`
- [ ] Gold appears on rules, labels, and numerals only, never as a large fill
- [ ] 2-3 mint ghost ticker marks per canvas, decorative only, behind content
- [ ] No invented logos or image URLs; tickers are set as type

## Forbidden

No dark canvas. No sans-serif. No gradient text. No gradient borders. No cool grays. No neon. No
uppercase headlines. No emoji. No large gold fills. No invented third-party logo assets. No second
accent hue — `--accent-2` is a darker gold, not a different color.

## File: references/styles/obsidian-ledger.md

# obsidian-ledger — Antique Accounting Ledger Style

Concept: An antique accounting ledger that has turned black with age. Data is a historical financial record. Gravity and weight are everything.

## When to use

- Financial records, treasury reports, token economics
- Historical data with a ledger-like structure
- Formal financial summaries
- Any content that benefits from the gravity of a physical ledger

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'IM Fell English', Georgia, serif;
  --font-body:    'IM Fell English', Georgia, serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;

  /* canvas */
  --canvas:        #0A0A0A;   /* warm black — slightly warmer than Ash */
  --panel:         #0F0F0C;   /* just barely warm */
  --elevated:      #141410;

  /* borders / rules — aged gold */
  --border:        #2E2410;
  --rule-color:    #2E2410;   /* horizontal ruled lines */

  /* text */
  --text-primary:   #D4B86A;  /* primary headings — antique gold */
  --text-secondary: #A08030;  /* active values */
  --text-muted:     #96763B;  /* body/labels */
  --text-dim:       #4A3A1A;  /* dim/structure */
  --on-accent:      #0A0A0A;

  /* accent — antique gold, headings and active values only */
  --accent-1: #C8A84A;
  --accent-2: #C8A84A;        /* single accent */

  /* semantic */
  --positive: #8B9A4A;        /* desaturated olive for gains */
  --negative: #8A4A2A;        /* desaturated auburn for losses */

  /* spacing */
  --gap-section:   28px;
  --gap-element:   16px;
  --gap-card:      0px;       /* rows are separated by ruled lines, not gap */
  --pad-container: 24px;

  /* radius — none */
  --radius-card:  0px;
  --radius-pill:  0px;
  --radius-btn:   0px;
}
```

## Typography

Serif for all body copy and headings. Monospace for numbers and account codes. Small-caps for column headers.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=JetBrains+Mono:wght@400;700&display=swap">
```

Falls back to: Georgia, 'Times New Roman', serif for the body/heading font.

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero / section heading | IM Fell English / Georgia | 700 | Title Case | 24-40px |
| Column header | IM Fell English / Georgia | 400 | SMALL-CAPS | 11-13px |
| Account code | JetBrains Mono | 400 | UPPERCASE | 10-12px |
| Value / amount | JetBrains Mono | 700 | as-is | 14-18px |
| Body / description | IM Fell English / Georgia | 400 | Sentence | 13-15px |
| Footnote | IM Fell English / Georgia | 400 | Sentence | 11px |

Currency symbols attached to values: `$12,400`, `4,281 ETH`. No space between symbol and number.

## Layout rules

### Horizontal ruled lines as primary structure

Not boxes. The ledger is made of lines, not cards.

```html
<div class="ledger-section">
  <div class="ledger-title">CAPITAL ACCOUNT</div>
  <div class="ledger-rule-heavy"></div>

  <div class="ledger-row">
    <span class="ledger-desc">Protocol revenue — Q1 2026</span>
    <span class="ledger-code">ACC-4412</span>
    <span class="ledger-amount">$2,840,000</span>
  </div>
  <div class="ledger-rule"></div>

  <div class="ledger-row ledger-indent">
    <span class="ledger-desc">Swap fees</span>
    <span class="ledger-code">GL-0091</span>
    <span class="ledger-amount">$1,420,000</span>
  </div>
  <div class="ledger-rule"></div>

  <div class="ledger-row ledger-total">
    <span class="ledger-desc">Total</span>
    <span class="ledger-code"></span>
    <span class="ledger-amount">$2,840,000</span>
  </div>
  <div class="ledger-rule-double"></div>
</div>

<style>
.ledger-section {
  display: flex;
  flex-direction: column;
  font-family: 'IM Fell English', Georgia, serif;
}

.ledger-title {
  font: 700 16px/1.4 'IM Fell English', Georgia, serif;
  color: var(--accent-1, #C8A84A);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-variant-caps: small-caps;
  padding: 8px 0 4px;
}

.ledger-rule-heavy {
  border-top: 2px solid var(--rule-color, #2E2410);
  margin: 4px 0;
}

.ledger-rule {
  border-top: 1px solid var(--rule-color, #2E2410);
  margin: 0;
}

.ledger-rule-double {
  /* Double rule under totals */
  border-top: 3px double var(--accent-1, #C8A84A);
  margin: 2px 0 8px;
}

.ledger-row {
  display: grid;
  grid-template-columns: 1fr auto auto;
  gap: 16px;
  padding: 8px 0;
  align-items: baseline;
}

.ledger-indent .ledger-desc { padding-left: 20px; }

.ledger-desc {
  font: 400 13px/1.4 'IM Fell English', Georgia, serif;
  color: var(--text-muted, #7A6030);
}

.ledger-code {
  font: 400 10px/1 'JetBrains Mono', monospace;
  color: var(--text-dim, #4A3A1A);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  text-align: right;
  min-width: 60px;
}

.ledger-amount {
  font: 700 14px/1 'JetBrains Mono', monospace;
  color: var(--text-secondary, #A08030);
  font-variant-numeric: tabular-nums;
  text-align: right;
  min-width: 100px;
}

.ledger-total .ledger-desc  { font-weight: 700; color: var(--text-primary, #D4B86A); }
.ledger-total .ledger-amount { color: var(--text-primary, #D4B86A); }
</style>
```

### Date stamp

Top corner of section or page:

```html
<div class="ledger-date">FY 1897 — Q3 · Oct-Dec</div>
<style>
.ledger-date {
  font: 400 11px/1 'IM Fell English', Georgia, serif;
  color: var(--text-dim, #4A3A1A);
  text-align: right;
  font-style: italic;
}
</style>
```

### Section stamps

```html
<div class="ledger-stamp">LIABILITIES</div>
<style>
.ledger-stamp {
  font: 400 12px/1 'IM Fell English', Georgia, serif;
  color: var(--accent-1, #C8A84A);
  text-transform: uppercase;
  letter-spacing: 0.15em;
  font-variant-caps: small-caps;
}
</style>
```

## Decorative DNA

Horizontal ruled lines are the only structure. No card boxes. No rounded elements. No icons.

The double-ruled total line `══════` (CSS `border-top: 3px double`) is the signature element.

Gold (`--accent-1`) appears only on headings and active values — never decoratively.

## Gradient text

Disabled. Headings use flat `--text-primary` (#D4B86A).

## Badge override

Use `status-pill` variant from `badges.md` with these color overrides:

```css
.badge-active  { color: #C8A84A; background: rgba(200,168,74,0.10); border-color: rgba(200,168,74,0.25); }
.badge-error   { color: #8A4A2A; background: rgba(138,74,42,0.10);  border-color: rgba(138,74,42,0.25); }
.badge-offline { color: #4A3A1A; background: rgba(74,58,26,0.10);   border-color: rgba(74,58,26,0.25); }
```

## Step-connector override

Square badges, antique gold fill (`#C8A84A`). Connector line: `#2E2410`. Serif step labels.

## Style verification checklist

- [ ] Serif font (IM Fell English or Georgia) used for all headings and body
- [ ] JetBrains Mono for all numbers and account codes
- [ ] `--accent-1: #C8A84A` only on headings and values, never decorative
- [ ] No rounded corners anywhere
- [ ] Horizontal ruled lines as primary structure — not card boxes
- [ ] Double rule `border-top: 3px double` under all total rows
- [ ] Currency symbols attached: `$12,400`, not `$ 12,400`
- [ ] No sans-serif anywhere

## What to avoid

Sans-serif fonts, bright colors, modern layout patterns (flexbox card grids), icons, rounded shapes, card boxes replacing ruled lines, border-radius anywhere.

## File: references/styles/openai-dark.md

# openai-dark — Minimal Authority Style

Source: OpenAI 2025 rebrand — OpenAI Sans by ABC Dinamo, brand docs at openai.com/brand
Concept: Minimal authority. Near-black with a warm off-white cast. A single light tone against the dark field. Data as large, light-weight numerals. Communicates through restraint.

```
canvas-fit: [bento-box, editorial, poster, dashboard]
```

## When to use

- OpenAI product or model infographics
- Comparisons or analyses of OpenAI products (GPT, Sora, o-series)
- Any content explicitly requesting the OpenAI style
- Auto-selected when content is primarily about OpenAI models, products, or research

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Inter', system-ui, sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-default);

  /* canvas — near-black, no color cast */
  --canvas:        #0A0A0A;
  --panel:         #141414;   /* barely distinguishable from canvas */
  --elevated:      #1C1C1C;

  /* no accent color — this is structural */
  --accent-1:      #EBEBEB;   /* set to primary text to avoid broken color-mix calls */
  --accent-2:      #888888;
  --on-accent:     #0A0A0A;

  /* text */
  --text-primary:   #EBEBEB;
  --text-secondary: #888888;
  --text-muted:     #7E7E7E;

  /* borders */
  --border-default: rgba(255,255,255,0.08);
  --border-subtle:  rgba(255,255,255,0.04);

  /* semantic */
  --positive: #EBEBEB;  /* no green in this style — use weight instead */
  --negative: #888888;

  /* spacing — generous */
  --gap-section:   48px;
  --gap-element:   24px;
  --gap-card:      16px;
  --pad-container: 32px;

  /* radius */
  --radius-card:  8px;
  --radius-pill:  4px;
  --radius-btn:   4px;
}
```

## Typography

One font throughout. OpenAI Sans falls back to Inter — load Inter as the web font.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&display=swap">
```

| Role | Font | Weight | Case | Size | Notes |
|------|------|--------|------|------|-------|
| Hero numeral | Inter | 300 | as-is | 48-72px | letter-spacing -0.03em — the signature |
| Section label | Inter | 500 | UPPERCASE | 11px | letter-spacing 0.12em, text-secondary |
| Card title | Inter | 500 | UPPERCASE | 13-15px | letter-spacing 0.08em |
| Body | Inter | 400 | Sentence | 14px | line-height 1.6 |
| Metadata | Inter | 400 | Sentence | 11px | text-muted, letter-spacing 0.04em |

**Weight 300 only for display type.** Never bold or heavy for large numerals. This is the defining rule.

## Decorative DNA

### Hero numerics (primary visual element)

```css
.hero-numeral {
  font: 300 64px/1 'Inter', system-ui, sans-serif;
  letter-spacing: -0.03em;
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
}
```

This is the ONLY visual emphasis — no color, no glow, no gradient. The number IS the graphic.

### Section dividers (only decoration permitted)

```css
.section-divider {
  border: none;
  border-top: 0.5px solid rgba(255,255,255,0.08);
  margin: 0;
}
```

### Cards

```css
.card {
  background: var(--panel);
  border: 0.5px solid rgba(255,255,255,0.08);
  border-radius: var(--radius-card, 8px);
  padding: 24px;
}
```

No gradient borders. No glow. No shadow. Minimal surface distinction.

### Labels

```css
.label-above {
  font: 500 11px/1 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--text-secondary);
  margin-bottom: 4px;
}
```

Labels always appear ABOVE the value, never below.

### Icons

Functional only: Phosphor Bold, 16px, `var(--text-secondary)`. No decorative icons.

## Layout rules

```
alignment:   left-aligned, no centering
hero:        large number (weight 300) + small label below — number IS the graphic
sections:    separated by 0.5px hairlines, not spatial gaps
cards:       minimal — surface bg, 0.5px border-default, max 8px radius
spacing:     generous — negative space does the heavy lifting
grid:        max 3-col; OpenAI layouts breathe, never dense
```

## Gradient text

Disabled entirely. No gradient text anywhere.

## Style verification checklist

- [ ] No accent color used — `--accent-1` only called inside CSS formulas, never for pure color emphasis
- [ ] Display numerals at weight 300 — never 700 or 900
- [ ] Dividers are 0.5px hairlines — not gaps alone
- [ ] Generous spacing: `--gap-section: 48px`
- [ ] Max 3 columns
- [ ] No glow, shadow, or gradient anywhere

## Forbidden

No accent color whatsoever. No gradient text. No glow, bloom, or shadow. No bold weight (700+) for display numerals (300 only). No border-radius above 8px. No colored card backgrounds — surface tint only. No decorative elements.

## File: references/styles/openclaw.md

# openclaw — Dark Hacker Terminal Style

Source: `openclaw-v2026-3-22-infographic.html` (canonical release infographic)
Concept: Dark hacker terminal meets product launch. Data is a release log. Blue-tinted near-black field, single hot-red accent owns all signal.

```
canvas-fit: [bento-box, editorial, poster]
```

## When to use

- OpenClaw release infographics or changelogs
- Product launch announcements in the OpenClaw ecosystem
- Any content explicitly requesting the OpenClaw brand style
- Auto-selected when content is about OpenClaw releases, features, or updates

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Bebas Neue', Impact, sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-default);

  /* canvas — blue-tinted near-black, NOT pure #000 */
  --canvas:        #0A0A0C;
  --panel:         #111116;   /* card background — same blue cast */
  --elevated:      #16161C;   /* inner / nested surfaces */

  /* borders */
  --border-default: rgba(255,255,255,0.07);
  --border-accent:  rgba(255,77,77,0.30);

  /* accent — the only color in the system */
  --accent-1:      #FF4D4D;
  --accent-2:      #FF4D4D;
  --accent-dim:    rgba(255,77,77,0.15);
  --accent-glow:   rgba(255,77,77,0.40);
  --on-accent:     #0A0A0C;

  /* text */
  --text-primary:   #F0F0F5;
  --text-secondary: rgba(240,240,245,0.70);
  --text-muted:     rgba(240,240,245,0.48);

  /* semantic */
  --positive: #00D018;
  --negative: #FF4D4D;

  /* spacing */
  --gap-section:   28px;
  --gap-element:   16px;
  --gap-card:      8px;
  --pad-container: 20px;

  /* radius */
  --radius-card:  6px;
  --radius-pill:  4px;
  --radius-btn:   4px;
}
```

## Typography

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Inter:wght@300;400;500;600;700&display=swap">
```

| Role | Font | Weight | Case | Size | Letter-spacing |
|------|------|--------|------|------|----------------|
| Hero title | Bebas Neue | 400 | UPPERCASE | 56px | 0.02em |
| Col label | Bebas Neue | 400 | UPPERCASE | 11px | 0.14em |
| Stat value | Bebas Neue | 400 | as-is | 30px | 0.02em |
| Item title | Inter | 600 | Sentence | 11.5px | normal |
| Item desc | Inter | 400 | Sentence | 10px | normal |
| Body | Inter | 400 | Sentence | 13-14px | normal |
| Footer | Inter | 400 | Sentence | 10px | 0.04-0.06em |

**No gradient text** — accent (#FF4D4D) for emphasis only, never gradient.

## Layout rules

```
alignment:    left-aligned throughout
hero:         full-width Bebas Neue 56px, white + accent on release number/version
stats-strip:  5-column grid, 1px gap, bg = border-default, each cell = surface
              stat value: Bebas Neue 30px accent, label 9.5px muted small-caps
content:      3-column equal grid
col-label:    Bebas Neue 11px accent, border-bottom 1px border-accent, icon + text
item:         icon (15px accent) + title + desc, 8px padding, surface bg, default border
footer:       hairline border-top, left = link (accent), right = metadata (muted)
```

## Decorative DNA

### Card borders

Standard card: `rgba(255,255,255,0.07)`. Alert/breaking card: `rgba(255,77,77,0.20)`.

```css
.card {
  background: var(--panel);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-card, 6px);
}
```

No gradient borders — OpenClaw uses solid hairlines only.

### Breaking item treatment

Structural distinction for breaking changes — not decorative:

```css
.item-breaking {
  background: rgba(255,77,77,0.05);
  border: 1px solid rgba(255,77,77,0.20);
}
.item-breaking .item-title { color: #FFA0A0; }
.item-breaking .item-icon  { color: #FF4D4D; }
```

### Signature background

```css
.infographic-canvas {
  background-color: var(--canvas);
  background-image:
    /* SVG grid: white stroke 0.5px, opacity 0.03 */
    url("data:image/svg+xml,%3Csvg width='40' height='40' xmlns='http://www.w3.org/2000/svg'%3E%3Cpath d='M 40 0 L 0 0 0 40' fill='none' stroke='white' stroke-width='0.5' opacity='0.03'/%3E%3C/svg%3E");
}

/* Radial accent glow — top-right and bottom-left */
.canvas-glow-tr {
  position: absolute;
  top: -80px; right: -120px;
  width: 500px; height: 500px;
  background: radial-gradient(circle, rgba(255,77,77,0.07), transparent 70%);
  pointer-events: none;
}
.canvas-glow-bl {
  position: absolute;
  bottom: -80px; left: -120px;
  width: 500px; height: 500px;
  background: radial-gradient(circle, rgba(255,77,77,0.04), transparent 70%);
  pointer-events: none;
}
```

### Badge system

```css
.badge {
  background: var(--accent-dim);
  border: 1px solid var(--border-accent);
  border-radius: 3px;
  color: var(--accent-1);
  font: 700 11px/1 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.05em;
  padding: 3px 8px;
}
.badge-date {
  background: transparent;
  border: 1px solid var(--border-default);
  color: var(--text-muted);
}
```

### Stats strip

```css
.stats-strip {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 1px;
  background: var(--border-default);
}
.stat-cell {
  background: var(--panel);
  padding: 16px;
}
.stat-value {
  font: 400 30px/1 'Bebas Neue', sans-serif;
  letter-spacing: 0.02em;
  color: var(--accent-1);
}
.stat-label {
  font: 400 9.5px/1 'Inter', sans-serif;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-muted);
  font-variant-caps: small-caps;
}
```

## Style verification checklist

- [ ] Canvas is `#0A0A0C` — blue-tinted, never warm black or pure `#000`
- [ ] Single accent: `#FF4D4D` only — no second color
- [ ] No gradient text anywhere
- [ ] No border-radius above 6px
- [ ] Breaking items use the structural tint treatment

## Forbidden

No warm tones — the blue cast in the black must be maintained. No second accent color. No rounded corners above 6px. No gradient text. No filled background on accent badges — always `accent-dim`.

## File: references/styles/retro.md

# retro — 8-Bit Arcade

Pixel-art typography, high-contrast palette, arcade cabinet vibe. For gaming content, retro-themed launches, pixel-art projects.

## When to use

- 8-bit / pixel-art games
- Retro-themed launches
- Arcade-styled event posters
- Gigaverse-style content (pairs with the spec's "retro" alternative font pair)

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Press Start 2P', monospace;
  --font-body:    'VT323', monospace;
  --font-mono:    'VT323', monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  --canvas:        #0B0F1C;
  --panel:         #161B2E;
  --elevated:      #21283F;

  --text-primary:   #F4F3E9;
  --text-secondary: #AFB5C8;
  --text-muted:     #7D829E;
  --on-accent:      #0B0F1C;

  --accent-1: #FFD166;
  --accent-2: #EF4444;

  --positive: #00D95E;
  --negative: #EF4444;

  --gap-section: 28px;
  --gap-element: 14px;
  --gap-card:    10px;
  --pad-container: 24px;

  --radius-card: 0;
  --radius-pill: 0;
  --radius-btn:  0;
}
```

## Typography

### Pair: Press Start 2P + VT323

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=VT323&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Press Start 2P | 400 | UPPERCASE | 32–48px (small because pixel fonts read big) |
| Section title | Press Start 2P | 400 | UPPERCASE | 12–14px |
| Card title | Press Start 2P | 400 | UPPERCASE | 10–12px |
| Body | VT323 | 400 | Sentence | 20–24px |
| Caption | VT323 | 400 | UPPERCASE | 16–18px |

Press Start 2P is BIG per-character — hero title of 32px reads like 48px of a normal font. Calibrate sizes down.

Line-height: 1.5 for Press Start 2P (it needs breathing room), 1.3 for VT323.

## Decorative DNA

### Pixel borders

Sharp 2px borders, no radius ever. Layered offset borders for "sticker" effect:

```css
.card {
  background: var(--panel);
  border: 2px solid var(--text-primary);
  border-radius: 0;
  box-shadow: 4px 4px 0 var(--accent-1);
}
```

The offset solid shadow is a staple retro pattern.

### Dithered backgrounds (optional)

```css
.infographic-canvas::before {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background-image:
    radial-gradient(circle, var(--text-primary) 1px, transparent 1px);
  background-size: 4px 4px;
  opacity: 0.06;
}
```

### CRT scan lines (subtle)

```css
.infographic-canvas::after {
  content: '';
  position: absolute;
  inset: 0;
  pointer-events: none;
  background: repeating-linear-gradient(
    0deg,
    transparent,
    transparent 2px,
    rgba(0, 0, 0, 0.15) 2px,
    rgba(0, 0, 0, 0.15) 4px
  );
  z-index: 1;
}
```

### Color restraint

8-bit vibe respects a limited palette. Use `--accent-1` and `--accent-2` with occasional `--positive`/`--negative`. No gradients — flat fills only.

### Icons

Phosphor icons CAN work but pixel-style icons (from Iconify's `pixelarticons` set) are more on-brand:

```html
<img src="https://api.iconify.design/pixelarticons/heart.svg?color=%23EF4444&height=24">
```

## Component DNA

- **Hero**: Press Start 2P title with offset color shadow (red shadow under yellow title = classic arcade).
- **Badges**: sharp rectangular, accent-colored bg, black text.
- **Cards**: offset box-shadow for sticker effect.
- **Connectors**: straight pixel-aligned lines, no curves.
- **Numbers**: blocky, VT323 for large values (displays as pseudo-segmented LCD).

## Text shadow (arcade signature)

```css
.hero-title {
  color: var(--accent-1);
  text-shadow:
    4px 4px 0 var(--accent-2),
    6px 6px 0 var(--text-primary);
}
```

## When to use

- Retro / pixel-art games
- Arcade themes
- Gigaverse and similar onchain games with 8-bit roots
- Nostalgia-themed content

## When NOT to use

- Professional / enterprise content
- Modern consumer-facing product launches (unless the product is explicitly retro-themed)
- Any content where readability at small sizes matters — Press Start 2P is hard to read tiny

## File: references/styles/scrapbook.md

# scrapbook — Physical Evidence Style

Concept: Physical evidence pinned to a notice board. Data is pinned, taped, and annotated on a journal spread. Warmth, imprecision, and tactile texture are intentional.

## When to use

- Research findings, qualitative insights
- Persona or user journey boards
- Mood boards, concept exploration
- Human-centered content where the "physical artifact" metaphor fits

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Lora', Georgia, serif;
  --font-body:    'Lora', Georgia, serif;
  --font-mono:    'Courier New', monospace;

  /* canvas */
  --canvas:        #F7F4EF;   /* warm off-white, aged paper */

  /* card surfaces */
  --panel:         #FFF9EE;   /* slightly warm white */
  --elevated:      #F0EAD8;   /* light tan */

  /* text */
  --text-primary:   #2C2418;  /* dark warm brown */
  --text-secondary: #6B5A3E;  /* medium warm brown */
  --text-muted:     #7C6E59;  /* warm gray-brown */
  --on-accent:      #2C2418;

  /* accent — tape and highlight only */
  --accent-tape:   rgba(255,230,150,0.55);  /* yellow tape strip */
  --accent-hl:     rgba(255,220,80,0.35);   /* marker highlight */
  --accent-pin:    rgba(0,0,0,0.12);        /* pin shadow */
  --accent-string: #C0392B;                  /* red string for connectors */

  /* borders */
  --border:        #C8BFA8;   /* aged paper edge */

  /* semantic */
  --positive: #2E7D32;
  --negative: #C0392B;

  /* spacing — intentionally varied, not rigid */
  --gap-section:   36px;
  --gap-element:   20px;
  --gap-card:      16px;
  --pad-container: 28px;

  /* radius — varied per card type */
  --radius-card:   3px;   /* slight aging, not sharp */
  --radius-pill:   2px;
  --radius-btn:    3px;
}
```

## Typography

Mixed intentionally: serif for body, cursive/handwritten for annotations.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Lora:wght@400;700&family=Caveat:wght@400;700&display=swap">
```

| Role | Font | Weight | Case | Size |
|------|------|--------|------|------|
| Hero title | Lora | 700 | Title Case | 48-64px |
| Section title | Lora | 700 | Title Case | 20-26px |
| Card title | Lora | 700 | Title Case | 15-18px |
| Annotation / handwritten note | Caveat | 400-700 | Sentence | 14-18px |
| Body | Lora | 400 | Sentence | 14-15px |
| Caption | Caveat | 400 | Sentence | 12-13px |

> **Case-rule override.** Title Case + Sentence case, NOT UPPERCASE. Deviates from the SKILL.md "uppercase headers" default — physical scrapbook entries are written, not typeset, and reading them as all-caps breaks the journal feel.

Font sizes may vary per card by ±2px. Imprecision is intentional.

**No monospace unless simulating a typewriter label:**

```css
.typewriter-label {
  font: 400 12px/1.4 'Courier New', monospace;
  color: var(--text-secondary);
}
```

## Layout rules

### Card rotation (signature)

Every card is rotated slightly. Never perfectly aligned.

```css
.card-pinned { transform: rotate(-1.5deg); }
.card-taped  { transform: rotate(2deg); }
.card-note   { transform: rotate(-0.8deg); }
.card-photo  { transform: rotate(1.2deg); }
```

Rotation range: -3deg to +3deg. No card at exactly 0deg. No two adjacent cards at the same angle.

### Tape marks

```html
<div class="card-taped" style="transform: rotate(2deg);">
  <div class="tape tape-top"></div>
  <div class="card-content">...</div>
</div>

<style>
.tape {
  position: absolute;
  width: 32px;
  height: 14px;
  background: rgba(255,230,150,0.55);
  border-radius: 1px;
}
.tape-top {
  top: -7px;
  left: 50%;
  transform: translateX(-50%) rotate(-1deg);
}
.tape-corner-tl { top: -5px; left: 10px; transform: rotate(-30deg); }
.tape-corner-tr { top: -5px; right: 10px; transform: rotate(30deg); }
</style>
```

### Highlight bands

On key values or phrases:

```html
<span class="hl">$42 million</span>

<style>
.hl {
  background: rgba(255,220,80,0.35);
  padding: 0 3px;
  border-radius: 2px;
}
</style>
```

### Polaroid frame

```html
<div class="polaroid">
  <div class="polaroid-img" style="background: #E8DDD0; height: 120px;">
    <!-- image placeholder or <img> -->
  </div>
  <div class="polaroid-caption">Caption below the image</div>
</div>

<style>
.polaroid {
  background: #FEFEFE;
  padding: 10px 10px 20px;
  border: 1px solid #D8CDB8;
  box-shadow: 2px 3px 6px rgba(0,0,0,0.12);
  display: inline-block;
}
.polaroid-caption {
  font: 400 12px/1.4 'Caveat', cursive;
  color: var(--text-secondary);
  text-align: center;
  margin-top: 8px;
}
</style>
```

### Red string connector

For linking related cards visually (decorative only, not functional SVG):

```html
<div class="string-connector" style="
  position: absolute;
  left: 120px; top: 80px;
  width: 140px; height: 2px;
  background: #C0392B;
  transform: rotate(12deg);
  transform-origin: left center;
"></div>
```

### Sticky note card

```css
.sticky {
  background: #FFF9C4;  /* yellow sticky */
  border: none;
  padding: 14px;
  min-height: 80px;
  box-shadow: 2px 3px 8px rgba(0,0,0,0.10);
}
.sticky-pink  { background: #FCE4EC; }
.sticky-blue  { background: #E3F2FD; }
.sticky-green { background: #E8F5E9; }
```

### Z-index stacking

Overlapping is intentional:

```css
.card-pinned { position: relative; z-index: 2; }
.card-behind { position: relative; z-index: 1; }
```

## Scrapbook exception to universal rules

This theme explicitly permits:
- `transform: rotate(Xdeg)` on cards — imprecision is the aesthetic
- Mixed font families (serif + cursive) — both are declared in this style
- `box-shadow` on polaroid and sticky note cards — simulates paper depth
- Non-4px-multiple font sizes (±2px variation per card) — intentional

All other universal rules apply (no emoji, no en/em dashes, no images from invented URLs).

## What to avoid

Dark backgrounds, monospace as the primary font, perfect grid alignment, hairline borders, high contrast color schemes, gradients, glow effects.

## File: references/styles/signal.md

# signal — Ops Monitoring Style

Concept: Ops monitoring / broadcast alert. Everything is a status readout. Built to surface one thing: is it on, is it alerting, when did it happen.

> **Font-rule override.** This style uses 1 font (JetBrains Mono only), overriding the SKILL.md "2 fonts default." Ops dashboards and alert feeds use monospace top-to-bottom — values line up by column, timestamps prefix every entry, and there are no decorative headings to need a second face.

## When to use

- Live ops status boards
- Incident reports and post-mortems
- Alert feeds and monitoring snapshots
- Protocol status / uptime infographics
- Any content where state (active/offline/breach) is the primary message

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'JetBrains Mono', ui-monospace, monospace;
  --font-body:    'JetBrains Mono', ui-monospace, monospace;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-inactive);

  /* canvas */
  --canvas:        #0B0B0B;   /* near-black, slightly warm */
  --panel:         #111111;
  --elevated:      #161616;

  /* text */
  --text-primary:   #FF6B35;  /* active/alert — this theme's "foreground" */
  --text-secondary: #7C7C7C;  /* labels */
  --text-muted:     #7C7C7C;  /* metadata, dim entries */
  --on-accent:      #0B0B0B;

  /* accent — red-orange; alert/active state ONLY */
  --accent-1: #FF4500;
  --accent-2: #FF4500;        /* single accent, no pair rotation */

  /* semantic */
  --positive: #00FF00;        /* nominal / OK state */
  --negative: #FF4500;        /* breach / critical */

  /* border — only appears in alert state */
  --border-alert:    #FF4500;
  --border-inactive: #1A1A1A;

  /* spacing — dense, no padding waste */
  --gap-section:   16px;
  --gap-element:   8px;
  --gap-card:      4px;
  --pad-container: 12px;

  /* radius — none */
  --radius-card:  0px;
  --radius-pill:  0px;
  --radius-btn:   0px;
}
```

## Typography

100% monospace. No sans-serif, no serif.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap">
```

| Role | Weight | Case | Size | Letter-spacing |
|------|--------|------|------|----------------|
| Section header / state label | 700 | ALL CAPS | 12-14px | 0.10-0.12em |
| Timestamp | 400 | as-is | 11-13px | 0 |
| Entry message | 400 | Sentence | 12-13px | 0 |
| Delta value | 700 | as-is | 13-14px | 0 |

All text left-aligned. Timestamp-prefixed entry format: `23:14:08 · message`.

## Layout rules

### Feed style

Entries stack top-to-bottom, newest first. No card borders except in alert state.

```html
<div class="signal-feed">
  <div class="signal-entry signal-alert">
    <span class="signal-ts">23:14:08</span>
    <span class="signal-sep">·</span>
    <span class="signal-sev badge-pill badge-error">BREACH</span>
    <span class="signal-sep">·</span>
    <span class="signal-msg">TVL threshold crossed: $12.4M below floor</span>
  </div>
  <div class="signal-divider"></div>
  <div class="signal-entry signal-nominal">
    <span class="signal-ts">23:10:22</span>
    <span class="signal-sep">·</span>
    <span class="signal-sev badge-pill badge-active">NOMINAL</span>
    <span class="signal-sep">·</span>
    <span class="signal-msg">Heartbeat OK</span>
  </div>
</div>

<style>
.signal-feed { display: flex; flex-direction: column; gap: 0; }

.signal-entry {
  display: flex;
  align-items: baseline;
  gap: 6px;
  padding: 8px 0;
  font: 400 12px/1.4 'JetBrains Mono', monospace;
}

.signal-alert {
  border-left: 2px solid #FF4500;
  padding-left: 10px;
}

.signal-ts    { color: #666666; flex-shrink: 0; }
.signal-sep   { color: #333333; }
.signal-msg   { color: #FF6B35; }
.signal-nominal .signal-msg { color: #666666; }

.signal-divider {
  height: 1px;
  background: linear-gradient(90deg, #FF4500, transparent);
  opacity: 0.25;
  margin: 2px 0;
}
</style>
```

### Scan-line dividers

```css
.scan-divider {
  height: 1px;
  background: linear-gradient(90deg, var(--accent-1, #FF4500), transparent);
  margin: 8px 0;
  opacity: 0.4;
}
```

### Status dots

The single permitted glow in this theme — on active status dots only:

```html
<div class="dot-label dot-active">
  <span class="dot"></span>
  <span class="dot-text">ACTIVE</span>
</div>

<style>
/* signal-theme: permitted glow on active dot only */
.signal-theme .dot-active .dot {
  background: #FF4500;
  box-shadow: 0 0 4px #FF4500;
}
</style>
```

### Delta values

```html
<span class="signal-delta signal-delta-up">D+340%</span>
<span class="signal-delta signal-delta-down">D-12ms</span>

<style>
.signal-delta {
  font: 700 13px/1 'JetBrains Mono', monospace;
  font-variant-numeric: tabular-nums;
}
.signal-delta-up   { color: #FF4500; }
.signal-delta-down { color: #666666; }
</style>
```

## Alert state card

The only context where a card border appears:

```css
.card-alert {
  border: 1px solid #FF4500;
  background: #111111;
  border-radius: 0;
  padding: 12px;
}
.card-inactive {
  border: 1px solid #1A1A1A;
  background: #111111;
  border-radius: 0;
}
```

## Badge override

Use `dot-label` variant from `badges.md`. ALL CAPS, monospace, letter-spacing 0.10em. Signal-theme glow on active dot permitted.

## Progress bar override

Use `flat-bar` variant from `progress-bars.md`. Fill color: `#FF4500` (accent). No gradient.

## Gradient text

Disabled. All text flat.

## Style verification checklist

- [ ] One font: `'JetBrains Mono', monospace`
- [ ] `--accent-1: #FF4500` — used exclusively for alert/active state
- [ ] No rounded corners
- [ ] No card borders except `card-alert` and `card-inactive`
- [ ] Dense layout — no padding waste
- [ ] Glow only on active status dot, nowhere else

## What to avoid

Multiple accent colors, rounded cards, sans-serif fonts, decorative icons, any softness, gradients (except the scan-line), fills on inactive cards.

## File: references/styles/standard-reserve.md

# standard-reserve — Brand Style

Warm near-black canvas, cream typography, rose-gradient titles, four fixed role colors. Hairline role-tinted boxes instead of gradient borders. Derived from Aiz's STANDARD RESERVE overview sheet and Launch Day card.

## When to use

- Any STANDARD RESERVE infographic (protocol overview, launch sequence, monetary policy, auctions).
- Content where four entity roles need persistent color identity across multiple sheets.
- Dense diagram-heavy pages where gradient borders would muddy the hairline grid.

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Archivo Narrow', 'Arial Narrow', sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       color-mix(in srgb, var(--text-primary) 12%, transparent);

  /* canvas */
  --canvas:   #14100F;
  --panel:    #1C1715;
  --elevated: #241D1A;

  /* text */
  --text-primary:   #F0E7DE;
  --text-secondary: #B8ABA2;
  --text-muted:     #8A7E77;
  --on-accent:      #14100F;

  /* accent pair */
  --accent-1: #E8A0B4;
  --accent-2: #D4737F;

  /* role colors (fixed, do not rotate with the accent pair) */
  --c-charter: #E0846A;
  --c-bank:    #C79BDC;
  --c-branch:  #C4704A;
  --c-token:   #E8903C;

  /* semantic */
  --positive: #7FC98A;
  --negative: #D0002D;

  /* spacing */
  --gap-section:   32px;
  --gap-element:   16px;
  --gap-card:      12px;
  --pad-container: 20px;

  /* radius */
  --radius-card: 8px;
  --radius-pill: 4px;
  --radius-btn:  8px;
}
```

Hex values were read off the source images by eye, not pixel-sampled. Replace with exact brand hexes when available.

## Typography

Exactly two fonts.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo+Narrow:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap">
```

| Role | Font | Weight | Case | Size | Tracking |
|---|---|---|---|---|---|
| Hero title | Archivo Narrow | 700 | UPPER | 64-80px | 0.02em |
| Section title | Archivo Narrow | 700 | UPPER | 22-28px | 0.06em |
| Node value | Archivo Narrow | 700 | UPPER | 30-36px | 0.01em |
| Node label | Inter | 700 | UPPER | 11-13px | 0.08em |
| Body | Inter | 400 | Sentence | 13-15px | normal |
| Caption | Inter | 400 | Sentence | 11-12px | normal |

Body `line-height: 1.45`. Hero `line-height: 1`.

Gradient text on the hero title only, rose `--accent-1` to `--accent-2` at 30deg. Never on section titles, never on body.

## Role color system

Four fixed roles carried across every STANDARD RESERVE sheet so a reader learns the code once.

| Role | Token | Applies to |
|---|---|---|
| Charter | `--c-charter` | Charters, mint, allowlist, founder supply |
| Protocol | `--c-bank` | Central bank, vaults, monetary policy, liquidity |
| Token | `--c-token` | $STANDARD, emissions, tax, burns |
| Branch | `--c-branch` | Branches, expansion licenses, auctions |

Rose `--accent-1` is structural, not a role: hero title, spine, connectors, legend rules. Never tint a content node rose.

## Decorative DNA

### Hairline role box (primary container)

```css
.role-box {
  background: var(--panel);
  border: 1px solid color-mix(in srgb, var(--c-role) 45%, transparent);
  border-radius: var(--radius-card);
}
.role-box.is-focal {
  background: color-mix(in srgb, var(--c-role) 10%, var(--panel));
  border-color: color-mix(in srgb, var(--c-role) 70%, transparent);
}
```

Set `--c-role` per section. Max one focal per section.

### Gradient border (reserved)

Only the poster centerpiece container and the hero surface. Never on nodes, never on support cards.

```css
border: 1px solid transparent;
background:
  linear-gradient(var(--panel), var(--panel)) padding-box,
  linear-gradient(135deg,
    color-mix(in srgb, var(--accent-1) 22%, transparent),
    color-mix(in srgb, var(--accent-1) 44%, transparent)) border-box;
```

### Tagged header (cream banner tab)

The signature section label. Inverted from the default `tagged-header.md` variant: cream fill, canvas-colored text, with a hairline rule running right from the tab.

```css
.tagged-header {
  --notch: 12px;
  display: inline-flex; align-items: center;
  padding: 6px 24px 6px 12px;
  background: var(--text-primary);
  border-radius: 3px 0 0 3px;
  clip-path: polygon(0 0, calc(100% - var(--notch)) 0, 100% 50%, calc(100% - var(--notch)) 100%, 0 100%);
}
.tagged-header__label {
  font: 700 13px/1 'Inter', sans-serif;
  text-transform: uppercase; letter-spacing: 0.08em;
  color: var(--canvas);
}
```

### Glow

`text-shadow: 0 0 12px color-mix(in srgb, var(--accent-1) 20%, transparent)` on the hero title. Nowhere else.

### Background

Solid `--canvas`. Optional 3% noise overlay. No vignette, no grid overlay.

## Component DNA

- **Hero:** full-bleed left-aligned. Eyebrow in `--accent-1`, gradient title, tagline in `--text-secondary`, hairline rule below.
- **Badges:** `border-radius: var(--radius-pill)`, role color at 12% fill, 35% border, role-colored label.
- **Cards:** hairline only. No shadow. No gradient border.
- **Connectors:** 1px strokes, `color-mix(in srgb, var(--accent-1) 55%, transparent)`. Recurring or looping paths dashed `4 4`. Every label carries an opaque `--canvas` masking rect.
- **Footer:** `--text-muted`, Inter 400, 11px, split left takeaway / right attribution.
- **Icons:** Phosphor Bold, never wrapped in a container.

## Design decisions

- Dark canvas by default. No light variant.
- Accent pair plus four fixed role colors.
- Uppercase headers and labels. Sentence case body.
- Gradient text on the hero title only.
- Hairline borders. Gradient borders reserved for the centerpiece.
- Restrained glow on the hero title only.
- Noise overlay optional, no scan lines, no grid.
- Phosphor Bold icon weight.

## When NOT to use

- Non-STANDARD-RESERVE content. The four role colors mean nothing elsewhere.
- Light-mode or print-first deliverables.
- Pieces needing more than four semantic entity colors.

## File: references/styles/terminal.md

# terminal — Shell Output Style

Concept: Shell output. Data is program output. The user is reading a process.

100% monospace, left-aligned, GitHub-dark palette. Box-drawing for structure. No circles, no rounded shapes, no icons.

> **Font-rule override.** This style uses 1 font (JetBrains Mono only), overriding the SKILL.md "2 fonts default." The whole point is the shell-output identity — every character is monospace. Mixing fonts breaks the illusion.

## When to use

- Technical data, process output, protocol specs
- Developer-facing infographics
- Log-style timelines and status feeds
- Any content where a technical, no-decoration aesthetic is the point

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'JetBrains Mono', 'Fira Code', ui-monospace, monospace;
  --font-body:    'JetBrains Mono', 'Fira Code', ui-monospace, monospace;
  --font-mono:    'JetBrains Mono', 'Fira Code', ui-monospace, monospace;

  /* canvas */
  --canvas:          #0D1117;
  --panel:           #161B22;
  --elevated:        #1C2230;

  /* text — terminal syntax roles (never swap) */
  --text-primary:    #E6EDF3;   /* default output text */
  --text-secondary:  #A5D6FF;   /* strings / labels (pale blue) */
  --text-muted:      #8B949E;   /* comments / metadata (gray) */
  --on-accent:       #0D1117;

  /* accent — syntax color roles (fixed semantic, do not reassign) */
  --accent-1:        #3FB950;   /* prompts / section headers (green) */
  --accent-2:        #79C0FF;   /* values / numbers (blue) */
  --accent-error:    #F78166;   /* errors / negatives (red-orange) */
  --accent-string:   #A5D6FF;   /* strings / labels (pale blue) */
  --accent-comment:  #8B949E;   /* comments / metadata (gray) */

  /* semantic */
  --positive: #3FB950;
  --negative: #F78166;

  /* border */
  --border:          #30363D;   /* hairline, 0.5-1px only */

  /* spacing — compact, dense */
  --gap-section:     24px;
  --gap-element:     12px;
  --gap-card:        8px;
  --pad-container:   16px;

  /* radius — none */
  --radius-card:  0px;
  --radius-pill:  0px;
  --radius-btn:   0px;
}
```

## Typography

One font only: monospace. No sans-serif, no display font, no serif.

```html
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;700&display=swap">
```

Use `'JetBrains Mono', 'Fira Code', monospace` in all font-family declarations.

| Role | Weight | Case | Size | Letter-spacing |
|------|--------|------|------|----------------|
| Hero title / section header | 700 | UPPERCASE | 18-24px | 0.02em |
| Item label / prompt line | 700 | lowercase or UPPERCASE | 13-14px | 0 |
| Value / number | 400 | as-is | 14-18px | 0 |
| Body copy | 400 | Sentence | 13-14px | 0 |
| Metadata / comment | 400 | Sentence | 11-12px | 0 |

Minimum font size: 11px. Body: 14px. Major values: 18px.

## Layout rules

- **Left-align always.** No centering, no right-align.
- **Section dividers:** `────────────────` (box-drawing `─` U+2500) or `════════` for major breaks. Never gap alone.
- **Hierarchy via indentation:** 2-space or 4-space. Not via size differences.
- **Prompt lines:** `$ command --flag value`
- **Arrow outputs:** `→ result`
- **Tree structures:** `└─ child`, `├─ sibling`, `│  nested`
- **Timestamps:** `[2026-05-20 23:14:08]`

## Decorative DNA

### Cards / containers

Flat dark rectangles. Hairline border only (0.5-1px). No radius, no shadow, no glow.

```css
.card {
  background: var(--panel);
  border: 1px solid var(--border, #30363D);
  border-radius: 0;
  padding: 16px;
}
```

### No decorative elements

No gradients, no glows, no rounded corners, no icons, no emoji, no decorative shapes. Structure comes entirely from indentation, box-drawing characters, and the 5-color syntax palette.

### Color usage (strict semantic roles)

```css
/* Green: prompts, section headers, positive state */
.prompt, .section-header { color: #3FB950; }

/* Blue: values, numbers */
.value, .number { color: #79C0FF; }

/* Red-orange: errors, negatives */
.error, .negative { color: #F78166; }

/* Pale blue: strings, labels */
.label, .string { color: #A5D6FF; }

/* Gray: comments, metadata */
.comment, .meta { color: #8B949E; }
```

Never use one syntax color in another's semantic role.

### Prompt-style headers

```html
<div class="term-section">
  <div class="term-prompt">$ infographic --section tokenomics</div>
  <div class="term-divider">────────────────────────────────</div>
  <div class="term-content">
    <!-- section content -->
  </div>
</div>

<style>
.term-prompt {
  font: 700 14px/1.5 'JetBrains Mono', monospace;
  color: #3FB950;
}
.term-divider {
  font: 400 12px/1 'JetBrains Mono', monospace;
  color: #30363D;
  letter-spacing: -0.02em;
}
</style>
```

## Badge / status pill override

No background fill. Colored text only. Use syntax role colors.

```css
/* terminal badge: text only, no bg */
.badge-pill {
  background: transparent;
  border: none;
  padding: 0;
  font: 700 11px/1 'JetBrains Mono', monospace;
  letter-spacing: 0.04em;
}
.badge-active  { color: #3FB950; }
.badge-error   { color: #F78166; }
.badge-offline { color: #8B949E; }
```

## Progress bar override

Use ascii-bar variant from `progress-bars.md`. No graphical bars.

## Step-connector override

Square badges (not circles), monospace labels, no arrow tip on connector lines.

## Gradient text

Disabled. All text is flat syntax colors.

## Glow effects

Disabled. No `text-shadow`, no `box-shadow`.

## Style verification checklist

- [ ] One font family: `'JetBrains Mono', 'Fira Code', monospace` everywhere
- [ ] No rounded corners (`border-radius: 0` on all cards)
- [ ] Left-aligned only — no `text-align: center`
- [ ] Syntax colors used only in their defined semantic role
- [ ] No gradients, glows, icons, or emoji
- [ ] Box-drawing chars for dividers, not `<hr>` or gap-only

## What to avoid

Gradients, glows, rounded corners, sans-serif, centered text, decorative icons, filled backgrounds on badges, shadow effects.

## File: references/styles/vercel-dark.md

# vercel-dark — Developer Utility Style

Source: Vercel brand system — geist.vercel.app, vercel.com
Concept: Developer utility black. Pure white on pure black. Infrastructure as aesthetic. Everything reads like a deployment log or build output. Maximum contrast, zero warmth.

```
canvas-fit: [bento-box, dashboard, editorial]
```

## When to use

- Vercel product, deployment, or infrastructure infographics
- Frontend deployment metrics, build analytics
- Any content explicitly requesting the Vercel brand style
- Auto-selected when content is primarily about Vercel, Next.js deployments, or Vercel infrastructure

## CSS variables

```css
:root {
  /* shared tokens: structural CSS reads these, never a literal family or border color */
  --font-display: 'Inter', system-ui, sans-serif;
  --font-body:    'Inter', system-ui, sans-serif;
  --font-mono:    'JetBrains Mono', ui-monospace, monospace;
  --border:       var(--border-default);

  /* canvas — true black; the only style in the system that uses #000 */
  --canvas:        #000000;
  --panel:         #111111;
  --elevated:      #1A1A1A;

  /* no accent color */
  --accent-1:      #EDEDED;   /* set to primary text to avoid broken color-mix calls */
  --accent-2:      #888888;
  --on-accent:     #000000;

  /* text */
  --text-primary:   #EDEDED;
  --text-secondary: #888888;
  --text-muted:     #7C7C7C;

  /* borders */
  --border-default: #1A1A1A;   /* slightly warmer than OpenAI's rgba — more visible */
  --border-subtle:  #111111;

  /* semantic — no color */
  --positive: #EDEDED;
  --negative: #888888;

  /* spacing — information-rich but structured */
  --gap-section:   24px;
  --gap-element:   16px;
  --gap-card:      12px;
  --pad-container: 20px;

  /* radius — minimal, less than OpenAI */
  --radius-card:  4px;
  --radius-pill:  2px;
  --radius-btn:   2px;
}
```

## Typography

Geist and Geist Mono. Falls back to system-ui and monospace.

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500&family=JetBrains+Mono:wght@400;500&display=swap">
<!-- Geist not on Google Fonts — use Inter as nearest equivalent -->
<!-- For local installs: @font-face with Geist from vercel.com/font -->
```

| Role | Font | Weight | Case | Size | Notes |
|------|------|--------|------|------|-------|
| Hero | Inter (Geist) | 500 | as-is | 40-56px | letter-spacing -0.02em |
| Label | Inter | 500 | UPPERCASE | 11px | letter-spacing 0.08em, text-secondary |
| Slug / path | JetBrains Mono (Geist Mono) | 400 | as-is | 13px | text-primary |
| Body | Inter | 400 | Sentence | 14px | line-height 1.5, text-secondary |
| Metadata | Inter | 400 | Sentence | 11px | text-muted |

**Font weight 500 for all labels** — not 400, not 700. Medium only. No Bebas Neue or display-weight fonts.

## Decorative DNA

### Square status markers (signature element)

Never circles for status. Squares are the Vercel tell:

```css
.status-marker {
  width: 8px;
  height: 8px;
  border-radius: 0;          /* square — never circle */
  background: var(--text-primary);
  flex-shrink: 0;
}
.status-marker-secondary { background: var(--text-secondary); }
.status-marker-muted     { background: var(--text-muted); }
```

### Deployment-log copy

Slugs, hashes, paths, semver strings as structural content:

```html
<div class="deploy-entry">
  <span class="status-marker"></span>
  <span class="deploy-slug">prod-2026-05-20</span>
  <span class="deploy-arrow">-></span>
  <span class="deploy-state">live</span>
  <span class="deploy-time">14:22:08</span>
</div>

<style>
.deploy-entry {
  display: flex;
  align-items: center;
  gap: 8px;
  font: 400 13px/1 'JetBrains Mono', monospace;
  color: var(--text-secondary);
  padding: 8px 0;
  border-bottom: 1px solid var(--border-default);
}
.deploy-slug  { color: var(--text-primary); }
.deploy-arrow { color: var(--text-muted); }
.deploy-state { color: var(--text-primary); }
.deploy-time  { margin-left: auto; color: var(--text-muted); }
</style>
```

### Build status pattern

```html
<div class="build-status">
  <span class="status-marker"></span>
  <span class="build-label">READY</span>
  <span class="build-sep">·</span>
  <span class="build-ts">2026-05-20T14:22:08Z</span>
</div>
```

### Cards

```css
.card {
  background: var(--panel);
  border: 1px solid var(--border-default);
  border-radius: var(--radius-card, 4px);
  padding: 16px;
}
```

### Hairline dividers

```css
.divider {
  border: none;
  border-top: 1px solid var(--border-default);
  margin: 0;
}
```

## Layout rules

```
alignment:   left-aligned
hero:        large slug or build path in monospace — the aesthetic IS the output
sections:    hairline borders 1px #1A1A1A, tight spacing
cards:       minimal, hard edges, 4px max radius
grid:        clean columns, no bento complexity — grid-pure
density:     information-rich but not crowded — structured, not dense
```

## Gradient text

Disabled entirely.

## Style verification checklist

- [ ] Canvas is `#000000` — true black, the differentiator from OpenAI's `#0A0A0A`
- [ ] Square status markers — no circles, no dots
- [ ] Weight 500 for labels — not 400, not 700
- [ ] Deployment-log aesthetic: slugs, hashes, paths as content
- [ ] Max 4px border-radius
- [ ] No color, no gradient, no glow

## Forbidden

No color accent. No rounded corners above 4px. No gradient text. No glow or shadow. No warmth. No Bebas Neue or heavy display fonts. No decorative icons (functional only, 16px, text-secondary).

## File: references/templates/_signals.md

# Signals Template

Sibling infographic that surfaces **derived insight** from the same source data as a main infographic. A signal is a fact the viewer would miss by reading the presented data alone — hidden math, comparative weight, or second-order consequences. Loaded only when §8.6 Signal Sheet fires.

## When to use

Loaded by §8.6 of `SKILL.md` after the main infographic has shipped and the user opted in. Never used as a primary template — always a sibling to a main piece.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — using the `cheatsheet` template in **signals-variant mode** (see `references/templates/cheatsheet.md` §Signals variant). Grouped 3×3 grid, fixed card schema — no bento mixed-span here, signals demand uniformity for honest comparison.

## Default style

Inherit from the main infographic. Reuse the exact `--accent-1`, `--accent-2`, fonts, width, viewer-feature flags, creator-tools inclusion. **Never re-ask** §5 questions.

## Required elements

- `text.md` — atoms
- `layout.md` — canvas, grouped grid recipe
- `decorative.md` — gradient borders for cards, hairline group dividers
- `data-widgets.md` — for inline math display
- `annotation.md` — source citation labels (small uppercase chip beneath each card)

## Signal lenses

Exactly three lenses. Only emit groups with ≥1 surviving signal.

| Lens | What it surfaces | Card body shape |
|---|---|---|
| **Derived** | Hidden ratios, %s, dilution, runway, implied valuations not stated in source | Math expression, e.g. `40M / 200M = 20%` |
| **Comparative** | How a value sits vs. peers / benchmarks (only when peer data is supplied or web-searched) | `<this value> vs <peer median> (source: <domain>)` |
| **Causal** | Downstream consequence a non-expert wouldn't trace | Short chain: `A → B → C` |

## Two-pass extraction

### Pass 1 — Draft

Read source data + main infographic. Draft up to ~15 candidate signals. For each candidate produce:

```
{
  lens: derived | comparative | causal
  headline: plain-English claim, ≤10 words, verb-first
  evidence: math expression | comparison statement | causal chain
  source: data point reference (e.g., "ALLOCATION TABLE → TEAM ROW") or external domain
  confidence: high | medium | low
}
```

### Pass 2 — Cold critique

Re-read each candidate cold against source data only. Reject if any of:

- Cited source data doesn't actually support the claim
- Math doesn't reconcile when re-computed from scratch
- Causal chain requires assumptions not present in source data
- Confidence drops below `high` on re-evaluation

Surviving candidates are sorted by impact (causal weight, magnitude of derived value, divergence from comparative norm) and capped at **9 total**, **max 3 per lens**.

### Thin-data fallback

If <3 high-confidence signals survive Pass 2, do not write the file. Print:

```
Signal sheet: skipped — not enough derivable signals from the provided data.
```

§13 Closing Tip still prints last.

## Card schema (fixed)

Every card has exactly three slots. No icons, no chips, no decoration beyond the gradient border.

```html
<div class="signal-card">
  <h3 class="signal-headline gradient-text">{HEADLINE, UPPERCASE}</h3>
  <div class="signal-evidence">{math | comparison | causal chain}</div>
  <div class="signal-source">SRC: {source reference}</div>
</div>
```

```css
.signal-card {
  padding: 16px 20px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 24%, transparent),
      color-mix(in srgb, var(--accent-2) 32%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; gap: 8px;
  min-height: 144px;
}
.signal-headline {
  font: 700 16px/1.2 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  margin: 0;
}
.signal-evidence {
  font: 600 14px/1.3 var(--font-body);
  color: var(--text-primary);
  font-variant-numeric: tabular-nums;
}
.signal-source {
  font: 600 10px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-muted);
  margin-top: auto;
}
```

## Page structure

```html
<div class="infographic-canvas">

  <header class="signals-hero">
    <span class="eyebrow">{MAIN TITLE}</span>
    <h1 class="hero-title gradient-text">{Main Title} — Signals</h1>
    <p class="hero-sub">Derived insights from the underlying data.</p>
  </header>

  <section class="signal-group" data-lens="derived">
    <h2 class="group-label">DERIVED</h2>
    <div class="signal-row"><!-- 1–3 .signal-card --></div>
  </section>

  <section class="signal-group" data-lens="comparative">
    <h2 class="group-label">COMPARATIVE</h2>
    <div class="signal-row"><!-- 1–3 .signal-card --></div>
  </section>

  <section class="signal-group" data-lens="causal">
    <h2 class="group-label">CAUSAL</h2>
    <div class="signal-row"><!-- 1–3 .signal-card --></div>
  </section>

</div>
```

```css
.signal-group { margin-top: 32px; }
.group-label {
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.12em;
  color: var(--text-muted);
  margin-bottom: 12px;
  padding-bottom: 8px;
  border-bottom: 1px solid color-mix(in srgb, var(--text-muted) 30%, transparent);
}
.signal-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 16px;
}
```

Empty groups are not rendered. A sheet with only Derived + Causal renders two rows. The grid stays 3-column to keep card width consistent across groups; a row with 1 signal places that card in column 1 and leaves the rest empty (do not stretch).

## Composition rules

- Confidence is **never displayed**. It only filters at extraction.
- Every card must show its evidence inline. Numbers without their math are forbidden.
- Every card must cite a source. `SRC: <reference>` for in-data; `SRC: <domain>` for web-searched comparative.
- Headlines are verb-first or noun-first declarative — never questions, never speculation ("might", "could", "perhaps").
- No emoji. No icons on cards. The cards are about the claim, not the chrome.
- All §6 Generation Rules apply unchanged (4px grid, two-font, gradient text only on headers, etc.).

## Comparative sourcing

Three modes, picked by §8.6 step 2:

1. **User-provided** — user pastes peer data after the question. Cite as `SRC: USER-PROVIDED PEERS`.
2. **Web search** — Claude runs targeted searches for benchmark medians/norms relevant to the data points. Each comparative card cites the source domain. Skip cards where search yielded nothing reliable.
3. **Skip** — emit only Derived + Causal groups. Comparative group is not rendered.

## Output paths

| Step | Path |
|---|---|
| Standalone signal sheet | `./output/<kebab-name>-signals.html` + `.png` |
| Merged variant (when user merges) | `./output/<kebab-name>-merged.html` + `.png` |

Original `<kebab-name>.html` is never overwritten unless the user explicitly chooses "Replace main" after the merge variant is shown.

## Merge behavior

When the user signals merge (`merge signals`, `merge them`, `merge if accurate`):

1. Read the live `<kebab-name>.html` and the signals from `<kebab-name>-signals.html`.
2. Append a new `<section class="signals-section">` to the canvas as the final section. Inside, render the same grouped 3-column structure as the standalone sheet.
3. Write to `<kebab-name>-merged.html`. Do not modify `<kebab-name>.html`.
4. Export `<kebab-name>-merged.png`.
5. Print recap, then fire `AskUserQuestion` for `Replace main` / `Keep both`. On `Replace main`, copy merged HTML+PNG over the originals.

## Agent context behavior

Per §11:
- Auto-generate signal sheet (no opt-in possible).
- Skip comparative sourcing entirely (no user prompt, no web search latency).
- Never offer merge — ship `<name>-signals.html`+`.png` alongside `<name>.html`+`.png`.
- Thin-data fallback: skip silently.

## Anti-patterns

- Don't fabricate peer benchmarks. If no source, drop the comparative card.
- Don't restate facts already on the main infographic verbatim — that's not a signal.
- Don't show confidence tiers in the rendered output.
- Don't mix lenses inside a single card. One lens per card.
- Don't pad to fill a 3-card row. A row of 1 card is honest; a row padded with filler is not.
- Don't summarize the main infographic in the hero. The eyebrow + title is enough — readers already saw the parent.

## File: references/templates/allocation-breakdown.md

# Allocation Breakdown Template

Presents any allocation, distribution, or split: tokenomics, budget breakdowns, ownership splits, resource allocation, or any percentage-based division with supporting detail.

## When to use

User mentions any of: tokenomics, token economics, token distribution, vesting, supply allocation, TGE, FDV, token allocation, token breakdown, emission schedule, token launch, allocation chart.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip with total supply + accent KPIs, then mixed-span cards for allocation, vesting, utility, and emissions.

## Snippets

**Snippets:** `statistical` (KPI strip), `comparison` (utility breakdown).

**Element patterns:** pie or horizontal segmented bar from `references/elements/charts.md` (allocation), labeled progress bars from `references/elements/data-widgets.md` (vesting schedule, one bar per category).

## Default style

`aizfographics-style`

## Required elements

- `charts.md` — pie OR horizontal segmented bar (choice per the table in `charts.md`)
- `data-widgets.md` — big-number, KPI card, progress bar
- `connectors.md` — horizontal timeline spine (for vesting)
- `text.md` — all atoms
- `layout.md` — canvas, kpi-strip, grid recipes
- `decorative.md` — gradient borders, glow on key KPI, hero overlay
- `icons.md` — Phosphor Bold for KPI icons

## Section order

1. **Header strip** — project logo + "TOKENOMICS" badge
2. **Hero** — `{PROJECT}` gradient title + one-line subtitle
3. **Key metrics strip** — 3–4 KPIs: Total Supply, TGE Price, FDV, (optional) TGE Date
4. **Distribution chart** — pie (3-5 segments) OR horizontal segmented bar (2 or 6-8 segments, or any segment over 75%), per `charts.md`. Legend with allocation % + token amount per category.
5. **Vesting timeline** — horizontal timeline spine with 3–5 milestones (TGE, cliff ends, partial unlock, full unlock). Below: per-category vesting progress bars showing cliff + linear shape.
6. **Allocation detail cards** — one card per category with: name, percentage, token amount, vesting summary (cliff + schedule).
7. **Footer** — source/whitepaper version + project logo

## Content expectations (user should provide)

Required:
- Token name / ticker (e.g., $AIZ)
- Total supply
- Allocation categories with percentages (at least 3, ideally 4–6)

Strongly recommended:
- Vesting terms per category (cliff length, unlock schedule)

Nice-to-have:
- TGE date, initial price, FDV
- Project logo URL
- Source / document reference

If vesting terms aren't provided and the user says "standard" or "typical", apply sensible defaults and announce them:

> Using standard vesting: 12-month cliff for team/investors, linear 24-month unlock for community/ecosystem, linear 12-month for reserve. Override anything that doesn't match.

## Content rules

- Percentages in the chart must sum to exactly 100. If the user's numbers don't, ask — don't silently "fix" them.
- Token amounts: always formatted with commas (`1,000,000,000`) or short-form with units (`1B`). Pick one and be consistent.
- Dates in MMM YYYY or "Q1 2026" format. Never ambiguous ("soon", "later").

## Example content block (for Claude to fill in)

```
PROJECT: $AIZ
TOTAL SUPPLY: 1,000,000,000
TGE PRICE: $0.05
FDV: $50,000,000
TGE DATE: Q3 2026

ALLOCATIONS:
- Community: 40% (400M). TGE: 10%. Cliff: none. Unlock: linear 24 months.
- Ecosystem: 25% (250M). TGE: 5%. Cliff: none. Unlock: linear 36 months.
- Team: 20% (200M). TGE: 0%. Cliff: 12 months. Unlock: linear 24 months thereafter.
- Investors: 15% (150M). TGE: 0%. Cliff: 6 months. Unlock: linear 12 months thereafter.
```

## HTML skeleton (excerpt)

```html
<div class="infographic-canvas">

  <header class="section header-strip">
    <img src="{logo}" height="28" alt="{project}">
    <span class="badge">Tokenomics</span>
  </header>

  <section class="section hero">
    <div class="hero-bg"></div>
    <h1 class="hero-title gradient-text">{project}</h1>
    <p class="body">Token economics, distribution, and vesting.</p>
  </section>

  <section class="section kpi-strip" style="--kpi-count: 4;">
    <div class="kpi-card"><div class="kpi-icon"><i class="ph-bold ph-coins"></i></div>
      <div class="kpi-value">{total_supply}</div>
      <div class="kpi-label">Total supply</div>
    </div>
    <div class="kpi-card"><div class="kpi-icon"><i class="ph-bold ph-currency-circle-dollar"></i></div>
      <div class="kpi-value">${tge_price}</div>
      <div class="kpi-label">TGE price</div>
    </div>
    <div class="kpi-card"><div class="kpi-icon"><i class="ph-bold ph-chart-line-up"></i></div>
      <div class="kpi-value">${fdv}</div>
      <div class="kpi-label">FDV</div>
    </div>
    <div class="kpi-card"><div class="kpi-icon"><i class="ph-bold ph-calendar"></i></div>
      <div class="kpi-value">{tge_date}</div>
      <div class="kpi-label">TGE</div>
    </div>
  </section>

  <section class="section">
    <h2 class="section-title">Distribution</h2>
    <!-- pie OR segmented bar + legend -->
  </section>

  <section class="section">
    <h2 class="section-title">Vesting</h2>
    <!-- horizontal timeline + per-category progress bars -->
  </section>

  <section class="section">
    <h2 class="section-title">Allocation detail</h2>
    <div class="grid-2">
      <!-- one card per category: name, %, amount, vesting summary -->
    </div>
  </section>

  <footer class="footer">
    <span class="caption">Source: whitepaper v1.0</span>
    <img src="{logo}" height="20" alt="{project}">
  </footer>

</div>
```

## Accent pair selection

Default: pair #1 (`#F3A950` → `#F38150`, warm amber) — suits finance content.

Override to pair #3 (lime → gold) for DeFi / yield content.
Override to pair #6 (green → cyan) for protocol / infrastructure tokens.
Otherwise match the project's brand colors.

## Composition rules

- Chart is the visual anchor. Make sure it's large enough to read segment labels without zooming.
- KPI strip values lead with the most important metric (Total Supply) on the left.
- Timeline goes top-to-bottom in reading order: TGE always leftmost.
- Allocation detail cards sort by percentage, descending.
- If Community isn't the largest allocation, check with the user — it usually is, and reversal is often a data entry mistake.

## File: references/templates/case-study.md

# Case Study Infographic Template

Visual storytelling of a named growth case with methodology + replicable framework.

## When to use

User presents a documented case study with named company/person + specific metrics. Trigger phrases: "case study", "growth hack results", "how [company] grew", "success story", "[tactic] worked for [X]".

Use when you have:
- Named subject (company/person)
- Specific outcome metrics (revenue, conversion, growth rate)
- At least one documented mechanism or tactic in the source material

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero outcome + KPI cards + mechanism + application steps.

## Snippets

- `statistical` — headline outcome card(s)
- `comparison` — before vs after (if available)
- `grid-cards` — mechanism breakdown (2–3 key tactics)
- `process-flow` OR `list` (numbered variant) — How to Apply (4–5 step action framework)
- `comparison` — Search Keywords (compact reference table)

## Default style

`aizfographics-style` or `glassmorphism` for social growth content (glassmorphism for growth hacking per compact mode).

## Required elements

- `text.md` — all copy
- `layout.md` — grid recipes, spacing
- `icons.md` — one icon per mechanism card
- `comparison.md` — keyword table

## Section order (standard pattern)

```
┌──────────────────────────────────────────────┐
│ HERO: Outcome + named subject + timeframe    │
│ ── headline stat: "50% MRR Increase"         │
│ ── KPI row: [3 cards] results                │
├──────────────────────────────────────────────┤
│ MECHANISM CARD (wide: 1/2 or 1/3?)           │
│ ── "How They Did It"                         │
│ ── 2–3 key tactics with icons                │
├──────────────────────────────────────────────┤
│ CORE CARDS (3 columns):                       │
│ ── Card 1: First tactical insight            │
│ ── Card 2: Second tactical insight           │
│ ── Card 3: Third tactical insight            │
│ ⚠︎ if not enough space → reduce to 2 cards  │
│   but always show the mechanism               │
├──────────────────────────────────────────────┤
│ HOW TO APPLY (full-width, 1/-1)              │
│ ── 4–5 numbered steps                          │
│ ── concrete, executable                        │
│ ── NOT generic advice — reproduceable         │
├──────────────────────────────────────────────┤
│ SEARCH KEYWORDS (comparison table, narrow)   │
│ ── compact 2-col table                          │
│ ── use when searching to learn more           │
│ ── example format: "presell lifetime deals"   │
├──────────────────────────────────────────────┤
│ FOOTER: Source attribution                    │
└──────────────────────────────────────────────┘
```

## Content requirements (non-negotiable)

Every case study infographic must include **all four** layers:

1. **OUTCOME** — what happened, with numbers + timeframe
2. **MECHANISM** — the specific tactics they used (2–3 items)
3. **APPLICATION** — how YOU can do this, step-by-step (4–5 numbered actions)
4. **DISCOVERY** — search keywords or resource names so the reader can dig deeper

If the source material does not include application steps, infer them from the Mechanism by asking: "Given what they did, what's the closest reproducible sequence for a founder with similar resources?" — still output a concrete numbered list. Derive from context, don't punt.

## Copy constraints

- Hero headline = outcome-oriented but verb-driven: "Doubled ARPU", "Ship Nothing, Collect $20K"
- Mechanism cards = tactic names + 1-sentence explanation each
- Application steps = imperative mood, 8–15 words per step max
- Search table = exact phrases, not questions

## Common pitfall

If you only have "outcome + context" and skip mechanism/application sections, you are producing a 50% signal artifact. Expect a regeneration request. Default to including all four layers even if details are thin — extrapolate conservatively.

## Width & density

- Default: **1920px** (social/landscape optimized)
- Card count: ≤ 6 total (hero + 4 content + keywords) to preserve readability
- Font size floor: 14px body, 36px hero

## Related templates

- `cheatsheet` — for tip collections, not story-driven case studies
- `report` — for multi-case, data-heavy briefings

## File: references/templates/cheatsheet.md

# Cheatsheet Template

Dense quick-reference guide. Every pixel earns its place. Scannable at a glance, rewarding on a careful read.

## When to use

User mentions any of: cheatsheet, quick reference, pocket guide, tips, how to X, quick guide, reference card, key rules, strategy guide, condensed how-to, TL;DR.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip + mixed-span tip cards. Heavier rules get wider cards; quick lookups become tall sidebar cards; reference tables become full-bleed footer cards.

## Snippets

**Snippets:** `comparison` (reference table at bottom), optional `list` (numbered variant, when tips are ordered).

**Element patterns:** `callout-card` from `references/elements/callout-card.md` (per tip — was previously called `tip-card`; the `.tip-card` CSS class below is the local skin for this template).

**Canvas fallback:** if the user explicitly asks for the old uniform-grid look, swap to `bento-box` with `grid-cards` snippet replacing the mixed-span pattern.

## Default style

`aizfographics-style`

## Required elements

- `text.md` — all atoms
- `layout.md` — canvas, grid recipes, kpi-strip
- `decorative.md` — gradient borders, small angled dividers between content blocks
- `icons.md` — Phosphor Bold heavily used (one per tip card)
- `data-widgets.md` — big-number, progress bar, kpi-card
- `comparison.md` — feature-table for reference lookups

## Section order (most common pattern)

The bento canvas arranges these as a hero row plus 2–4 content rows of mixed-span cards.

1. **Hero card (full-bleed: `1 / -1`)** — "[TOPIC] CHEATSHEET" title + owner badge + 3–4 quick-stat KPIs inline
2. **Core rules row** — one wide card (`1 / 3`) with the headline rule list + 2 small tip cards (`3`, `4`)
3. **Themed tip rows** — 2–3 rows mixing wide tip-grid cards (callout-card variant) and list cards (numbered variant) based on content density
4. **Reference table card** — full-bleed (`1 / -1`) lookup/feature-table near the bottom
5. **Footer card** (optional, full-bleed) — source + version + attribution

Unlike tokenomics/ecosystem, cheatsheet card-mix is highly variable — the user's content dictates which cards become wide vs small.

## Tip card pattern

```html
<div class="tip-card">
  <div class="tip-icon"><i class="ph-bold ph-lightning"></i></div>
  <div class="tip-title">Stake early</div>
  <p class="tip-body">Earlier stakers compound higher multiplier bonuses in the first 30 days.</p>
</div>

<style>
.tip-card {
  padding: 12px 14px;
  background:
    linear-gradient(var(--panel), var(--panel)) padding-box,
    linear-gradient(135deg,
      color-mix(in srgb, var(--accent-1) 16%, transparent),
      color-mix(in srgb, var(--accent-1) 32%, transparent)) border-box;
  border: 1px solid transparent;
  border-radius: var(--radius-card);
  display: flex; flex-direction: column; gap: 6px;
}
.tip-icon {
  color: var(--accent-1);
  font-size: 20px;
}
.tip-title {
  font: 700 14px/1.2 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--text-primary);
}
.tip-body {
  font: 400 12px/1.4 var(--font-body);
  color: var(--text-secondary);
  margin: 0;
}
</style>
```

## Numbered list variant (when tips are ordered)

```html
<ol class="num-list">
  <li>
    <span class="num">01</span>
    <div>
      <h4 class="card-title">Open with a quick feeler</h4>
      <p class="body">Small stake. Read the table.</p>
    </div>
  </li>
  <!-- repeat -->
</ol>
```

## Reference table

Use the `.feature-table` from `comparison.md`, densified:

- Row padding 6–8px instead of 10–12px
- Font size 12px
- 2–4 columns typical (name | value | modifier | notes)

## Content expectations

Required:
- Topic name
- At least 4 tips or items

Strongly recommended:
- Groupings (sections) if >6 items
- Reference values or thresholds if applicable

Nice-to-have:
- Numeric stats for the quick-stats strip
- Formula or lookup table for the reference block

## Accent pair selection

Default: pair #3 (lime → gold) — energetic, matches cheatsheet vibe.
Override to pair #2 (yellow → orange) for "hot tips" feel.
Override to pair #6 (green → cyan) for technical/dev cheatsheets.
Otherwise match the subject's brand.

## Dimension guidance

Bento cheatsheets are landscape-first.

- Default: **1920w wide**, content-driven height.
- Very dense (20+ items across 4+ themes): keep 1920w; let height grow, or split into two cheatsheets per the §6 density cap.
- Compact / social variant only on explicit request: 1080w (collapses bento to 2 columns).

## HTML skeleton (excerpt)

```html
<div class="infographic-canvas">
  <div class="bento-grid">

    <section class="section bento-card s1"><!-- hero: 1 / -1 -->
      <span class="brand">{topic_owner}</span>
      <h1 class="hero-title gradient-text">{TOPIC} Cheatsheet</h1>
      <div class="kpi-strip"><!-- 3-4 headline stats inline --></div>
    </section>

    <section class="section bento-card s2"><!-- core rules: 1 / 3 -->
      <h2 class="card-title">Core rules</h2>
      <!-- numbered list of headline rules -->
    </section>
    <section class="section bento-card s3"><!-- tip: 3 --></section>
    <section class="section bento-card s4"><!-- tip: 4 --></section>

    <section class="section bento-card s5"><!-- themed tips wide: 1 / 3 --></section>
    <section class="section bento-card s6"><!-- tall lookup sidebar: 3 / 5, r3/r5 --></section>

    <section class="section bento-card s7"><!-- reference table: 1 / -1 -->
      <h2 class="card-title">Quick lookup</h2>
      <!-- feature-table -->
    </section>

    <footer class="section bento-card s8"><!-- footer: 1 / -1 -->
      <span class="caption">{source}</span>
      <span class="caption">v{version} · {date}</span>
    </footer>

  </div>
</div>
```

## Composition rules

- Density is the point. Don't pad.
- Every tip has an icon + title + 1-sentence body. Not 2. Not 0.
- Headlines are verb-first when possible: "Stake early" not "Early staking".
- Reference tables go last before the footer — they're look-up material, not scanning material.
- If you run out of space, split into two cheatsheets rather than shrink type below 11px.

## Anti-patterns

- Don't mix bullet lists and numbered lists within one infographic. Pick one ordering semantic.
- Don't let any tip card exceed 25 words of body copy.
- Don't add decorative dividers between every tip — decoration must be structural (between sections, not between parallel items).

---

## Signals variant

Used by §8.6 Signal Sheet (see `references/templates/_signals.md`). This variant constrains the cheatsheet base to a uniform grouped 3-column grid for honest cross-card comparison. **Not a standalone trigger** — only loaded when the signals flow fires.

### Differences from default cheatsheet

| Aspect | Default cheatsheet | Signals variant |
|---|---|---|
| Layout | `bento-box` mixed-span | Grouped 3-column grid (no mixed spans) |
| Grouping | Themed rows, content-driven | Fixed lenses: Derived / Comparative / Causal |
| Card schema | Icon + title + body | Headline + evidence (math/comparison/causal) + source citation |
| Card count | ≤ 16 | ≤ 9 total, ≤ 3 per lens |
| Hero card | Topic + KPI strip | Eyebrow (parent title) + "{Title} — Signals" + one-line subtitle |
| Reference table | Required at bottom | Omitted |
| Footer card | Optional | Omitted (cards already cite sources) |
| Icons | One per card | None (chrome stays out of the way of the claim) |

### When to use this variant vs default

- §8.6 fires → signals variant.
- User asks for a "cheatsheet" of any kind → default bento variant.
- The signals variant is never the answer to "make me a cheatsheet" on its own.

### Grid behavior

`display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px;` per lens-group. A group with fewer than 3 cards leaves the trailing columns empty — cards do not stretch. Empty lens groups are not rendered (so a sheet may show 1, 2, or 3 groups).

### Inheritance from default

Tokens, fonts, accent pair, viewer-feature inclusion, creator-tools inclusion, density rules, no-emoji rule, gradient-text-on-headers-only rule — all inherited from the default cheatsheet template and §6.

See `references/templates/_signals.md` for the full card schema, two-pass extraction protocol, comparative sourcing modes, merge behavior, and agent-context rules.

## File: references/templates/collection-showcase.md

# Collection Showcase Template

Collection overview with traits, rarity breakdown, and featured items. For any curated collection: NFT drops, product lines, card sets, item catalogues, or asset showcases.

## When to use

User mentions: NFT collection, mint, traits, rarity chart, floor stats, NFT showcase, collection overview, trait breakdown, product collection, item showcase, card set, asset catalogue.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip with collection KPIs, then a wide `grid-cards` snippet for the item gallery, with optional rarity-chart card alongside.

## Snippets

**Snippets:** `statistical` (collection KPI strip), `grid-cards` (item gallery).

**Element patterns:** chart variants from `references/elements/charts.md` (trait rarity breakdown, optional).

## Default style

`aizfographics-style`

## Required elements

- `text.md`, `layout.md`, `decorative.md`, `icons.md`
- `data-widgets.md` — KPI strip
- `charts.md` — rarity breakdown (donut or segmented bar)
- Optional `comparison.md` for legendary/rare/common comparison

## Section order

1. **Header strip** — collection name + "COLLECTION OVERVIEW" badge + chain indicator
2. **Hero** — collection title + one-line theme + featured hero image (or placeholder grid)
3. **Collection stats** — supply / owners / floor / volume
4. **Rarity distribution** — breakdown by tier (Legendary / Epic / Rare / Common)
5. **Featured traits** — grid of 4–8 iconic traits with rarity %s
6. **Sample items** — 4–6 item thumbnails with names + tier labels
7. **Mint / where to buy** — CTA block with marketplace links
8. **Footer** — creator, date, collection address (truncated)

## Content expectations

Required:
- Collection name + chain
- Total supply
- At least 3 rarity tiers with counts

Strongly recommended:
- Floor price (with date stamp)
- Owner count
- Sample image URLs
- Featured trait breakdowns

Nice-to-have:
- Mint start / end dates
- Marketplace links
- Creator info

## Item card pattern

```html
<div class="nft-card">
  <div class="nft-image">
    <img src="{image_url}" alt="{item_name}">
  </div>
  <div class="nft-tier tier-legendary">Legendary</div>
  <div class="nft-name">#0042 — Solar</div>
</div>

<style>
.nft-card {
  background: var(--panel);
  border-radius: var(--radius-card);
  overflow: hidden;
  border: 1px solid color-mix(in srgb, var(--accent-1) 25%, transparent);
  display: flex;
  flex-direction: column;
}
.nft-image {
  aspect-ratio: 1 / 1;
  background: var(--elevated);
  overflow: hidden;
}
.nft-image img { width: 100%; height: 100%; object-fit: cover; }
.nft-tier {
  font: 700 10px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 4px 10px;
  background: var(--elevated);
}
.tier-legendary { background: color-mix(in srgb, #FFD166 30%, var(--elevated)); color: #FFD166; }
.tier-epic      { background: color-mix(in srgb, #C57AFF 30%, var(--elevated)); color: #C57AFF; }
.tier-rare      { background: color-mix(in srgb, #42D4F4 30%, var(--elevated)); color: #42D4F4; }
.tier-common    { background: var(--elevated); color: var(--text-secondary); }
.nft-name {
  padding: 8px 12px;
  font: 700 12px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.04em;
}
</style>
```

## Trait breakdown table

```html
<table class="trait-table">
  <thead><tr><th>Trait</th><th>Count</th><th>% of supply</th></tr></thead>
  <tbody>
    <tr><td>Golden Crown</td><td>42</td><td class="val-accent">0.42%</td></tr>
    <tr><td>Laser Eyes</td><td>128</td><td class="val-accent">1.28%</td></tr>
    <!-- … -->
  </tbody>
</table>
```

Use `.feature-table` styling from the comparison element.

## Content rules

- **Always include chain.** NFT content without chain context is confusing — Ethereum and Solana are very different markets.
- **Rarity tiers are collection-defined.** Don't impose Legendary/Epic/Rare/Common if the creator uses Mythic/Ultra/Standard.
- **Floor price is volatile.** Stamp with date+time or mark "as of {date}".
- **Sample items chosen for diversity**, not just for rarity — show the range.

## Accent pair selection

Default: pair #4 (red → pink) — NFT culture energy.
Override to match collection's brand palette.

## Dimension guidance

Width only; height follows content (SKILL.md §6). Default 1920w. Rich showcases simply run taller.

## File: references/templates/concept-explainer.md

# Concept Explainer Template

"How does X work?" content for any concept, protocol, system, or mechanism. Linear narrative with context, core flow, and implications.

## When to use

User mentions: explain X, how does X work, what is X, walk me through X, explainer, concept breakdown, mechanism breakdown, protocol explainer, primer — AND wants a visual output.

## Canvas

`poster` (see `references/canvases/poster.md`) — the mechanism flow is the centerpiece, supports carry the KPIs and definitions.

## Snippets

**Snippets:** `process-flow` (centerpiece, the mechanism), `statistical` (header KPIs), `list` (definitions / glossary in supports).

## Default style

`aizfographics-style` (or `blueprint` if the content is highly technical).

## Required elements

- `connectors.md` — step connectors, flow arrows
- `text.md` — all atoms
- `layout.md` — canvas, grid recipes
- `decorative.md` — gradient borders, optional hero overlay
- `icons.md` — Phosphor Bold
- `data-widgets.md` — KPI strip
- Optionally `charts.md` if the mechanism involves proportional breakdowns

## Section order

1. **Header strip** — project/protocol logo + "EXPLAINER" badge
2. **Hero** — "How {X} works" gradient title + one-line pitch
3. **TL;DR strip** — 3–4 single-sentence bullet points summarizing the whole thing
4. **Core flow** — `process-flow` with 3–6 numbered steps
5. **Key numbers** — KPI strip (fees, capacity, throughput, TVL — whatever's relevant)
6. **Why it matters** — 1–2 callout cards explaining implications
7. **Footer** — source, version

## Content expectations

Required:
- Thing being explained (clear scope, not "everything about DeFi")
- 3–6 sequential steps that describe the mechanism
- One-line summary of what the thing does

Strongly recommended:
- Concrete numbers (fees, speeds, capacity) that make it real
- Before/after or with/without comparison
- Specific use case that motivates the explanation

## TL;DR block pattern

```html
<section class="section tldr">
  <h2 class="section-title">TL;DR</h2>
  <ul class="tldr-list">
    <li><i class="ph-bold ph-caret-right"></i>{User deposits asset X into a contract}</li>
    <li><i class="ph-bold ph-caret-right"></i>{Contract routes it to yield source Y}</li>
    <li><i class="ph-bold ph-caret-right"></i>{Rewards flow back proportionally}</li>
    <li><i class="ph-bold ph-caret-right"></i>{No active management needed}</li>
  </ul>
</section>

<style>
.tldr-list {
  list-style: none; padding: 0; margin: 0;
  display: flex; flex-direction: column; gap: 8px;
}
.tldr-list li {
  display: grid;
  grid-template-columns: 20px 1fr;
  gap: 10px;
  align-items: start;
  font: 400 15px/1.4 var(--font-body);
  color: var(--text-primary);
}
.tldr-list i {
  color: var(--accent-1);
  font-size: 14px;
  margin-top: 4px;
}
</style>
```

## Content rules

- **Each step is one sentence.** If a step needs more, split it into two steps.
- **Numbers should be checkable.** "Fast" means nothing; "~2s finality" is a claim the reader can verify.
- **No jargon without introduction.** If you use "L2" or "MEV", define it on first mention in the hero or TL;DR.
- **Linear flow only.** If the mechanism has branches, use the flowchart template instead — concept-explainer is for "step 1 → step 2 → step 3".

## Accent pair selection

Default: pair #6 (green → cyan) — tech/protocol vibe.
Override to pair #1 (amber) for finance-adjacent mechanisms (lending, yield).
Override to pair #3 (lime → gold) for DeFi primitives (AMMs, farming).

## Dimension guidance

Width only; height follows content (SKILL.md §6). Default 1920w. Adding charts and callouts makes the canvas taller, nothing else changes.

## File: references/templates/distribution-guide.md

# Distribution Guide Template

Eligibility, allocation, claim steps, and deadlines for any distribution event: airdrops, giveaways, reward campaigns, grants, or public launches. High-stakes informational content — clarity beats style.

## When to use

User mentions: airdrop, claim guide, eligibility infographic, airdrop eligibility, claim instructions, airdrop breakdown, retro rewards, giveaway guide, reward campaign, distribution event, grant guide.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip with allocation + KPIs, then mixed-span cards for eligibility, claim steps, and deadlines.

## Snippets

**Snippets:** `statistical` (allocation KPI strip), `list` (eligibility criteria), `process-flow` (claim steps), `timeline` (deadlines).

## Default style

`aizfographics-style`

## Required elements

- `text.md`, `layout.md`, `decorative.md`, `icons.md`
- `data-widgets.md` — big-number for total allocation
- `connectors.md` — timeline for deadlines, step connectors for claim flow
- Optionally `charts.md` for allocation breakdown

## Section order

1. **Header strip** — project logo + "DISTRIBUTION GUIDE" badge + status tag (Live / Ending Soon / Closed)
2. **Hero** — "$TOKEN Airdrop" title + one-line summary
3. **Allocation stats** — Total tokens + % of supply + recipient count
4. **Eligibility criteria** — numbered list of requirements (must hold X / staked Y / used Z)
5. **Claim steps** — process-flow with 3–5 steps (visit → connect → verify → claim)
6. **Timeline / deadlines** — horizontal timeline with key dates (snapshot, claim window, expiry)
7. **Warnings** — callout with security reminders (no DMs, official URL only)
8. **Footer** — official URL, support channel

## Content expectations

Required:
- Token name and ticker
- Total airdrop allocation
- Eligibility criteria (concrete rules)
- Claim URL
- Deadlines (snapshot date, claim opens, claim closes)

Strongly recommended:
- Expected distribution shape (per-user, tiered)
- Required wallet or credential (EVM, solana, Discord, etc.)
- Known issues or FAQ

## Warnings block pattern

```html
<section class="section warnings">
  <h2 class="section-title">Stay safe</h2>
  <ul class="warning-list">
    <li><i class="ph-bold ph-warning"></i>
      Only claim from the official URL: <strong>{official_url}</strong>
    </li>
    <li><i class="ph-bold ph-warning"></i>
      No team member will DM you first. Ignore unsolicited messages.
    </li>
    <li><i class="ph-bold ph-warning"></i>
      Never share your seed phrase. The claim flow only needs a signature, not your keys.
    </li>
  </ul>
</section>

<style>
.warnings {
  padding: 16px;
  border: 1px solid color-mix(in srgb, var(--negative) 40%, transparent);
  background: color-mix(in srgb, var(--negative) 5%, transparent);
  border-radius: var(--radius-card);
}
.warning-list {
  list-style: none; padding: 0; margin: 0;
  display: flex; flex-direction: column; gap: 8px;
}
.warning-list li {
  display: grid;
  grid-template-columns: 22px 1fr;
  gap: 10px;
  font: 400 13px/1.4 var(--font-body);
  color: var(--text-primary);
}
.warning-list i { color: var(--negative); font-size: 16px; margin-top: 2px; }
.warning-list strong { color: var(--accent-1); }
</style>
```

The warnings section is **mandatory** in every distribution infographic involving a claim flow. Distribution events are high-phishing-risk; the infographic shares partial responsibility for user safety.

## Content rules

- **Claim URL appears exactly twice** — in the warnings block and in the footer. Never in the body.
- **Deadlines explicit.** Always include timezone (UTC preferred). "7-day window" without a start date is useless.
- **Eligibility is binary where possible.** "Held X on date Y" = yes/no. Avoid "active participant" (too subjective).
- **Numbers round carefully.** "2.5M tokens" not "2,500,000" in hero; full number in the stats strip.

## Accent pair selection

Default: pair #2 (gold → orange) — launch / announcement energy.
Override to pair #4 (red → pink) if the drop is time-critical / competitive.

## Dimension guidance

Width only; height follows content (SKILL.md §6). Default 1920w.

## Anti-patterns

- Never exaggerate eligibility ("everyone qualifies" — no)
- Never omit deadlines ("soon" — no)
- Never substitute claim URL with an abbreviated one ("bit.ly/..." invites phishing copies). Full domain only.

## File: references/templates/ecosystem-overview.md

# Ecosystem Overview Template

Catalogs partners, integrations, deployments, or projects within a platform's ecosystem. Dense, information-heavy, category-grouped.

## When to use

User mentions any of: ecosystem, integrations, partners, partnerships, deployments, built on, chain overview, protocol catalogue, projects on X, who's building on.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip + category cards of varied span. Each category becomes a bento card whose width reflects how many projects it holds; the most prominent category gets a wide card, smaller categories tile alongside.

## Snippets

**Snippets:** `grid-cards` (logo grids inside each category card), `statistical` (hero KPI strip).

**Canvas fallback:** for very flat ecosystems with no category weighting, switch to `bento-box` with one large `grid-cards` snippet filling the body instead of per-category cards.

## Default style

`aizfographics-style`

## Required elements

- `text.md` — all atoms
- `layout.md` — canvas, grid recipes, section containers
- `decorative.md` — gradient borders on cards, accent dividers between categories
- `icons.md` — Phosphor Bold for category icons, Iconify for chain logos if needed
- Optionally `data-widgets.md` — if each project has a headline metric (TVL, users)

## Section order

Arranged as a hero card plus 2–3 rows of category cards.

1. **Hero card (full-bleed)** — platform logo + `{PLATFORM} ECOSYSTEM` title + subtitle (`{n} projects across {m} categories`) + 3–4 ecosystem KPIs inline (total projects, TVL, active users, categories)
2. **Category cards** — one bento card per category, sized to project count:
   - Largest category (10+ projects): wide card (`1 / 3` or `1 / -1`) with internal 3- or 4-column eco-card grid
   - Medium category (5–9 projects): half-width (`1 / 3` or `3 / 5`) with 2- or 3-column grid
   - Small category (≤ 4 projects): quarter-width single column
3. **Featured / spotlight card** (optional) — a tall sidebar (`grid-row: N / N+2`) highlighting one project with logo + 1-paragraph description
4. **Footer card (full-bleed)** — source/URL + attribution + last-updated date

## Content expectations

Required:
- Platform name (e.g., "Abstract")
- At least one category with 2+ projects
- For each project: name (logos strongly recommended, else styled placeholder)

Strongly recommended:
- Categories for grouping (DeFi, Gaming, NFTs, Infra, Wallets, etc.)
- One-line description per project

Nice-to-have:
- Logo URLs
- Category icons
- Per-project metrics

## Category guidance

Common categories for crypto ecosystems:

- DeFi (DEX, lending, yield, derivatives)
- Gaming (games, platforms, publishers)
- NFT (marketplaces, collections, tools)
- Infra (RPC, indexing, data, developer tools)
- Wallets
- Bridges
- Launchpads
- Social / community
- Oracles / data
- L2 / scaling

If the user gives a flat list without categories, ask whether to group — many lists have obvious groupings.

## Card content pattern

```
┌──────────────────────┐
│ [LOGO]  Relay        │
│         DEX / BRIDGE │
│                      │
│ Instant cross-chain  │
│ swaps on Abstract.   │
└──────────────────────┘
```

Logo top-left. Name uppercase. Category tag in accent-1 below name. Optional description in 1–2 body lines.

## Column counts by total projects

Per `grid-cards.md` adaptation rules. Within a category:

| Projects in category | Columns |
|---------------------|---------|
| 1–3 | 3 |
| 4–6 | 3 |
| 7–9 | 3 |
| 10+ | 4 (dense card variant) |

Keep column count consistent across categories within a single infographic.

## HTML skeleton (excerpt)

```html
<div class="infographic-canvas">
  <div class="bento-grid">

    <section class="section bento-card s1"><!-- hero: 1 / -1 -->
      <img src="{platform_logo}" height="28" alt="{platform}">
      <h1 class="hero-title gradient-text">{platform} Ecosystem</h1>
      <p class="body">{n} projects across {m} categories.</p>
      <div class="kpi-strip"><!-- 3-4 ecosystem KPIs --></div>
    </section>

    <!-- biggest category: wide card 1 / 3 -->
    <section class="section bento-card s2">
      <div class="cat-header">
        <span class="badge"><i class="ph-bold ph-currency-circle-dollar"></i> DeFi</span>
        <span class="caption">{count} projects</span>
      </div>
      <div class="grid-3"><!-- .eco-card per project --></div>
    </section>

    <!-- medium category: 3 / 5 -->
    <section class="section bento-card s3">
      <div class="cat-header"><span class="badge">Gaming</span></div>
      <div class="grid-2"><!-- .eco-card per project --></div>
    </section>

    <!-- small categories alongside -->
    <section class="section bento-card s4"><!-- NFTs --></section>
    <section class="section bento-card s5"><!-- Infra --></section>
    <section class="section bento-card s6"><!-- Wallets --></section>

    <footer class="section bento-card s7"><!-- footer: 1 / -1 -->
      <span class="caption">Updated {date}</span>
      <img src="{platform_logo}" height="20" alt="{platform}">
    </footer>

  </div>
</div>
```

## Accent pair selection

Default: pair #6 (green → cyan) — matches protocol / ecosystem energy.
Override to pair #1 (amber) for DeFi-heavy ecosystems.
Override to pair #4 (red → pink) for NFT-focused ecosystems.
Override to match the platform's brand.

## Dimension guidance

Bento ecosystem overviews are landscape-first.

- Default: **1920w wide**, content-driven height.
- Very dense (40+ projects across 6+ categories): keep 1920w; let height grow, or split into per-category standalones via §8.5.
- Compact / social variant only on explicit request: 1080w (collapses to a 2-column bento — works only for ≤ 12 projects).

## Composition rules

- Every card in a category has the same fields in the same order.
- Logos should all be square or padded to square. Don't stretch.
- Category ordering: most prominent first, or alphabetical. Pick one and be consistent across infographics in a series.
- One accent color pair for the whole infographic. Don't color-code categories unless that's the whole point of the visual.
- If the ecosystem has 40+ projects, consider splitting into multiple infographics (e.g., "DeFi" standalone, "Gaming" standalone).

## File: references/templates/game-mechanics.md

# Game Mechanics Template

Deep-dive on a specific game system — not the whole game (that's `game-overview`), but one mechanic explained in detail. Stats, formulas, and interaction rules.

## When to use

User mentions: game mechanic, mechanic breakdown, damage formula, staking mechanic, combat system, level-up system, how {specific feature} works in the game.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero with key stats, then mixed-span cards for the interaction flow, formula breakdown, and values lookup.

## Snippets

**Snippets:** `statistical` (hero KPI strip), `process-flow` (interaction sequence), `comparison` (values lookup table).

**Element patterns:** `formula-block` (template-local inline HTML pattern — not a reusable element, see template body below — used when a damage/yield formula is involved).

## Default style

`aizfographics-style` or `retro` for pixel-art games.

## Required elements

- `text.md`, `layout.md`, `decorative.md`, `icons.md`
- `data-widgets.md` — KPI strip for key numbers
- `charts.md` — optional scaling curves
- `connectors.md` — interaction sequence arrows
- `comparison.md` — value lookup tables

## Section order

1. **Header strip** — game logo + "GAME MECHANICS" badge + mechanic name
2. **Hero** — mechanic name + one-line role in the game
3. **Core numbers** — KPI strip (base values, caps, cooldowns)
4. **Formula / calculation** — if the mechanic has a formula, show it with variables labeled
5. **Interaction flow** — 3–5 step process showing how the mechanic plays out in a turn/match
6. **Value lookup table** — scaling values by level/tier/rank
7. **Edge cases** — 2–3 callouts for counter-intuitive interactions
8. **Footer** — patch version, balance notes date

## Content expectations

Required:
- Mechanic name
- Core numeric parameters (values, caps)
- Basic interaction description

Strongly recommended:
- Formula if one exists
- Scaling table by tier/level
- Game version / patch number

## Formula block pattern

```html
<section class="section formula">
  <h2 class="section-title">Damage formula</h2>
  <div class="formula-box">
    <div class="formula-expression">
      <span class="var">ATK</span>
      <span class="op">×</span>
      <span class="paren">(</span>
      <span class="literal">1</span>
      <span class="op">+</span>
      <span class="var">CRIT%</span>
      <span class="op">×</span>
      <span class="var">CRIT_MULT</span>
      <span class="paren">)</span>
      <span class="op">÷</span>
      <span class="var">DEF</span>
    </div>
    <ul class="formula-legend">
      <li><span class="var">ATK</span> attack stat of the attacker</li>
      <li><span class="var">CRIT%</span> chance of a critical hit (0–1)</li>
      <li><span class="var">CRIT_MULT</span> critical hit multiplier (default 2×)</li>
      <li><span class="var">DEF</span> defense stat of the target</li>
    </ul>
  </div>
</section>

<style>
.formula-box {
  padding: 24px;
  background: var(--elevated);
  border: 1px solid color-mix(in srgb, var(--accent-1) 35%, transparent);
  border-radius: var(--radius-card);
}
.formula-expression {
  font: 400 28px/1.2 var(--font-mono);
  text-align: center;
  color: var(--text-primary);
  margin-bottom: 16px;
  font-variant-numeric: tabular-nums;
  display: flex; flex-wrap: wrap; justify-content: center; gap: 8px;
}
.formula-expression .var {
  color: var(--accent-1);
  font-weight: 700;
}
.formula-expression .literal {
  color: var(--accent-2);
}
.formula-expression .op,
.formula-expression .paren {
  color: var(--text-secondary);
}
.formula-legend {
  list-style: none; padding: 0; margin: 0;
  display: flex; flex-direction: column; gap: 4px;
  font: 400 12px/1.4 var(--font-body);
  color: var(--text-secondary);
}
.formula-legend .var {
  font-family: var(--font-mono);
  font-weight: 700;
  color: var(--accent-1);
  margin-right: 8px;
}
</style>
```

## Scaling table pattern

Use `.feature-table` from comparison element with a level column and stat columns.

## Content rules

- **Number the steps of interactions.** Each step is a discrete tick/turn.
- **Formula variables consistent case** across formula, legend, table.
- **Edge cases labeled warning-yellow**, not red. They're surprises, not errors.
- **Patch version required.** Mechanics change. A mechanics infographic without version is stale by next patch.

## Accent pair selection

Default: pair #3 (lime → gold) — energetic gaming feel.
Override to pair #4 (red → pink) for combat-focused mechanics.
Override to pair #2 (gold → orange) for economy-focused mechanics (farming, trading).

## Dimension guidance

Width only; height follows content (SKILL.md §6). Default 1920w. Formulas, tables and flow sit in bento cards rather than one tall stack.

## Anti-patterns

- Don't show a formula without variable legend.
- Don't publish without patch version / date.
- Don't mix multiple mechanics — one infographic, one mechanic.

## File: references/templates/game-overview.md

# Game Overview Template

Comprehensive single-page introduction to a game. Hero visual, core loop, key mechanics, progression, and where to start.

## When to use

User mentions: game overview, whitepaper visual, game infographic, introduce game, game pitch visual, game summary. Often paired with gaming content (Gigaverse, Parallel, etc.).

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip + mixed-span cards for stats, features, core loop, progression, and start-steps. Each section is its own bento card sized to weight: a feature gets a wide card, a stat gets a small one, the core-loop card can be tall to accommodate a `circular-flow` snippet.

## Snippets

**Snippets:** `statistical` (hero KPIs), `grid-cards` (features), `circular-flow` (core loop), `process-flow` (start steps / progression), `list` (highlights).

**Canvas fallback:** if the user wants a traditional one-column read-through, use `editorial` canvas instead with the same snippet list interleaved with prose.

## Default style

`aizfographics-style` or `retro` if the game is pixel-art.

## Required elements

- `text.md`, `layout.md`, `decorative.md`, `icons.md`
- `data-widgets.md` — big numbers for game stats
- `connectors.md` — for core loop arrows
- Optionally `charts.md`, `comparison.md`

## Section order

Arranged as a hero card plus 2–3 rows of mixed cards.

1. **Hero card (full-bleed)** — game logo + game title + tagline + 4 key-stat KPIs inline (genre / chain / players / season). Key art can sit inside the hero or become its own tall sidebar card.
2. **Core loop card (wide or tall)** — circular-flow OR 3–5 step process. If the loop is the centerpiece, give it `1 / 3` plus `grid-row` span 2.
3. **Feature cards** — 3–6 small/medium bento cards alongside the loop. Each feature card is a mini grid-cards-style cell (icon + title + 1-line body + optional badge).
4. **Progression / economy card (medium)** — short description with 1–2 supporting stats.
5. **How to start card (wide)** — 3–4 steps as a numbered list in one wide card. Sits in the bottom row.
6. **Footer card (full-bleed, optional)** — links, socials, key dates.

## Content expectations

Required:
- Game name + genre
- Platform/chain(s)
- 3–5 core features
- Brief gameplay loop description

Strongly recommended:
- Key stats (active players, total matches, season duration)
- How to start steps
- Key art / screenshot URLs

## Core loop pattern

Use `circular-flow` for cyclical games (stake → play → earn → upgrade → stake). Use `process-flow` for linear games with distinct phases (tutorial → ranked → prestige).

## Feature card variant

```html
<div class="feature-card">
  <div class="feature-icon"><i class="ph-bold ph-sword"></i></div>
  <h3 class="card-title">Real-time combat</h3>
  <p class="body">Live 4v4 matches with active ability management.</p>
  <div class="feature-meta">
    <span class="badge">PvP</span>
  </div>
</div>
```

Use the standard `grid-cards` layout spec (batch-1 grid-cards.md) for the grid wrapper.

## Content rules

- **Show, don't describe.** Include at least one key-art image if available. A game overview without art is weaker than one with a placeholder.
- **One loop metaphor.** If you show a cycle, everything else should feed into that framing. Don't mix "cycle" and "funnel" language for the same mechanic.
- **Concrete numbers.** "Fast matches" vs "3-min matches" — always the second.
- **Start steps last.** CTA at the bottom matches reading flow.

## Accent pair selection

Default: match game's brand palette.
Fallback: pair #4 (red → pink) for action/competitive games, pair #3 (lime → gold) for economy-heavy games, pair #6 (green → cyan) for sci-fi.

## Dimension guidance

Bento game overviews are landscape-first.

- Default: **1920w wide**, content-driven height — fits hero + loop + features + start steps comfortably.
- Pitch-deck variant: 1920w with tighter row count (skip progression card if the user wants 3 rows max).
- Social teaser variant only on explicit request: 1080w (collapses bento to 2 columns; drop loop card or make it row-1).

## File: references/templates/how-it-works.md

# How It Works Template

Mechanism walkthrough — closer cousin of `crypto-explainer` but more general. Works for non-crypto too (game systems, product features, service flows).

## When to use

User mentions: how does X work, walkthrough, breakdown of X, explain the mechanism, step-by-step guide, behind the scenes — AND wants a visual.

## Canvas

`poster` (see `references/canvases/poster.md`) — process-flow as the centerpiece, supports carry context KPIs and "what's next" callouts.

## Snippets

**Snippets:** `process-flow` (centerpiece, the mechanism), `statistical` (header KPIs).

**Element patterns:** `callout-card` from `references/elements/callout-card.md` (footer "what's next" CTA — was previously called `callout-block`).

## Default style

`aizfographics-style`

## Required elements

- `connectors.md` — step connectors
- `text.md`, `layout.md`, `decorative.md`, `icons.md`
- Optional `data-widgets.md`, `charts.md`

## Section order

1. **Header strip** — subject logo + "HOW IT WORKS" badge
2. **Hero** — "How {X} works" gradient title + short pitch
3. **At a glance** — optional 3-bullet TL;DR
4. **Step-by-step flow** — 4–7 numbered steps, vertical layout preferred for readability
5. **Under the hood** — optional callout explaining one hidden/technical detail
6. **Footer** — source, date

## Content expectations

Required:
- The thing being explained
- 4–7 sequential steps that describe it
- Action verb per step ("Deposit", "Route", "Settle")

Recommended:
- One specific example that runs through the flow
- Numbers attached to specific steps (time, amount, probability)

## Step card pattern

```html
<div class="step">
  <div class="step-num">01</div>
  <div class="step-body">
    <h3 class="card-title">Deposit</h3>
    <p class="body">User locks {asset} in the vault contract. The deposit triggers an event picked up by off-chain indexers.</p>
  </div>
  <div class="step-meta">
    <span class="step-time">~5 sec</span>
  </div>
</div>
```

Use `.step` from `references/elements/connectors.md`, extending with an optional `.step-meta` right column:

```css
.step {
  grid-template-columns: 48px 1fr auto;
}
.step-meta {
  font: 700 11px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--text-muted);
  align-self: start;
  padding-top: 4px;
}
.step-time { color: var(--accent-1); }
```

## "Under the hood" callout

```html
<section class="section under-hood">
  <h2 class="section-title">Under the hood</h2>
  <div class="hood-card">
    <i class="ph-bold ph-gear"></i>
    <div>
      <h3 class="card-title">Why the two-phase commit?</h3>
      <p class="body">Separating the intent from the execution lets us batch orders and reduce gas per transaction by ~40%.</p>
    </div>
  </div>
</section>

<style>
.hood-card {
  padding: 16px;
  background: var(--elevated);
  border-radius: var(--radius-card);
  border: 1px solid color-mix(in srgb, var(--accent-2) 35%, transparent);
  display: grid;
  grid-template-columns: 40px 1fr;
  gap: 16px;
  align-items: start;
}
.hood-card i {
  color: var(--accent-2);
  font-size: 28px;
  margin-top: 2px;
}
</style>
```

## Content rules

- **Verbs, not nouns, for step titles.** "Deposit" beats "Deposit phase".
- **One idea per step.** If a step needs 3 sentences of body, it's actually 2–3 steps.
- **Technical terms explained on first mention** — "MEV (maximal extractable value)", "RPC (remote procedure call)".
- **Max 7 steps.** 8+ feels like instructions, not explanation; switch to a `list` layout.

## Accent pair selection

Default: pair #1 (amber) for finance mechanisms.
Override to pair #6 (green → cyan) for technical/protocol flows.
Override to pair #3 (lime → gold) for yield/farming flows.

## Dimension guidance

Width only; height follows content (SKILL.md §6). Default 1920w.

## File: references/templates/report.md

# Report Template

Periodic snapshot / recap. Weekly, monthly, quarterly, or seasonal summary of numbers + highlights. Visual "State of X" piece.

## When to use

User mentions: weekly report, monthly report, recap, season recap, state of X, quarterly summary, update, digest, year in review.

## Canvas

`bento-box` (see `references/canvases/bento-box.md`) — hero strip with the period + headline KPIs, then bento cards for metric details, highlights, and "up next" callouts. Heavier metrics get wider cards; the highlights list becomes a tall sidebar.

## Snippets

**Snippets:** `statistical` (hero KPIs), `list` (highlights), `timeline` (period trend, optional).

**Element patterns:** chart variants from `references/elements/charts.md` (metric details — mini line/bar/area), `callout-card` from `references/elements/callout-card.md` ("up next" CTA — was previously called `callout-block`).

**Canvas fallback:** for pure metrics-focused reports without narrative, use `dashboard` canvas instead with the same snippets.

## Default style

`aizfographics-style` or `corporate` for investor-facing reports.

## Required elements

- `text.md`, `layout.md`, `decorative.md`, `icons.md`
- `data-widgets.md` — KPI cards everywhere
- `charts.md` — mini line/bar charts for trends
- Optionally `connectors.md` for timeline

## Section order

Arranged as a hero card plus 2–3 rows of metric and highlight cards.

1. **Hero card (full-bleed)** — project logo + report title + period stamp + 4 top KPIs inline with WoW/MoM/QoQ deltas
2. **Metric detail row** — 2–3 medium cards each containing a mini chart (line/bar) + title + 1-line takeaway. Hot metric gets a wide card (`1 / 3`); supporting metrics tile alongside.
3. **Highlights card (tall sidebar)** — `grid-row: N / N+2` listing 3–5 highlights (icon + title + 1-sentence body)
4. **Secondary metric cards** — small cards under the metric detail row for any remaining KPIs
5. **Up next card (medium)** — 2–3 forward-looking bullets
6. **Footer card (full-bleed)** — attribution, methodology link, next report date

## Content expectations

Required:
- Reporting period (e.g., "Week 47, 2026" or "Oct 2026")
- Key metrics with current value and change vs previous period
- At least 3 highlights

Strongly recommended:
- Mini charts showing trend within the period
- "Up next" forward-looking items
- Methodology / data source note

## Period stamp pattern

```html
<div class="period-stamp">
  <span class="period-label">Week 47</span>
  <span class="period-dates">Nov 17 – Nov 23, 2026</span>
</div>

<style>
.period-stamp {
  display: flex; flex-direction: column; gap: 2px;
  text-align: right;
}
.period-label {
  font: 700 16px/1 var(--font-body);
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: var(--accent-1);
}
.period-dates {
  font: 400 11px/1 var(--font-body);
  color: var(--text-muted);
}
</style>
```

## KPI with period-over-period delta

```html
<div class="kpi-card">
  <div class="widget-header">
    <span class="widget-title">Daily active users</span>
  </div>
  <div class="big-number-value">12,840</div>
  <div class="trend trend-up">
    <i class="ph-bold ph-trend-up"></i> +18% WoW
  </div>
</div>
```

"WoW" (week-over-week), "MoM" (month-over-month), "QoQ" (quarter-over-quarter) — pick the correct abbreviation for the period.

## Highlights block pattern

```html
<section class="section">
  <h2 class="section-title">Highlights</h2>
  <ul class="highlight-list">
    <li class="highlight">
      <span class="highlight-icon"><i class="ph-bold ph-rocket-launch"></i></span>
      <div>
        <h4 class="card-title">Mainnet launch completed</h4>
        <p class="body">First 24h: {stat}. {one-sentence context}.</p>
      </div>
    </li>
    <!-- repeat -->
  </ul>
</section>
```

## Content rules

- **Deltas require comparable baselines.** "+18% WoW" means comparing to week 46. State the base period when it's ambiguous.
- **Don't bury bad numbers.** Report reliability depends on showing declines honestly. Use `trend-down` with the negative semantic color.
- **Period-over-period ONLY when applicable.** Launch-week reports have no baseline — drop the delta, just show absolutes.
- **Highlights are 1-sentence bodies.** If a highlight needs a paragraph, it's its own blog post.

## Accent pair selection

Default: match project's brand palette.
Fallback to pair #1 (amber) for financial-heavy reports, pair #6 (green → cyan) for protocol/tech reports.

## Dimension guidance

Bento reports are landscape-first.

- Default: **1920w wide**, content-driven height — works for weekly, monthly, and quarterly recaps.
- Highlights-rich reports (10+ items): keep 1920w; add a second highlights card or extract highlights as a standalone via §8.5.
- Compact weekly digest only on explicit request: 1080w (collapses bento to 2 columns).

## File: references/viewer-features.md

# Viewer Features

Interactive touches that stay in the delivered HTML: hover tooltips, animated counters, scroll reveals, expandable sections. The PNG exporter freezes all of them in their final state.

**Do not write the CSS or JS by hand.** It lives in `assets/viewer-features.html` and is inserted by `scripts/inject.py` (see `references/creator-tools.md`). Your job is only the markup below.

## 1. Animated counters

Add `data-counter-to` to any element whose text is a number. The text content is the final value, written exactly as it should read. Prefix, suffix, separators and decimals are preserved.

```html
<div class="big-number-value" data-counter-to>$28.4B</div>
<div class="kpi-value" data-counter-to>1,000,000,000</div>
<div class="kpi-value" data-counter-to>340%</div>
```

Use on every KPI. Skip for ranges ("3-6 mo") and for text that is not one number.

## 2. Scroll reveals

Automatic. Every `.section` and `.bento-card` fades in as it enters the viewport. Nothing to add. Content stays visible if scripting is blocked.

## 3. Hover tooltips

For chart segments, an SVG `<title>` is enough:

```html
<g class="chart-segment">
  <circle cx="100" cy="100" r="80" />
  <title>Community: 40%, 400M tokens</title>
</g>
```

For KPI cards and timeline nodes, add `data-tip` and a `.tooltip` child:

```html
<div class="kpi-card" data-tip>
  ...
  <span class="tooltip">Source, method, exact value.</span>
</div>
```

Tooltips only on charts and KPIs. They are never visible in the PNG.

## 4. Expandable sections

For dense cheatsheets and long reports:

```html
<section class="section expandable" data-expanded="true">
  <div class="section-header">
    <h2 class="section-title">Allocation detail</h2>
    <span class="expand-indicator"><i class="ph-bold ph-caret-down"></i></span>
  </div>
  <div class="section-body">
    <!-- content -->
  </div>
</section>
```

The click handler is provided. The exporter opens every expandable before capture.

## 5. Dark / light toggle (only when asked)

Not injected by default. Add it by hand when the user asks for both modes and the style defines a light variant:

```html
<button class="theme-toggle" onclick="
  const r = document.documentElement;
  r.dataset.theme = r.dataset.theme === 'light' ? 'dark' : 'light';
"><i class="ph-bold ph-sun"></i></button>
```

Define the light tokens under `:root[data-theme="light"]` from the style file. Never offer it for theme-locked styles (cyberpunk, chalkboard, retro, terminal, standard-reserve). The exporter hides the button and captures whichever theme is set at load.

## Which features per template

| Template | Counters | Tooltips | Expandables |
|---|---|---|---|
| allocation-breakdown | KPIs | chart | no |
| ecosystem-overview | stats | no | optional, by category |
| cheatsheet | no | no | sections |
| report | KPIs | charts | no |
| distribution-guide | no | no | no |
| game-overview, game-mechanics | stats | no | no |
| All others | KPIs | no | no |

