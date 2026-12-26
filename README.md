# visual-studio

One skill for visual deliverables: article and X covers, inline editorial illustrations, infographics, data charts, Excalidraw diagrams, social and Xiaohongshu cards, posters, and AI image generation.

It routes each request to one of 13 bundled modules, follows that module's own playbook, and checks the result before delivery.

## Bundled modules

Guizang (3):

- `guizang-material-illustration` — material-style labeled explanatory illustrations and chart beautification
- `guizang-social-card-skill` — social card sets, Xiaohongshu 3:4 cards, WeChat cover pairs, Live Photo cards
- `document-illustrator` — document themes turned into matching illustrations

Baoyu (4):

- `baoyu-cover-image` — article covers from type, palette, rendering, text, and mood
- `baoyu-article-illustrator` — where an article needs images, and a consistent illustration set
- `baoyu-infographic` — infographics from 21 layouts and 22 visual styles
- `baoyu-image-gen` — multi-provider image generation backend

Also included (6):

- `canvas-design` — museum or magazine-grade posters and covers in PNG/PDF
- `tufte` — Edward Tufte data charts, dashboards, and quantitative graphics
- `excalidraw-diagram` — editable hand-drawn architecture, workflow, and causal diagrams
- `aiz-infographic` — HTML-to-PNG infographics, including dark tech themes
- `huashu-xhs-image` — Xiaohongshu images, with 2–3 direction proposals first
- `ian-xiaohei-illustrations` — Chinese hand-drawn "xiaohei" concept illustrations

## Core rules

1. **Content-driven style selection.** When no style is named, choose the module and visual style from the content: topic, tone, data density, language, and platform. Do not reuse one favorite style for every piece.
2. **Batch diversity.** When illustrating several articles in one batch, give each article a distinct module, palette, and visual style, unless the user explicitly asks for one shared style. Keep images consistent within a single article, and say which module and style were used for each article.

## Directory layout

```
SKILL.md                          routing, path rules, workflow, and the two core rules
README.md                         this file
references/<slug>/playbook.md     the module's original SKILL.md
references/<slug>/docs.md         the module's other docs, merged, with a table of contents
scripts/<slug>/                   scripts for that module
assets/<slug>/                    templates and other text assets for that module
```

The 13 `<slug>` folders are the module names listed above.

`scripts/baoyu-image-gen/` is stored here as plain source files (`main.ts`, `build-batch.ts`, `codex-imagegen/`, `providers/`, and tests), so they can be read and run directly, for example `bun scripts/baoyu-image-gen/main.ts`. `SKILL.md` still describes the local packed copy as `scripts/baoyu-image-gen/bundle.tar.gz`; in this repository, use the unpacked files in that folder instead.

## Files not in this repository

Three binary files from the local skill bundle are not published here. The GitHub file API used for this upload accepts text, and these files are archives or a PDF:

- `assets/canvas-design/canvas-fonts.tar.gz` — canvas-design fonts (about 2.6 MB). Get the fonts from upstream: [anthropics/skills canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design).
- `assets/guizang-social-card-skill/screenshot-backgrounds.tar.gz` — 9 WebP screenshot backgrounds (about 1.8 MB). Upstream: [op7418/guizang-social-card-skill](https://github.com/op7418/guizang-social-card-skill). `render.mjs` expects them unpacked at `assets/guizang-social-card-skill/screenshot-backgrounds/`.
- `assets/tufte/cheatsheet.pdf` — Tufte cheatsheet PDF (about 44 KB). The HTML version is included as `assets/tufte/cheatsheet.html`. Upstream: [aref-vc/tufte-claude-skill](https://github.com/aref-vc/tufte-claude-skill).

## Installation

Clone this repository into your skills directory as `visual-studio`:

```bash
git clone https://github.com/butterdragonier/visual-studio.git visual-studio
```

Place that folder where your agent loads skills, so `SKILL.md` sits at `visual-studio/SKILL.md`.

## Usage

Ask for a cover, illustration, infographic, chart, diagram, card set, or poster. The skill classifies the deliverable, picks a module, reads `references/<slug>/playbook.md`, generates the image, and inspects it before handing the files back.

If you name a style, that style is used. If you do not, the skill chooses one from the content. For a batch of articles, each article gets its own style unless you ask for the same style throughout.
