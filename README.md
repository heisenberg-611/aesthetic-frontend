<div align="center">

# aesthetic-frontend

**Stop shipping purple gradients and Inter.**  
An open-source AI frontend skill with **32 distinct design systems**, **11 live tuning dials**, an **interactive visual style picker**, and a **deterministic anti-AI-slop linter**.

[![Live Picker](https://img.shields.io/badge/live_picker-gallery.html-e0007a?style=for-the-badge)](https://htmlpreview.github.io/?https://github.com/heisenberg-611/aesthetic-frontend/blob/main/skills/aesthetic-frontend/assets/gallery.html)
[![Skills.sh](https://img.shields.io/badge/skills.sh-compatible-111111?style=for-the-badge)](https://skills.sh)
[![Styles](https://img.shields.io/badge/styles-32_curated-d40000?style=for-the-badge)](#-32-styles-across-7-families)
[![Zero Deps](https://img.shields.io/badge/dependencies-zero-0f6b5c?style=for-the-badge)](#-automated-anti-slop-linter)
[![License: MIT](https://img.shields.io/badge/license-MIT-1d3fbb?style=for-the-badge)](./LICENSE)

```bash
npx skills add heisenberg-611/aesthetic-frontend
```

Works with **Claude Code**, **Cursor**, **Codex**, **Antigravity**, **Gemini CLI**, **Windsurf**, and any [Agent Skills](https://agentskills.io) compatible coding agent.

<br />

<a href="https://htmlpreview.github.io/?https://github.com/heisenberg-611/aesthetic-frontend/blob/main/skills/aesthetic-frontend/assets/gallery.html">
  <img src="./assets/styles-preview.png" alt="Same UI prompt rendered across all 25 aesthetic-frontend styles" width="100%" />
</a>

*One prompt ("Borrow a drill for Saturday") across 25 core styles — open [`gallery.html`](https://htmlpreview.github.io/?https://github.com/heisenberg-611/aesthetic-frontend/blob/main/skills/aesthetic-frontend/assets/gallery.html) to browse all 32 styles across 7 families.*

</div>

---

## Why This Exists

Ask an AI agent to "make a clean modern UI" and you already know what comes back: `Inter`, purple-to-indigo gradients, three identical `rounded-2xl` cards, glowing blobs, and copy full of *"unlock"* and *"seamless"*.

`aesthetic-frontend` replaces vague aesthetic prompting with **tokens, layout grammar, subject-native signature elements, and automated lint checks**:

| Default AI Output | With `aesthetic-frontend` |
| :--- | :--- |
| Same Inter + purple gradient look for every domain | **32 domain-matched styles** across 7 visual families |
| Generic hero + 3 identical icon cards | **Swap-tested brief** + 1 signature element from the subject's world |
| Loads massive style guides into every turn | **Progressive disclosure**: reads only `style-index.md` + 1 chosen style file |
| No control over spacing, drama, or motion | **11 precision dials**: `density`, `boldness`, `motion`, `theme`, `corners`, `mix` |
| "Trust me, contrast looks fine" | **`slop_check.py`**: checks WCAG token contrast + 17 AI-slop tells |
| Visual direction drifts across prompts | Saves & updates **`DESIGN.md`** so follow-up screens match |

---

## Quick Start

### 1. Install the Skill

**Universal (recommended — via [skills.sh](https://skills.sh)):**
```bash
npx skills add heisenberg-611/aesthetic-frontend
```

**Claude Code Plugin Marketplace:**
```text
/plugin marketplace add heisenberg-611/aesthetic-frontend
/plugin install aesthetic-frontend@aesthetic-frontend
```

**Manual install (any agent):**
```bash
# Claude Code
git clone https://github.com/heisenberg-611/aesthetic-frontend.git /tmp/af && cp -r /tmp/af/skills/aesthetic-frontend ~/.claude/skills/

# Antigravity / Agents standard (project or global)
git clone https://github.com/heisenberg-611/aesthetic-frontend.git /tmp/af && cp -r /tmp/af/skills/aesthetic-frontend ~/.agents/skills/

# Cursor
git clone https://github.com/heisenberg-611/aesthetic-frontend.git /tmp/af && cp -r /tmp/af/skills/aesthetic-frontend .cursor/skills/
```

### 2. Pick a Style Visually (Optional)

Open [`gallery.html`](https://htmlpreview.github.io/?https://github.com/heisenberg-611/aesthetic-frontend/blob/main/skills/aesthetic-frontend/assets/gallery.html) (live GitHub HTML preview) or [`skills/aesthetic-frontend/assets/gallery.html`](./skills/aesthetic-frontend/assets/gallery.html) locally in your browser, dial in **Family**, **Density**, **Boldness**, **Motion**, **Theme**, **Corners**, and **Own accent**, then click **Copy**.

Paste the generated line straight into your prompt:

```text
Use aesthetic-frontend: style=riso density=2 boldness=4 motion=1 theme=light
Build a landing page for my neighborhood film club.
```

Or just describe what you're building in plain English — the skill picks 3 fitting styles from different families, or chooses directly if you tell it *"you decide"*.

---

## 32 Styles Across 7 Families

Every style is a compact token + layout spec in [`references/styles/`](./skills/aesthetic-frontend/references/styles) with exact CSS variables, curated Google Fonts, signature CSS, what to avoid, and its specific slop trap.

<details open>
<summary><strong>Browse all 32 styles</strong></summary>

| Family | ID | Style | Best For |
| :--- | :--- | :--- | :--- |
| **Clean** | `swiss` | [Swiss Grid](./skills/aesthetic-frontend/references/styles/swiss.md) | Institutions, events, portfolios |
| | `quiet` | [Quiet Minimal](./skills/aesthetic-frontend/references/styles/quiet.md) | Tools, SaaS, settings screens |
| | `ma` | [Ma (Negative Space)](./skills/aesthetic-frontend/references/styles/ma.md) | Craft brands, personal sites, meditation |
| | `gallery` | [Museum Wall](./skills/aesthetic-frontend/references/styles/gallery.md) | Art, photography, architecture portfolios |
| **Print** | `editorial` | [Magazine Spread](./skills/aesthetic-frontend/references/styles/editorial.md) | Blogs, journalism, studios |
| | `riso` | [Risograph Print](./skills/aesthetic-frontend/references/styles/riso.md) | Events, student projects, music |
| | `zine` | [Cut and Paste Zine](./skills/aesthetic-frontend/references/styles/zine.md) | Subcultures, clubs, creative communities |
| | `stationery` | [Stationery Desk](./skills/aesthetic-frontend/references/styles/stationery.md) | Journals, booking, writing apps |
| **Bold** | `brutalist` | [Neo-Brutalist](./skills/aesthetic-frontend/references/styles/brutalist.md) | Launches, creative tools |
| | `bauhaus` | [Bauhaus Geometry](./skills/aesthetic-frontend/references/styles/bauhaus.md) | Education, design events, galleries |
| | `memphis` | [Memphis 80s](./skills/aesthetic-frontend/references/styles/memphis.md) | Kids, festivals, lifestyle brands |
| | `wayfinding` | [Transit Wayfinding](./skills/aesthetic-frontend/references/styles/wayfinding.md) | Directories, travel, multi-step flows |
| **Technical** | `terminal` | [Plain Terminal](./skills/aesthetic-frontend/references/styles/terminal.md) | Developer tools, CLIs, docs |
| | `blueprint` | [Blueprint](./skills/aesthetic-frontend/references/styles/blueprint.md) | Engineering, hardware, architecture |
| | `instrument` | [Instrument Panel](./skills/aesthetic-frontend/references/styles/instrument.md) | IoT, audio, monitoring |
| | `desk` | [Trading Desk](./skills/aesthetic-frontend/references/styles/desk.md) | Admin, finance, analytics |
| **Nostalgic** | `desktop90` | [90s Desktop](./skills/aesthetic-frontend/references/styles/desktop90.md) | Portfolios, games, fun side projects |
| | `y2k` | [Y2K Chrome](./skills/aesthetic-frontend/references/styles/y2k.md) | Music, fashion drops, events |
| | `deco` | [Art Deco](./skills/aesthetic-frontend/references/styles/deco.md) | Hotels, events, premium food |
| | `midcentury` | [Mid-Century](./skills/aesthetic-frontend/references/styles/midcentury.md) | Furniture, food, community |
| | `arcade` | [Arcade CRT](./skills/aesthetic-frontend/references/styles/arcade.md) | Indie games, demos, retro dev tools |
| | `cassette` | [Hi-Fi Cassette](./skills/aesthetic-frontend/references/styles/cassette.md) | Audio apps, playlists, podcasts |
| | `web1` | [Early Web](./skills/aesthetic-frontend/references/styles/web1.md) | Personal sites, wikis, directories |
| **Professional** | `executive` | [Executive Slate](./skills/aesthetic-frontend/references/styles/executive.md) | Consulting, enterprise B2B, reports |
| | `docs` | [Technical Docs](./skills/aesthetic-frontend/references/styles/docs.md) | Developer platforms, APIs, SDKs |
| | `fintech` | [Private Ledger](./skills/aesthetic-frontend/references/styles/fintech.md) | Finance, wealth, legal, compliance |
| | `workspace` | [Precision Workspace](./skills/aesthetic-frontend/references/styles/workspace.md) | B2B SaaS, CRMs, client portals |
| **Atmospheric** | `glass` | [Glass](./skills/aesthetic-frontend/references/styles/glass.md) | Media players, showcases |
| | `cinematic` | [Cinematic](./skills/aesthetic-frontend/references/styles/cinematic.md) | Video & photo portfolios, trailers |
| | `botanical` | [Botanical](./skills/aesthetic-frontend/references/styles/botanical.md) | Wellness, gardens, sustainable goods |
| | `atelier` | [Atelier Luxury](./skills/aesthetic-frontend/references/styles/atelier.md) | Fashion, jewelry, fine services |
| | `playful` | [Soft Playful](./skills/aesthetic-frontend/references/styles/playful.md) | Habit, learning, consumer apps |

</details>

Want to match an existing screenshot, URL, or stylesheet? [`references/custom.md`](./skills/aesthetic-frontend/references/custom.md) extracts its visual grammar into reusable tokens without copying content.

---

## Precision Controls & Modes

Pass any parameter explicitly or describe it in plain language ([`references/controls.md`](./skills/aesthetic-frontend/references/controls.md)):

| Control | Options *(default)* | What It Governs |
| :--- | :--- | :--- |
| `style` | Any ID from the 32 styles | Palette, typography, corners, borders, layout grammar |
| `mix` | `base+accent` (e.g. `swiss+riso`) | Base sets color/type/layout; secondary lends one trait |
| `density` | `1` airy — `5` packed *(3)* | Body size (`18px`→`14px`), section gaps (`128px`→`24px`), row heights |
| `boldness` | `1` calm — `5` dramatic *(3)* | Type scale (`1.2`→`1.6`) and layout asymmetry |
| `motion` | `0` none — `3` showcase *(1)* | Action feedback, page-load reveal, or scroll/cursor motion |
| `theme` | `native`, `light`, `dark`, `both` *(native)* | Derives opposite theme by hue-preserving lightness swap |
| `corners` | `style`, `sharp`, `soft`, `round` *(style)* | `0px`, `8px`, `20px`, or the style's native radius |
| `accent` | `#hex` *(style's own)* | Overrides `--accent` and auto-picks `--on-accent` contrast |
| `fonts` | `"Display/Body"` *(style's own)* | Custom display & body pairing |
| `mode` | `build`, `restyle`, `audit`, `variants` *(build)* | Build new, reskin existing, lint-only audit, or 3 distinct directions |
| `plan` | `ask`, `go` *(go)* | Pause for plan approval before writing code |

---

## Automated Anti-Slop Linter

Every build finishes by running [`slop_check.py`](./skills/aesthetic-frontend/scripts/slop_check.py) — zero third-party Python packages required:

```bash
python3 skills/aesthetic-frontend/scripts/slop_check.py path/to/your/app
```

What it catches deterministically across `.html`, `.css`, `.scss`, `.js`, `.jsx`, `.ts`, `.tsx`, `.vue`, `.svelte`, `.astro`:

- **WCAG Contrast Checks**: verifies hex token pairs in `:root` / `[data-theme]` / `.dark` (`--text` & `--muted` on `--bg` & `--surface` >= `4.5:1`, `--on-accent` on `--accent` >= `4.5:1`, `--control-border` >= `3:1`)
- **AI-Slop Visuals**: unmotivated `Inter`/`Roboto`/`Poppins`, purple-to-blue gradients, `background-clip: text` gradient headlines, `rounded-xl`/`2xl`/`3xl` card overuse, excessive `backdrop-blur`, `transition: all`, emoji icons
- **AI-Slop Copy & Chrome**: buzzwords (`unlock`, `seamless`, `supercharge`, `elevate your`, `empower`, `effortless`, `revolutionize`), fake social proof (`99.9%`, `10k+`), placeholder names (`Acme`, `John Doe`), `01`/`02`/`03` on non-sequences, middle-dot meta strings
- **Accessibility Floor**: missing `img[alt]`, removed focus outlines with no `:focus-visible` replacement

Need an intentional exception for a specific aesthetic (like `gradient` in `glass` or `caps` in `zine`)? Pass `--allow rule,rule`.

---

## How the Agent Workflow Runs

1. **Read controls** — request overrides `DESIGN.md`, which overrides the style file.
2. **Choose mode** — `build`, `restyle` (keep logic/routes/copy), `audit` (zero edits), or `variants` (3 different layouts + type systems).
3. **3-line brief + signature element** — subject, audience, single screen job, plus one concrete element borrowed from the subject's real world.
4. **Pick style** — loads only `style-index.md` and the single chosen `styles/<id>.md` to keep context lean.
5. **Plan & swap test** — if swapping the product name still fits the layout, revise the plan.
6. **Build with CSS tokens** — defines CSS variables first; includes hover, focus, disabled, loading, empty, and error states.
7. **Verify** — runs `slop_check.py` plus responsive checks at `360px` and `1280px` (`prefers-reduced-motion` respected).
8. **Hand over `DESIGN.md`** — records the style, controls, tokens, and signature element for future sessions.

---

## Repository Structure

```text
.
├── .claude-plugin/
│   ├── plugin.json             # Claude Code plugin manifest
│   └── marketplace.json        # Claude Code marketplace index
├── assets/
│   └── styles-preview.png      # 25-style visual preview grid
├── skills/
│   └── aesthetic-frontend/
│       ├── SKILL.md            # Agent entry point & 8-step workflow
│       ├── assets/
│       │   └── gallery.html    # Interactive style picker & prompt builder
│       ├── references/
│       │   ├── style-index.md  # 32 styles across 7 families
│       │   ├── controls.md     # 11 control specs & density/boldness scales
│       │   ├── anti-slop.md    # Design & copy anti-patterns
│       │   ├── custom.md       # Extract tokens from screenshots/URLs/CSS
│       │   └── styles/*.md     # 32 self-contained style specifications
│       └── scripts/
│           └── slop_check.py   # Zero-dependency anti-slop & contrast linter
├── CONTRIBUTING.md             # Guide for adding new styles & lint rules
└── LICENSE                     # MIT
```

---

## Contributing

New styles and sharper `slop_check.py` heuristics are welcome — see [CONTRIBUTING.md](./CONTRIBUTING.md) for the 4-step checklist to add a style to the index and `gallery.html`.

---

## Star History

<a href="https://www.star-history.com/#heisenberg-611/aesthetic-frontend&Date">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=heisenberg-611/aesthetic-frontend&type=Date&theme=dark" />
   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=heisenberg-611/aesthetic-frontend&type=Date" />
   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=heisenberg-611/aesthetic-frontend&type=Date" />
 </picture>
</a>

---

<div align="center">

If `aesthetic-frontend` saved your app from another purple-gradient hero, **consider giving it a star**.

</div>
