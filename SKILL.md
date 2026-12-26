---
name: visual-studio
description: Use for any visual deliverable: article and X covers, inline editorial illustrations, infographics, data charts, Excalidraw diagrams, social and Xiaohongshu cards, posters, and AI image generation, routing across 13 bundled visual modules with content-driven style selection and batch diversity.
---
# Visual Studio

One entry point for 13 bundled visual modules: article covers, inline editorial illustrations, infographics, data charts, Excalidraw diagrams, social and Xiaohongshu cards, posters, and image generation. Act as the visual director: classify the deliverable, route it to the right module, follow that module's own playbook, generate, then inspect the result before delivery.

All paths below are relative to this skill's folder (the folder that holds `references/`, `scripts/`, and `assets/`).

## Path rule for bundled modules

Each module was originally a standalone skill folder. Inside this bundle its files are split by type, so paths written inside a module's playbook are relative to that module's original root. Translate them like this:

| Path as written in a module playbook | Location in this bundle |
|---|---|
| `SKILL.md` | `references/<slug>/playbook.md` |
| `references/...` | Inside `references/<slug>/docs.md`, in the section headed `## File: references/...` |
| Other docs at the module root (`README.md`, `PRODUCT.md`, `styles/...`, `presets/...`, `prompts/...`, `LICENSE`) | Inside `references/<slug>/docs.md`, in the section headed `## File: <that path>` |
| `scripts/...` | `scripts/<slug>/...`. For `baoyu-image-gen`, the scripts are packed: unpack `scripts/baoyu-image-gen/bundle.tar.gz` first (see below) |
| `assets/...` | `assets/<slug>/...` |
| `assets/screenshot-backgrounds/...` (guizang-social-card-skill) | Packed in `assets/guizang-social-card-skill/screenshot-backgrounds.tar.gz`; unpack before rendering |
| `canvas-fonts/...` (canvas-design) | Packed in `assets/canvas-design/canvas-fonts.tar.gz`; unpack before use |
| `{baseDir}` or "skill root" (baoyu modules) | scripts: `scripts/<slug>/`; docs: `references/<slug>/docs.md` |

Each `references/<slug>/docs.md` starts with a table of contents listing every `## File:` section, so a path named in a playbook can be found by searching `docs.md` for `## File: ` followed by that path. The section runs until the next `## File: ` heading.

Scripts adjusted for this bundle: `scripts/aiz-infographic/inject.py` reads `assets/aiz-infographic/`; `scripts/guizang-social-card-skill/render.mjs` reads `assets/guizang-social-card-skill/screenshot-backgrounds/` (unpack the archive there first); `scripts/document-illustrator/generate_illustrations.py` reads the three style files from `references/document-illustrator/docs.md` (sections `## File: styles/gradient-glass.md`, `## File: styles/ticket.md`, `## File: styles/vector-illustration.md`) when `references/document-illustrator/styles/` is absent. `scripts/document-illustrator/generate_single_image.py` takes a style file path with `--style-file`: copy the wanted `## File: styles/...` section out of `docs.md` into a temporary `.md` file and pass that. Always write generated work to a separate task or output folder, never into this skill's folder. Unpack the font and baoyu-image-gen archives into a working folder outside the skill; the screenshot backgrounds are the exception, because `render.mjs` looks for them inside the skill (see below).

### Packed archives

Three folders are stored as `.tar.gz` to keep the skill small. Unpack them before using them:

- canvas-design fonts (81 files): `mkdir -p /tmp/visual-studio/canvas-design && tar -xzf <skill>/assets/canvas-design/canvas-fonts.tar.gz -C /tmp/visual-studio/canvas-design` gives `/tmp/visual-studio/canvas-design/canvas-fonts/`.
- guizang-social-card-skill screenshot backgrounds (9 WebP files): `tar -xzf <skill>/assets/guizang-social-card-skill/screenshot-backgrounds.tar.gz -C <skill>/assets/guizang-social-card-skill` restores `assets/guizang-social-card-skill/screenshot-backgrounds/`, which `render.mjs` expects. The templates refer to them as `../assets/screenshot-backgrounds/...`; `render.mjs` rewrites that path at render time.
- baoyu-image-gen scripts (36 files): `mkdir -p /tmp/visual-studio/baoyu-image-gen && tar -xzf <skill>/scripts/baoyu-image-gen/bundle.tar.gz -C /tmp/visual-studio/baoyu-image-gen`, then run `bun /tmp/visual-studio/baoyu-image-gen/main.ts ...`.

Replace `<skill>` with this skill's folder.

## Scenario and style routing

| Deliverable | Primary module | Alternatives / combine with |
|---|---|---|
| X Article cover (5:2), blog or article cover | `baoyu-cover-image` | `canvas-design` (museum/poster-grade, exact canvas size), `guizang-material-illustration` (material/editorial look) |
| Inline illustrations for an article | `baoyu-article-illustrator` (plans where images go, type x style x palette) | `document-illustrator` (summarizes a document into themed illustrations), `guizang-material-illustration` (labeled explanatory material style), `ian-xiaohei-illustrations` (Chinese hand-drawn "xiaohei" concept art) |
| Material-style explanatory or labeled illustration, chart beautify | `guizang-material-illustration` | `baoyu-article-illustrator` |
| Infographic, visual summary, dense explainer | `baoyu-infographic` (21 layouts x 22 styles, AI image) | `aiz-infographic` (HTML to PNG, exact text) |
| Dark-mode tech infographic, cheatsheet, tokenomics or ecosystem poster | `aiz-infographic` | `baoyu-infographic` |
| Hardcore data chart, dashboard, KPI tile, sparkline, time series | `tufte` | `guizang-material-illustration` chart-beautify for an illustrated look |
| System architecture, workflow, causal flowchart, editable diagram | `excalidraw-diagram` | `aiz-infographic` flowchart/swimlane snippets |
| Social card sets, Xiaohongshu/Rednote cards, WeChat cover pairs, Live Photo cards | `guizang-social-card-skill` | `huashu-xhs-image` (Xiaohongshu, proposes 2-3 directions first) |
| Poster, art print, static design piece, PDF | `canvas-design` | `aiz-infographic` poster canvas |
| Image generation backend (text-to-image, reference images, batches) | `baoyu-image-gen` | Built-in image generation tool when no provider key or CLI is configured |

Routing rules:
- If the user names a style or module, use it.
- **Autonomous content-driven style selection:** When the user does not specify a style, choose the most fitting module and visual style yourself based on the content's topic, tone, data density, language, and platform (for example: data-heavy analysis -> `tufte` or `aiz-infographic`; system/workflow breakdowns -> `excalidraw-diagram`; editorial/conceptual essays -> `guizang-material-illustration`, `baoyu-article-illustrator`, or `ian-xiaohei-illustrations`; minimalist magazine covers/posters -> `canvas-design` or `baoyu-cover-image`). Do not default to one favorite style across different pieces, and do not stall asking the user to choose unless they explicitly asked for direction proposals first.
- **Batch style diversity (mandatory for multi-article batches):** When generating illustrations for multiple articles in a batch, assign a **distinct visual style/module to each article** so every article in the batch has its own visual identity, **unless the user explicitly states that all articles in the batch should share the same style**. Keep images cohesive *within* each individual article, while deliberately varying the style, module, palette, and rendering across different articles in the batch (and state which module/style was picked for each article).
- If the image must carry exact numbers, tables, or long text, prefer an HTML/SVG/code module (`tufte`, `aiz-infographic`, `guizang-social-card-skill`, `excalidraw-diagram`, `canvas-design`) over AI image generation, which can misspell or distort text.
- If the user wants a proposal before production, `huashu-xhs-image` requires 2-3 direction proposals and waits for a choice; offer the same when the style is unspecified and the stakes are high.
- Combine a structure module with a visual-system module when useful, for example `baoyu-article-illustrator` to decide positions and content, then `guizang-material-illustration` for the shared visual style. Use one module's rules for layout and the other's for look; do not mix conflicting rules silently.

## Choosing between close modules

| Question | Prefer |
|---|---|
| Cover with a designed title, palette, and mood, generated as an image | `baoyu-cover-image` |
| Cover or poster where typography and composition must be exact, or PDF output | `canvas-design` |
| Cover in a tactile material / editorial illustration style | `guizang-material-illustration` |
| Several inline images that must share one style across an article | `baoyu-article-illustrator`, or `guizang-material-illustration` for labeled explainers |
| Chinese article that wants a quirky hand-drawn voice | `ian-xiaohei-illustrations` |
| Infographic whose text is short and illustrative | `baoyu-infographic` |
| Infographic with many exact labels, tables, or a dark tech look | `aiz-infographic` |
| Chart where data accuracy and honest scales matter | `tufte` |
| Diagram the user may want to edit later | `excalidraw-diagram` (deliver the `.excalidraw` file plus a PNG preview) |
| Card set with a fixed platform layout (Xiaohongshu, WeChat) | `guizang-social-card-skill` |
| Xiaohongshu image where the user wants to pick a direction first | `huashu-xhs-image` |

## Platform sizes worth confirming

- X Article cover: 5:2 (for example 2500x1000). Keep the title inside a safe central area, because feeds may crop the edges.
- Xiaohongshu / Rednote card: 3:4, 1080x1440 (`huashu-xhs-image`, `guizang-social-card-skill`).
- WeChat official account cover pair: 21:9 plus 1:1 (`guizang-social-card-skill`, see its platform-specs reference).
- Inline article illustration: follow the article's width; 16:9 is the common default unless the user says otherwise.
- If the user gives a size or ratio, that overrides these defaults.

## Standard workflow

1. **Classify and route.** Identify the deliverable (cover, inline illustration, infographic, chart, diagram, card set, poster), the platform and aspect ratio, the language, and whether text or numbers must be exact. Pick one primary module from the routing table, or a structure + visual-system pair.
2. **Read the module's playbook.** Open `references/<slug>/playbook.md` and, in `references/<slug>/docs.md`, the `## File:` sections it tells you to read before generating. Follow its workflow, confirmation steps, prompt templates, and QA checklist. Translate paths with the table above.
3. **Generate with the right backend.**
   - AI image generation: `baoyu-image-gen` (unpack `scripts/baoyu-image-gen/bundle.tar.gz`, then `bun main.ts ...`; see its playbook for providers and keys) or the built-in image generation tool as fallback.
   - HTML to PNG: `scripts/guizang-social-card-skill/render.mjs`, `scripts/aiz-infographic/export.py`, or a headless browser screenshot; `scripts/aiz-infographic/inject.py` inserts viewer/creator blocks and `scripts/aiz-infographic/check.py` audits layout.
   - SVG / HTML charts: `tufte` presets.
   - Excalidraw JSON: write the `.excalidraw` file, then render with `scripts/excalidraw-diagram/render_excalidraw.py` and loop until it looks right.
   - PDF / PNG art: `canvas-design`, using fonts unpacked from `assets/canvas-design/canvas-fonts.tar.gz`.
   - If a script's dependency is missing (Playwright, bun, a provider API key), use the built-in image generation or another available renderer rather than skipping inspection.
4. **Inspect visually.** Open every output image and check: text is legible and spelled correctly; numbers, labels, and sources match the input exactly; nothing is cropped at the edges and margins are even; the aspect ratio and pixel size match the request (for example 5:2 for X Article covers, 3:4 at 1080x1440 for Xiaohongshu cards); the style is consistent across a set; no overlaps, overflow, or placeholder text. Fix and re-render until all checks pass, then deliver the files with a short note on which module and style were used.

## Module index

Every module has `references/<slug>/playbook.md` (its original SKILL.md) and `references/<slug>/docs.md` (all of its other docs, merged, with a table of contents).

### guizang-material-illustration
Material-style labeled explanatory illustrations, concept breakdowns, and chart beautification.
- Playbook: `references/guizang-material-illustration/playbook.md`
- Docs: `references/guizang-material-illustration/docs.md` (sections `references/visual-style.md`, `references/use-cases-and-routing.md`, `references/prompt-patterns.md`, `references/chart-beautify.md`, `references/reference-gathering.md`, `references/qa-checklist.md`, `README.md`, `PRODUCT.md`, `HANDOFF.md`)
- Assets: `assets/guizang-material-illustration/prompt-template.md`

### guizang-social-card-skill
Guizang-style social card sets, Xiaohongshu 3:4 cards, WeChat cover pairs, Live Photo cards.
- Playbook: `references/guizang-social-card-skill/playbook.md`
- Docs: `references/guizang-social-card-skill/docs.md` (sections `references/style-system.md`, `references/layout-recipes.md`, `references/theme-presets.md`, `references/components.md`, `references/platform-specs.md`, `references/production-workflow.md`, `references/qa-checklist.md`, `references/screenshot-treatment.md`, `references/live-photo-production.md`, and the other references, README files, `AGENT.md`, `PRODUCT.md`, `HANDOFF.md`, `LICENSE`)
- Scripts: `scripts/guizang-social-card-skill/` (render.mjs, validate-social-deck.mjs, gz-fonts.mjs, gz-theme.mjs, Live Photo helpers, package.json)
- Assets: `assets/guizang-social-card-skill/` (template-editorial-card.html, template-swiss-card.html, magazine-bg-webgl.js, screenshot-backgrounds.tar.gz; unpack the archive to restore screenshot-backgrounds/)

### document-illustrator
Analyzes a document, summarizes its themes, and generates matching illustrations and an optional cover.
- Playbook: `references/document-illustrator/playbook.md`
- Docs: `references/document-illustrator/docs.md` (sections `styles/gradient-glass.md`, `styles/ticket.md`, `styles/vector-illustration.md`, `README.md`, `examples/README.md`, `LICENSE`)
- Scripts: `scripts/document-illustrator/generate_illustrations.py`, `scripts/document-illustrator/generate_single_image.py` (need GEMINI_API_KEY; otherwise use the built-in image generation tool with the same style prompts)

### baoyu-cover-image
Article covers built from five dimensions (type, palette, rendering, text, mood).
- Playbook: `references/baoyu-cover-image/playbook.md`
- Docs: `references/baoyu-cover-image/docs.md` (sections under `references/`: workflow/, dimensions/, palettes/, renderings/, config/, style-presets, types, visual-elements, base-prompt)

### baoyu-article-illustrator
Finds where an article needs visuals and generates a consistent illustration set (type x style x palette).
- Playbook: `references/baoyu-article-illustrator/playbook.md`
- Docs: `references/baoyu-article-illustrator/docs.md` (sections under `references/`: workflow, prompt-construction, styles/, palettes/, style-presets, usage, config/; plus `prompts/system.md`)

### baoyu-infographic
Infographics from 21 layouts and 22 visual styles.
- Playbook: `references/baoyu-infographic/playbook.md`
- Docs: `references/baoyu-infographic/docs.md` (sections under `references/`: layouts/, styles/, analysis-framework, structured-content-template, base-prompt, config/)

### baoyu-image-gen
Multi-provider AI image generation backend: text-to-image, reference images, aspect ratios, batch runs.
- Playbook: `references/baoyu-image-gen/playbook.md`
- Docs: `references/baoyu-image-gen/docs.md` (sections under `references/`: providers/, config/, usage-examples, codex fallback notes)
- Scripts: `scripts/baoyu-image-gen/bundle.tar.gz` (main.ts, build-batch.ts, codex-imagegen/, providers/, test files). Unpack: `mkdir -p /tmp/visual-studio/baoyu-image-gen && tar -xzf <skill>/scripts/baoyu-image-gen/bundle.tar.gz -C /tmp/visual-studio/baoyu-image-gen`

### canvas-design
Museum or magazine-grade static posters and art in PNG/PDF, driven by a written design philosophy.
- Playbook: `references/canvas-design/playbook.md`
- Docs: `references/canvas-design/docs.md` (section `LICENSE.txt`)
- Assets: `assets/canvas-design/canvas-fonts.tar.gz` (81 font files and OFL license texts). Unpack: `mkdir -p /tmp/visual-studio/canvas-design && tar -xzf <skill>/assets/canvas-design/canvas-fonts.tar.gz -C /tmp/visual-studio/canvas-design`

### tufte
Edward Tufte principles for charts, dashboards, and quantitative graphics in HTML/SVG or React.
- Playbook: `references/tufte/playbook.md`
- Docs: `references/tufte/docs.md` (sections `principles.md`, `chart-selection.md`, `kill-list.md`, `checklist.md`, `report-voice.md`, `presets/html-svg.md`, `presets/react.md`, `README.md`, `LICENSE`)
- Assets: `assets/tufte/` (before-after.html, cheatsheet.html, cheatsheet.pdf)

### excalidraw-diagram
Hand-drawn Excalidraw diagrams that make visual arguments: architectures, workflows, causal flows.
- Playbook: `references/excalidraw-diagram/playbook.md`
- Docs: `references/excalidraw-diagram/docs.md` (sections `references/color-palette.md`, `references/element-templates.md`, `references/json-schema.md`, `README.md` for renderer setup)
- Scripts: `scripts/excalidraw-diagram/` (render_excalidraw.py, render_template.html, pyproject.toml). Render with `cd scripts/excalidraw-diagram && uv run python render_excalidraw.py <file.excalidraw>`.

### aiz-infographic
Self-contained HTML infographics with PNG export, many styles including dark tech themes, templates, snippets, and elements.
- Playbook: `references/aiz-infographic/playbook.md`
- Docs: `references/aiz-infographic/docs.md` (sections under `references/`: canvases/, styles/, templates/, snippets/, elements/, export/, `_gallery.html`; plus `README.md`)
- Scripts: `scripts/aiz-infographic/` (inject.py, check.py, export.py, install.sh)
- Assets: `assets/aiz-infographic/` (viewer-features.html, creator-tools.html)

### huashu-xhs-image
Xiaohongshu images: proposes 2-3 design directions first, then generates by AI image or HTML screenshot.
- Playbook: `references/huashu-xhs-image/playbook.md`
- Docs: `references/huashu-xhs-image/docs.md` (sections `references/design-guidelines.md`, `references/style-gallery.md`)
- Scripts: `scripts/huashu-xhs-image/generate_image.py` (Gemini; needs GEMINI_API_KEY)

### ian-xiaohei-illustrations
Chinese article illustrations in the hand-drawn "xiaohei" style with sparse red, orange, and blue annotations.
- Playbook: `references/ian-xiaohei-illustrations/playbook.md`
- Docs: `references/ian-xiaohei-illustrations/docs.md` (sections `references/style-dna.md`, `references/xiaohei-ip.md`, `references/composition-patterns.md`, `references/prompt-template.md`, `references/qa-checklist.md`)

## Delivery rules
- Do not publish, post, or send generated images anywhere; hand the files back for review.
- Keep any source line the user asks for, spelled exactly as given.
- Report which module and style produced each image, and list any check that could not be verified.
