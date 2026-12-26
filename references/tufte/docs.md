# tufte — merged reference docs

Every reference, style, palette, preset, prompt, snippet, README, and license file of the `tufte` module, other than its playbook (`references/tufte/playbook.md`), is concatenated below. Each original file is one section headed `## File: <path>`, where <path> is the file's path relative to `references/tufte/` (the module's original folder). To find a file a playbook mentions, search for `## File: ` followed by that path.

## Contents (9 files)

- `## File: LICENSE`
- `## File: README.md`
- `## File: chart-selection.md`
- `## File: checklist.md`
- `## File: kill-list.md`
- `## File: presets/html-svg.md`
- `## File: presets/react.md`
- `## File: principles.md`
- `## File: report-voice.md`

## File: LICENSE

MIT License

Copyright (c) 2026 tufte-claude-skill contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

## File: README.md

# tufte-claude-skill

A Claude Code skill that turns "make me a chart" into a Tufte-compliant chart. Distilled from the three foundational books by Edward R. Tufte.

<table>
  <tr>
    <td align="center" width="33%"><img src="assets/vdqi-cover.svg" alt="The Visual Display of Quantitative Information" width="240"/></td>
    <td align="center" width="33%"><img src="assets/ei-cover.svg" alt="Envisioning Information" width="240"/></td>
    <td align="center" width="33%"><img src="assets/ve-cover.svg" alt="Visual Explanations" width="240"/></td>
  </tr>
  <tr>
    <td align="center"><b>The Visual Display of Quantitative Information</b><br/><i>1983 · 2nd ed. 2001</i><br/><sub>pictures of <b>numbers</b></sub></td>
    <td align="center"><b>Envisioning Information</b><br/><i>1990</i><br/><sub>pictures of <b>nouns</b></sub></td>
    <td align="center"><b>Visual Explanations</b><br/><i>1997</i><br/><sub>pictures of <b>verbs</b></sub></td>
  </tr>
</table>

---

## Install

Clone into your Claude Code skills directory:

```bash
git clone https://github.com/aref-vc/tufte-claude-skill.git ~/.claude/skills/tufte
```

That's it. Claude Code auto-loads the skill on next launch. To verify, run `/tufte` or ask Claude to "make a chart of anything."

To update later:

```bash
cd ~/.claude/skills/tufte && git pull
```

To uninstall:

```bash
rm -rf ~/.claude/skills/tufte
```

---

## The three books, distilled

Tufte gives the three-book taxonomy himself on page 9 of *Visual Explanations*:

- **VDQI** — how to depict data and enforce statistical honesty. The book that gave us *data-ink ratio*, *chartjunk*, *lie factor*, *small multiples*.
- **EI** — how to lay out information in space. Layering, micro/macro readings, color rules, escaping flatland.
- **VE** — how to show motion, causality, narrative. The smallest effective difference, parallelism, visual confections.

Together they yield the ten principles this skill applies.

### The ten principles

1. **Show the data.** Above all else. Every other decision asks "does this help the reader see the data?"
2. **Maximize the data-ink ratio.** Ink that would change if the data changed is data-ink. Everything else is overhead.
3. **Erase non-data-ink.** Drop the frame box, drop the gridlines, drop the ticks at minor units.
4. **Erase redundant data-ink.** Pick one encoding per quantity. A bar plus a number plus a gridline plus an axis tick all saying "37" is one thing said four times.
5. **Graphical integrity.** Lie factor between 0.95 and 1.05. Bar charts start at zero. Never use area for a 1D quantity.
6. **Small multiples.** When you have a cross-cut (region, segment, cohort), make N small charts on a shared scale instead of one chart with N lines.
7. **Layering and separation.** Data on top, labels next, scaffolding faintest. Watch for the *1+1=3 effect* — when two heavy elements interact to create unintended visual noise.
8. **Micro/macro readings.** Good charts work at two scales: one shape from across the room, every data point legible up close.
9. **The smallest effective difference.** "Make all visual distinctions as subtle as possible, but still clear and effective." Gray for context, one accent for focus.
10. **Word-data integration.** Sparklines belong in sentences. Numbers belong next to their visual. Tables are charts too.

Tufte's own five-line summary from VDQI p.105:

> Above all else show the data.
> Maximize the data-ink ratio.
> Erase non-data-ink.
> Erase redundant data-ink.
> Revise and edit.

---

## How the skill works

When you ask Claude to make, design, critique, or improve any chart, the skill activates automatically. It then:

1. **Reads `principles.md`** to recall the ten rules.
2. **Picks the chart type** from `chart-selection.md` based on your data shape and goal — not from what's familiar or what the library makes easy.
3. **Applies `kill-list.md`** — removes the things that don't belong (3D, pie, dual-axis, rainbow scales, frame boxes, redundant legends).
4. **Produces the chart** in your preferred stack: self-contained HTML/SVG, or React (Recharts + D3).
5. **Runs `checklist.md`** as a final pass before declaring it done.

Default strictness: Tufte by default, override per chart on request ("I need a pie because the CFO wants one" → comply, but note the alternative).

---

## The one-page cheatsheet

A printable reference covering principles, lie-factor formula, chart-selection table, kill list, color rules, and the 12-item checklist. Open [`cheatsheet.html`](./cheatsheet.html) in a browser or print [`cheatsheet.pdf`](./cheatsheet.pdf).

![One-page Tufte cheatsheet](assets/cheatsheet.png)

---

## Before and after

Nine pairs comparing typical AI/BI default output (left) to Tufte-applied output (right). The full interactive gallery is at [`before-after.html`](./before-after.html) — open in any browser. Six pairs inlined here:

### 1. Category comparison — sales by product

![Before vs after: category comparison](assets/pair-1-category.png)

3D bars with a six-color rainbow legend become a sorted dot plot with direct labels. The reader ranks in two seconds instead of decoding a key.

### 2. Time series — monthly active users

![Before vs after: time series](assets/pair-3-timeseries.png)

A line chart trapped in a frame box (with gridlines, legend, axis title, chart title) becomes a sparkline plus the current value plus two endpoint labels. Same data, ~80% less ink.

### 3. Dashboard — four KPIs

![Before vs after: dashboard](assets/pair-4-dashboard.png)

Four KPI tiles with giant numbers and decorative icons become a compact table with value, sparkline (10-month trend), and delta-to-target. One accent color flags the metric that's off-target.

### 4. Period comparison — Q2 vs Q3 by team

![Before vs after: slopegraph](assets/pair-7-slopegraph.png)

Clustered bars (two colors, ten bars to mentally pair up) become a slopegraph. Each line's slope is the change. Steepest gainer and only decliner read instantly without decoding a legend.

### 5. Conversion funnel — signup flow

![Before vs after: funnel](assets/pair-8-funnel.png)

A 3D tapered funnel chart (where the visual taper exaggerates the drop-off) becomes horizontal bars sized by share of stage 1, with retention percentage printed per step. The worst step is annotated.

### 6. Cohort retention

![Before vs after: cohort retention](assets/pair-9-cohort.png)

A rainbow heatmap (where viewers guess if yellow is more than green) becomes a sequential single-hue table with numbers printed in every cell and a sparkline showing each cohort's decay shape.

The other three pairs in the gallery: part-to-whole (pie → sorted table), distribution (rainbow histogram → strip plot with quantile markers), geographic (rainbow choropleth → sequential single-hue with annotations).

---

## When to use the skill

The skill auto-activates on any of these:

- "Make a chart of...", "visualize...", "graph...", "plot..."
- "Build a dashboard for...", "design a KPI tile..."
- "Improve this chart", "critique this visual"
- "What chart should I use for...?"
- Direct invocation: `/tufte` or mentioning Tufte by name
- Any project where chart code is being added or edited

It does *not* activate for:

- Logo design, illustration, or decorative graphics
- Flowcharts, architecture diagrams, hand-drawn sketches
- Pure typography or layout that has no quantitative data

---

## How to use the skill

### Fast path

Just ask. The skill loads automatically and produces a Tufte-compliant chart:

> Make a chart of monthly revenue for the last 12 months

You'll get a sparkline with the current value, two endpoint labels, no frame box, no legend.

### Stack choice

Tell Claude which output you want:

| Say | You'll get |
|---|---|
| "as inline SVG" or no preference | Self-contained HTML/SVG, single file |
| "in React" or "with Recharts" | Recharts component with Tufte theme |
| "with D3" | D3-in-React (for dot plots, slopegraphs, custom small multiples) |

### Override the defaults

If you specifically need something on the kill list:

> Make a pie chart of revenue mix — the CFO wants a pie

Claude will produce the pie, but include a one-line comment noting the Tufte alternative (a sorted table). You stay in control.

### Iterate on an existing chart

Paste your chart code or screenshot and say:

> Apply Tufte to this

Claude will identify violations (frame box, gridlines, gradient fills, redundant legend, wrong sort), and produce a rewritten version.

---

## File index

| File | Purpose |
|---|---|
| [`SKILL.md`](./SKILL.md) | Trigger description + skill index (loaded by Claude) |
| [`principles.md`](./principles.md) | The ten rules, with Tufte's exact quotes |
| [`chart-selection.md`](./chart-selection.md) | Data + goal → chart type decision table |
| [`kill-list.md`](./kill-list.md) | What to remove from any chart |
| [`before-after.html`](./before-after.html) | Nine side-by-side comparisons (open in browser) |
| [`checklist.md`](./checklist.md) | 12-item pre-publish check |
| [`cheatsheet.html`](./cheatsheet.html) / [`cheatsheet.pdf`](./cheatsheet.pdf) | One-page printable reference |
| [`presets/html-svg.md`](./presets/html-svg.md) | Style tokens + working SVG templates (sparkline, dot plot, line, small multiples, sparkline-in-table) |
| [`presets/react.md`](./presets/react.md) | Recharts theme + D3-in-React patterns (slopegraph, dot plot, what-to-never-import list) |

---

## Requirements

- [Claude Code](https://docs.claude.com/en/docs/claude-code) installed
- Skill auto-loads from `~/.claude/skills/`
- No other dependencies for the skill itself
- The cheatsheet PDF is included, but to regenerate it from the HTML you'll need [`weasyprint`](https://weasyprint.org/) (`pip install weasyprint`)

---

## Contributing

Pull requests welcome. Useful additions:

- More before/after pairs (sankey, network, gantt, calendar heatmap, control chart)
- Output presets for other stacks: Python (matplotlib, plotly), Observable Plot, Vega-Lite, ggplot2
- Examples that show Tufte applied to real-world charts you've improved

Open an issue first for anything that adds a new chart type to the decision table — let's discuss the rule before adding it.

---

## License

[MIT](./LICENSE). Use it, modify it, ship it.

The skill content is original; quotations from Tufte's books are used under fair-use for educational reference and are attributed inline.

---

> The principles of information design are universal — like mathematics — and are not tied to unique features of a particular language or culture.
>
> — Edward R. Tufte, *Envisioning Information*, p. 10

## File: chart-selection.md

# Chart selection

Pick the chart from the data and goal. Don't pick by familiarity.

## Step 1 — name the data

| Type | Looks like |
|---|---|
| **Single number with context** | "Revenue is $4.2M, up from $3.8M last quarter" |
| **One variable, many items** | Sales by product, latency by endpoint, headcount by team |
| **One variable over time** | Daily active users, monthly revenue |
| **Two variables, many items** | Price vs. rating, size vs. churn |
| **Distribution** | Response times, salaries, ages |
| **Part-to-whole** | Revenue mix, traffic sources |
| **Flow / transition** | Funnel stages, cohort retention |
| **Geographic** | Sales by state, latency by region |

## Step 2 — name the goal

| Goal | Test |
|---|---|
| **Compare** | Reader will rank, pick a winner, spot the laggard |
| **Track** | Reader will look at one thing across time |
| **Relate** | Reader will see if X is connected to Y |
| **Distribute** | Reader will understand the spread, the typical, the outliers |
| **Locate** | Reader will find where something is |

## Step 3 — the table

| Data | Goal | Use | Don't use |
|---|---|---|---|
| Single number with context | Compare | Sparkline + number side by side | KPI card with giant number alone |
| One variable, many items | Compare / rank | Sorted dot plot or horizontal bar | Pie chart, donut, treemap |
| One variable over time | Track | Line chart with range frame | Bar chart for continuous time, dual-axis line |
| Two variables, many items | Relate | Scatterplot, range frame, no grid | Bubble chart with size encoding a third variable |
| Two snapshots, many items | Compare change | Slopegraph | Side-by-side bars, before/after pair charts |
| Distribution | Distribute | Strip plot, dot plot, or histogram with thin bars | Boxplot for non-statistical audience, violin plot for general use |
| Part-to-whole, small n (≤6) | Compare shares | Sorted bar with direct labels, or a small table | Pie chart |
| Part-to-whole, large n | Compare shares | Sorted bar; group long tail | Treemap, donut, sunburst |
| Flow through stages | Track drop-off | Sorted horizontal bar (funnel) or sparkline column in a table | Funnel chart with 3D, Sankey for simple flows |
| Geographic | Locate / compare | Choropleth in single-hue sequential, small annotations | Choropleth with rainbow, bubble map sized by raw count |
| Multivariate, many items | Compare across dimensions | Small multiples (one chart per dimension, shared scale) | Radar/spider chart, parallel coordinates for general audiences |
| Multivariate table | Compare values | Table with sparklines and conditional shading | Heatmap for any small table (just show numbers) |

## Step 4 — the gut checks

Before drawing, ask:

1. **Could a small table do this job?** If n ≤ ~15 and exact values matter, a table beats a chart.
2. **Could a single sentence do this job?** "Revenue grew 22% to $4.2M" needs no chart.
3. **Am I about to add a second axis?** Don't. Use small multiples.
4. **Am I about to encode three things in one chart?** Color and position and size are three things. Pick one quantity per channel.
5. **Am I sorting by alphabetical, or by category as input?** Almost always wrong. Sort by the value the reader cares about.

## Step 5 — sorting

Default sort orders:

- **Bar / dot plot**: by value, descending. Largest at top.
- **Time series**: time, ascending left to right.
- **Funnel**: by stage, in the order users flow through.
- **Geographic**: by region category, then value within.

Alphabetical is for indexes and directories. Almost never for data graphics.

## File: checklist.md

# Checklist

Twenty items. Walk through before declaring any chart done.

## Data

- [ ] Is the data sorted by the value the reader cares about (not alphabetical, not as-input)?
- [ ] Are all data points visible, or is the chart hiding outliers behind summary lines?
- [ ] If categories were grouped into "Other", is that group small enough not to mislead?

## Honesty

- [ ] Lie factor between 0.95 and 1.05? (Visual change matches numerical change.)
- [ ] Bar charts start at zero?
- [ ] Truncated line-chart axes have the baseline labeled?
- [ ] No area or volume encoding a single number?

## Ink

- [ ] Gridlines either light gray or absent?
- [ ] No chart border / frame box (range frame only where needed)?
- [ ] No redundant encoding (bar + number + label + axis tick all saying the same thing)?
- [ ] One accent color, used for focal data only?

## Labels

- [ ] Direct labels on data, not a separate legend (unless ≥ 5 categories)?
- [ ] Numbers formatted readably (4.2M not 4,200,000)?

## Not flat

- [ ] The one accent color is actually applied to the focal data point, not left unused?
- [ ] Data marks present where they help reading (dots on line endpoints, dot plots over bare bars)?

## Readability

- [ ] Type large enough to read at a glance: body ≥ 14px, axis ticks ≥ 12px, focal numbers ≥ 16px?

## Layout

- [ ] Nothing clipped, cut off, or bleeding outside its container or the page?
- [ ] Container is responsive (width 100%, viewBox set) so it fits without horizontal scroll?

## Prose (reports, recaps, slides)

- [ ] No em-dashes, no drama, no hype verbs, no AI-slop jargon (see `report-voice.md`)?
- [ ] Every label and caption named for the specific case, not a placeholder?

## File: kill-list.md

# Kill list

Things to remove from any Tufte-compliant chart unless the user explicitly overrides.

## Visual decoration

| Kill | Why | Replace with |
|---|---|---|
| Drop shadows | Add ink, encode nothing | Nothing |
| Gradient fills on bars | Imply variation that isn't in the data | Flat fill |
| Bevels, glow, embossing | Pure chartjunk | Flat shapes |
| 3D bars / pies / surfaces | Distort comparison, hide bars behind bars | 2D version |
| Background images behind data | Compete with data | White or near-white background |
| Patterned fills (stripes, dots, crosshatch) | Moiré vibration | Gray tints |
| Icons inside data marks | Decoration as encoding | Direct labels |

## Chart types to avoid

| Kill | Why | Replace with |
|---|---|---|
| Pie chart | Humans read angles badly | Sorted bar or small table |
| Donut chart | Same as pie, plus the hole | Sorted bar |
| 3D pie | All sins of pie, amplified | Sorted bar |
| Radar / spider chart | Area encodes nothing meaningful | Small multiples or sorted bar |
| Funnel chart with 3D taper | Visual taper exaggerates drop-off | Horizontal bars by stage |
| Bubble chart for one variable | Area is hard to compare | Bar or dot plot |
| Word cloud | Frequency by font size is unreadable | Sorted bar |
| Stacked area for many categories | Top categories distort by middle ones moving | Small multiples |

## Axis and grid

| Kill | Why | Replace with |
|---|---|---|
| Dual y-axis | Implies correlation that may not exist | Two small charts side by side |
| Heavy black gridlines | Compete with data | Light gray, or omit |
| Tick marks at every minor unit | Visual noise | Ticks at labeled values only |
| Chart border / frame box | Non-data-ink | Range frame (axes only span data) |
| Y-axis truncated without note (on bars) | Lie factor | Start at zero, or use a line chart |
| Logarithmic scale without label | Confuses the reader | Label clearly; consider linear with annotations |

## Labels and legends

| Kill | Why | Replace with |
|---|---|---|
| Legend placed away from data | Forces eye to look up colors | Direct labels next to data |
| Color-coded legend with 7+ items | Beyond working memory | Small multiples or direct labels |
| Title bar with chart background color | Pure decoration | Plain text title, left-aligned |
| All-caps headers | Harder to read | Sentence case or title case |
| Bold + italic + underline on same label | One emphasis level at a time | One emphasis, applied sparingly |

## Color

| Kill | Why | Replace with |
|---|---|---|
| Rainbow / jet scale for ordered data | Hue is not ordinal; viewers misread | Sequential single-hue (light to dark) |
| Red + green only (deuteranopia) | 8% of men can't read it | Add value/luminance difference |
| Saturated color on every bar | Fatigues eye, kills hierarchy | Gray for context, accent for focal |
| More than 4 colors in one chart | Overload | Group small categories or use small multiples |
| Color as decoration only | Meaningless visual difference | One color, used to signal |
| Accent declared but never applied (all-gray, all-ink output) | Reads as flat; no point of focus | Apply the accent to the one focal data point |
| Bare bars where the value, not the magnitude bar, is the message | Flat, heavy | Dot plot with a labeled point |

## Dashboard sins (specific)

| Kill | Why | Replace with |
|---|---|---|
| Giant KPI tile with no context | Number alone tells nothing | Number + sparkline + delta |
| Gauges / speedometers | Half the chart is empty space | Number + threshold marker |
| Traffic-light status circles only | Coarse encoding | Number + colored dot + threshold |
| Identical-looking charts in a grid (different scales) | Reader assumes comparable | Shared scale or annotation |
| Animated transitions for static data | Disorienting | Static layout |

## Numbers in text

| Kill | Why | Replace with |
|---|---|---|
| "approximately ~around 4.2M" | Hedge soup | "4.2M" |
| "4,200,000" in body text | Hard to scan | "4.2M" |
| Two decimal places on counts | False precision | Integer |
| Mixing % and pp without distinction | Confuses reader | "up 3 percentage points" vs "up 3%" |

## File: presets/html-svg.md

# Preset — HTML/SVG (self-contained)

For one-offs, embeds, screenshots, slide decks. No external dependencies. Inline SVG. Open the file in any browser.

## Style tokens

Drop this `:root` block into any chart. These are the Tufte palette and type defaults.

```css
:root {
  --ink:    #1a1a1a;   /* data, text */
  --paper:  #fafaf7;   /* background */
  --rule:   #d8d4cc;   /* dividers */
  --muted:  #8a857c;   /* captions */
  --accent: #b3261e;   /* the one focal color */
  --gray-1: #efece4;   /* faintest gridline */
  --gray-2: #c8c2b5;   /* light element */
  --gray-3: #6b665d;   /* secondary text */
}

.tick   { font: 12px/1 "SF Mono", "Berkeley Mono", monospace; fill: var(--gray-3); }
.label  { font: 15px/1.3 "Charter", Georgia, serif; fill: var(--ink); }
.value  { font: 16px/1 "SF Mono", monospace; fill: var(--ink); font-weight: 600; }
.value-focal { font: 16px/1 "SF Mono", monospace; fill: var(--accent); font-weight: 700; }
.axis   { stroke: var(--gray-3); stroke-width: 0.5; fill: none; }
.grid   { stroke: var(--gray-1); stroke-width: 0.5; }
```

Type sizes are deliberately generous: charts get read at a glance and on shared
screens, so default to readable, not cramped. Body text ≥ 14px, axis ticks ≥ 12px,
focal numbers ≥ 16px. Scale up for slides and dashboards, never down. Put the
accent on the one focal value with `.value-focal`.

## Sparkline (the smallest chart that works)

```html
<svg viewBox="0 0 120 30" width="120" height="30">
  <polyline fill="none" stroke="#1a1a1a" stroke-width="1.2"
    points="0,22 12,20 24,17 36,14 48,15 60,11 72,9 84,6 96,4 108,3 120,2"/>
  <circle cx="120" cy="2" r="2" fill="#b3261e"/>
</svg>
```

Inline sparkline next to a value:

```html
<span class="metric">
  <span class="num">780K</span>
  <svg class="spark" viewBox="0 0 80 16" width="80" height="16">
    <polyline fill="none" stroke="currentColor" stroke-width="1"
      points="0,14 10,13 20,11 30,9 40,8 50,6 60,4 70,3 80,1"/>
  </svg>
  <span class="delta">+12%</span>
</span>
```

## Dot plot (the default category chart)

```html
<svg viewBox="0 0 420 280" width="100%" height="260">
  <line x1="120" y1="40" x2="120" y2="240" class="axis"/>
  <text x="115" y="44" text-anchor="end" class="tick">500</text>
  <text x="115" y="244" text-anchor="end" class="tick">0</text>
  <line x1="120" y1="40" x2="400" y2="40" class="grid"/>

  <!-- one row per item, sorted desc -->
  <line x1="120" y1="60" x2="288" y2="60" stroke="#c8c2b5" stroke-width="0.5"/>
  <circle cx="288" cy="60" r="4" fill="#1a1a1a"/>
  <text x="115" y="64" text-anchor="end" class="label">Atlas</text>
  <text x="296" y="64" class="value">420</text>
</svg>
```

## Line chart with range frame

```html
<svg viewBox="0 0 420 280" width="100%" height="260">
  <!-- range frame: y-axis only spans actual data range -->
  <line x1="60" y1="60" x2="60" y2="220" class="axis"/>
  <text x="55" y="64" text-anchor="end" class="tick">800</text>
  <text x="55" y="224" text-anchor="end" class="tick">400</text>

  <!-- no gridlines (or one faint one) -->
  <line x1="60" y1="60" x2="380" y2="60" class="grid"/>

  <!-- the line -->
  <polyline fill="none" stroke="#1a1a1a" stroke-width="1.5"
    points="70,200 110,196 140,180 170,170 200,150 230,140 260,120 290,110 320,95 350,75"/>

  <!-- endpoints labeled, no markers in between -->
  <circle cx="70" cy="200" r="2" fill="#6b665d"/>
  <text x="70" y="216" class="tick" text-anchor="middle">Jan · 400</text>
  <circle cx="350" cy="75" r="3" fill="#b3261e"/>
  <text x="350" y="68" class="tick" text-anchor="middle" fill="#b3261e">Oct · 780</text>
</svg>
```

## Small multiples (the engine of comparison)

```html
<div style="display:grid; grid-template-columns: repeat(4, 1fr); gap: 14px;">
  <figure>
    <figcaption class="label">North · 420</figcaption>
    <svg viewBox="0 0 100 50">
      <polyline fill="none" stroke="#1a1a1a" stroke-width="1.2" points="..."/>
    </svg>
  </figure>
  <!-- repeat for South, East, West with IDENTICAL scales -->
</div>
```

Rules for small multiples:
- All panels share the same x and y scale
- Panels arranged in a meaningful order (by value, not alphabetical)
- One label per panel (the cross-cut variable)
- One shared title above the grid

## Sparkline-in-table (the dashboard replacement)

```html
<table style="border-collapse: collapse; font-family: Charter, serif;">
  <thead>
    <tr style="border-bottom: 0.5px solid #1a1a1a;">
      <th style="text-align:left; font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: #6b665d;">Metric</th>
      <th style="text-align:right; font-size: 11px; text-transform: uppercase; color: #6b665d;">Now</th>
      <th style="text-align:center; font-size: 11px; text-transform: uppercase; color: #6b665d;">10mo</th>
      <th style="text-align:right; font-size: 11px; text-transform: uppercase; color: #6b665d;">vs Target</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Revenue</td>
      <td class="value" style="text-align:right;">$4.2M</td>
      <td><svg viewBox="0 0 80 16" width="80" height="16"><polyline fill="none" stroke="#1a1a1a" stroke-width="1" points="0,14 ..."/></svg></td>
      <td class="value" style="text-align:right;">+5% ↑</td>
    </tr>
  </tbody>
</table>
```

## Layout safety (never clip, never bleed)

The chart must fit its container with nothing cut off. Common failures and fixes:

- Set `width="100%"` and a `viewBox` on every `<svg>`; let it scale, don't hard-pin a pixel width that overflows narrow columns.
- Leave padding inside the `viewBox` for labels that extend past the plot (long category names, end-of-line value labels). Reserve ~120px left, ~40px right.
- Wrap multi-chart pages in a container with `max-width` and `margin: 0 auto`; keep `overflow: visible` on the SVG so labels are not chopped, and confirm the page itself has no horizontal scroll.
- For grids of cards or small multiples, use `grid-template-columns: repeat(auto-fit, minmax(...))` so cards reflow instead of bleeding off the right edge.
- Before declaring done, open the file in a browser at the intended width and confirm no label, axis, or value is clipped.

## What to never include

- `<svg>` with a `style="filter: drop-shadow(...)"` — chartjunk
- `<defs><linearGradient>` for bar fills — chartjunk
- `<rect>` chart border around the whole SVG — non-data-ink
- `<g class="gridlines">` with `stroke="#000"` or any saturated color
- Legend boxes when ≤ 4 series — label directly

## File: presets/react.md

# Preset — React (Recharts + D3)

For React projects. Recharts where the chart type fits cleanly; raw D3-in-React (via `d3-scale`, `d3-shape`) for the cases Recharts handles badly.

## Theme tokens

```ts
// tufte-theme.ts
export const tufte = {
  ink: "#1a1a1a",
  paper: "#fafaf7",
  rule: "#d8d4cc",
  muted: "#8a857c",
  accent: "#b3261e",
  gray1: "#efece4",
  gray2: "#c8c2b5",
  gray3: "#6b665d",
  fontSerif: '"Charter", "Iowan Old Style", Georgia, serif',
  fontMono: '"SF Mono", "Berkeley Mono", monospace',
};
```

Type sizes default generous for readability: axis ticks ≥ 12px, labels ≥ 15px,
focal numbers ≥ 16px. Scale up for slides and dashboards, never down.

## Recharts — what fits, what doesn't

| Chart | Recharts? | Notes |
|---|---|---|
| Line chart | Yes | Strip gridlines, set range frame manually |
| Bar chart | Yes | But you almost always want a sorted dot plot instead — use D3 |
| Area chart | Sparingly | Only with a single series and meaningful baseline |
| Scatter | Yes | Disable grid, axis ticks at endpoints only |
| Pie | No | Replace with sorted bar |
| Radar | No | Replace with small multiples |
| Composed | No | Replace with two small multiples |
| Sparkline | Yes, trivially | Or write 10 lines of SVG; cheaper |
| Slopegraph | No | D3 |
| Dot plot | No | D3 |
| Small multiples | Via grid of `<LineChart>` | Or D3 inside grid |

## Recharts — Tufte-compliant LineChart

```tsx
import { LineChart, Line, XAxis, YAxis, ReferenceDot } from "recharts";
import { tufte } from "./tufte-theme";

const data = [
  { month: "Jan", mau: 410 }, { month: "Feb", mau: 432 },
  // ...
  { month: "Oct", mau: 780 },
];

const last = data[data.length - 1];

export function MAUChart() {
  return (
    <LineChart
      width={500}
      height={220}
      data={data}
      margin={{ top: 30, right: 60, bottom: 30, left: 30 }}
    >
      <XAxis
        dataKey="month"
        axisLine={{ stroke: tufte.gray3, strokeWidth: 0.5 }}
        tickLine={false}
        tick={{ fill: tufte.gray3, fontSize: 12, fontFamily: tufte.fontMono }}
        interval={9}  /* show first and last tick only */
      />
      <YAxis
        axisLine={{ stroke: tufte.gray3, strokeWidth: 0.5 }}
        tickLine={false}
        tick={{ fill: tufte.gray3, fontSize: 12, fontFamily: tufte.fontMono }}
        domain={["dataMin", "dataMax"]}  /* range frame */
        ticks={[Math.min(...data.map(d => d.mau)), Math.max(...data.map(d => d.mau))]}
      />
      <Line
        type="monotone"
        dataKey="mau"
        stroke={tufte.ink}
        strokeWidth={1.5}
        dot={false}
        isAnimationActive={false}
      />
      <ReferenceDot x={last.month} y={last.mau} r={3} fill={tufte.accent} stroke="none" />
    </LineChart>
  );
}
```

Key compliance moves:
- No `<CartesianGrid>` — kill it
- No `<Tooltip>` for static views — it's interaction chartjunk
- No `<Legend>` for a single series
- `domain={["dataMin", "dataMax"]}` for a range frame
- `dot={false}` — markers are redundant when the line is visible
- `isAnimationActive={false}` — animation on static data is decoration
- One `<ReferenceDot>` in accent color for the focal point

## D3-in-React — dot plot

For sorted categorical comparison, Recharts' `<BarChart>` produces vertical bars by default and the typography is opinionated. Use D3 to compose the SVG yourself.

```tsx
import { scaleLinear } from "d3-scale";
import { tufte } from "./tufte-theme";

type Datum = { name: string; value: number };

export function DotPlot({ data, focal }: { data: Datum[]; focal?: string }) {
  const sorted = [...data].sort((a, b) => b.value - a.value);
  const max = Math.max(...sorted.map(d => d.value));
  const x = scaleLinear().domain([0, max]).range([120, 380]);
  const rowH = 28;
  const height = sorted.length * rowH + 40;

  return (
    <svg viewBox={`0 0 420 ${height}`} width="100%">
      <line x1={120} y1={20} x2={120} y2={height - 20}
        stroke={tufte.gray3} strokeWidth={0.5} />
      <text x={115} y={24} textAnchor="end" style={tickStyle}>{max}</text>
      <text x={115} y={height - 14} textAnchor="end" style={tickStyle}>0</text>
      <line x1={120} y1={20} x2={380} y2={20} stroke={tufte.gray1} strokeWidth={0.5} />

      {sorted.map((d, i) => {
        const y = 40 + i * rowH;
        const isFocal = d.name === focal;
        return (
          <g key={d.name}>
            <line x1={120} y1={y} x2={x(d.value)} y2={y}
              stroke={tufte.gray2} strokeWidth={0.5} />
            <circle cx={x(d.value)} cy={y} r={4}
              fill={isFocal ? tufte.accent : tufte.ink} />
            <text x={115} y={y + 4} textAnchor="end" style={labelStyle}>{d.name}</text>
            <text x={x(d.value) + 8} y={y + 4} style={valueStyle}>{d.value}</text>
          </g>
        );
      })}
    </svg>
  );
}

const tickStyle  = { fontFamily: tufte.fontMono, fontSize: 12, fill: tufte.gray3 };
const labelStyle = { fontFamily: tufte.fontSerif, fontSize: 15, fill: tufte.ink };
const valueStyle = { fontFamily: tufte.fontMono, fontSize: 16, fill: tufte.ink, fontWeight: 600 };
```

## D3-in-React — slopegraph (before/after comparison)

```tsx
type SlopeDatum = { name: string; before: number; after: number };

export function Slopegraph({ data }: { data: SlopeDatum[] }) {
  const allValues = data.flatMap(d => [d.before, d.after]);
  const y = scaleLinear()
    .domain([Math.min(...allValues), Math.max(...allValues)])
    .range([220, 30]);

  return (
    <svg viewBox="0 0 420 280" width="100%">
      <text x={80} y={20} textAnchor="end" style={labelStyle}>Before</text>
      <text x={340} y={20} textAnchor="start" style={labelStyle}>After</text>

      {data.map(d => {
        const declined = d.after < d.before;
        return (
          <g key={d.name}>
            <line x1={84} y1={y(d.before)} x2={336} y2={y(d.after)}
              stroke={declined ? tufte.accent : tufte.ink}
              strokeWidth={1} />
            <circle cx={84} cy={y(d.before)} r={3} fill={tufte.ink} />
            <circle cx={336} cy={y(d.after)} r={3} fill={tufte.ink} />
            <text x={80} y={y(d.before) + 4} textAnchor="end" style={labelStyle}>
              {d.name} · {d.before}
            </text>
            <text x={340} y={y(d.after) + 4} textAnchor="start" style={labelStyle}>
              {d.after}
            </text>
          </g>
        );
      })}
    </svg>
  );
}
```

## Recharts overrides — global Tufte theme

If you have many charts in one app, override defaults in a single wrapper:

```tsx
import { ResponsiveContainer, LineChart as RechartsLine } from "recharts";

export function Line({ children, ...rest }) {
  return (
    <ResponsiveContainer width="100%" height={200}>
      <RechartsLine {...rest} margin={{ top: 24, right: 48, bottom: 24, left: 24 }}>
        {children}
      </RechartsLine>
    </ResponsiveContainer>
  );
}
```

Then forbid `<Tooltip>`, `<CartesianGrid>`, `<Legend>` at the lint level if the team needs the discipline.

Always wrap charts in `ResponsiveContainer` so nothing clips or bleeds at narrow
widths, and leave enough `margin` (right ≥ 48, left ≥ 24) for end-of-line value
labels. Open the rendered view at its real width and confirm no label or axis is
cut off.

## What to never import

- `recharts/Pie`, `recharts/PieChart`, `recharts/RadialBar`, `recharts/Radar`
- Any chart library that does 3D
- `framer-motion` for chart entry animations — it's decoration on top of data
- Color libraries that default to rainbow scales (`d3-scale-chromatic`'s `interpolateRainbow`, `interpolateSpectral`)

Acceptable color imports for ordered data:
- `d3-scale-chromatic`: `interpolateGreys`, `interpolateBlues`, `interpolateOranges` (single-hue sequential)
- For diverging: `interpolateRdBu`

## File: principles.md

# Principles

Ten rules. Tufte's own words where they're canonical (in quotes). The rest is the practical interpretation for someone building a chart right now.

---

## 1. Show the data

> "Above all else show the data." — VDQI, p. 92

The most important thing in any data graphic is the data. Everything else — gridlines, titles, axes, labels, legends, frames, color, shapes — is overhead that competes for attention. Decisions about overhead should be made by asking "does this help the reader see the data, or does it get in the way?"

Practical application: when in doubt, take it out. The chart that survives aggressive subtraction is almost always better than the one that survives addition.

---

## 2. Maximize the data-ink ratio

> "Maximize the data-ink ratio, within reason." — VDQI, p. 96

Data-ink is ink (or pixels) that would change if the data changed. Non-data-ink is everything else: the box around the chart, the gridlines, the tick marks, the axis-line that exists just because charts have them. The ratio of data-ink to total ink should be high.

Practical application: ask of every visual element "if I changed the underlying data, would this change?" If not, it's a candidate for deletion.

---

## 3. Erase non-data-ink

> "Erase non-data-ink, within reason." — VDQI, p. 96

The corollary to maximizing the ratio. Tufte's redrawn examples typically remove 50-65% of the ink in a published scientific chart without losing any information.

Practical application: drop the chart border, drop the gridlines (or fade them to near-white), drop ticks at minor units, drop the axis line where the data doesn't reach (use a range frame). Replace cross-hatching with light gray fills.

---

## 4. Erase redundant data-ink

> "Erase redundant data-ink, within reason." — VDQI, p. 100

A bar chart's bar communicates its value six ways: left edge height, right edge height, top edge position, shading height, label position, label content. Five of those are redundant. Same value, said five times louder, is not louder; it's noise.

Practical application: pick one encoding per quantity. A number with a sparkline is two encodings of one thing — both useful, both used differently. A bar with its value printed on top *and* gridlines *and* an axis label *and* a colored fill is one thing repeated.

---

## 5. Graphical integrity — never lie

A graphic has integrity when the visual representation matches the numerical reality. The "lie factor" is the ratio of effect-size-in-graphic to effect-size-in-data. Anything outside 0.95-1.05 is a lie.

Concrete violations:
- Truncated y-axes that exaggerate change (small movement looks dramatic)
- Area encoding a one-dimensional value (a circle "twice as big" by radius is four times as big by area)
- 3D perspective that compresses distant bars
- Inconsistent scales across small multiples that look comparable but aren't
- Dual-axis charts that invite false correlation

Practical application: y-axis starts at zero for bar charts. For line charts where zero isn't meaningful, label the baseline explicitly so the reader sees the truncation. Never use area or volume to encode a single number.

---

## 6. Use small multiples for any cross-cut

> "At the heart of quantitative reasoning is a single question: Compared to what?" — VDQI, p. 67

If you have one variable changing over time and a second dimension (region, segment, cohort), don't overlay six lines on one chart. Make six small charts, identical scales, lined up. The eye reads parallelism faster than it untangles overlap.

Practical application: any time you're about to add a second line, a stacked bar, or a dual axis — ask whether two small charts side by side would be clearer. Almost always: yes.

---

## 7. Layering and separation

The visual layers of a chart should be ordered by importance. Data on top, labels next, scaffolding (axes, gridlines) faintest. When two elements interact and create unintended visual noise (Tufte calls it "1+1=3"), one of them is too heavy.

Practical application: gridlines white on light gray, or omit. Axes thin and gray, not black. Data in solid black or a single accent color. Type set in a clean sans-serif at 11-13px for labels, never bold unless it's the focal value.

---

## 8. Micro/macro readings

> "To clarify, add detail." — *Envisioning Information*

A good chart works at two scales. From across the room: one shape, one story. Up close: every individual data point legible. Bad charts force you to choose between density and clarity. Good ones reward proximity.

Practical application: use range frames so the chart fills the data's actual extent, not arbitrary round numbers. Show all data points where possible (no hiding behind summary lines unless the points are also drawn). Label the salient ones directly.

---

## 9. The smallest effective difference

> "Make all visual distinctions as subtle as possible, but still clear and effective." — *Visual Explanations*, p. 73

The contrast between two visual elements should be the minimum needed to distinguish them. Loud contrast fatigues the eye and competes with data. Quiet contrast lets the reader's attention rest on what matters.

Practical application: don't separate two categories with red vs blue when light gray vs dark gray does the job. Reserve high-contrast color for the one or two values you actually want the reader to focus on.

---

## 10. Word-data integration

Charts should sit inside sentences, not float in boxes labeled "Figure 1." Numbers should appear next to their visual representation. Sparklines belong in tables, in paragraphs, on dashboards next to the value they summarize.

Practical application: a row in a table can carry the number, a one-word label, and a tiny sparkline. That's a complete data graphic. No frame needed. Many small graphics beat one big one.

---

## The conclusion (Tufte's own five-line summary, VDQI p. 105)

> Above all else show the data.
> Maximize the data-ink ratio.
> Erase non-data-ink.
> Erase redundant data-ink.
> Revise and edit.

## File: report-voice.md

# Report voice

A Tufte chart rarely ships alone. It sits inside an HTML report, a slide, or a
recap with a title, a lede, captions, and connective prose. The chart can be
clean and the writing around it can still ruin it. This file governs that prose.

The rule: write like a business, not like a brochure. Plain, rational, named for
the specific case. The reader is busy and literate. Respect that.

## Kill these in any prose the skill emits

| Kill | Why | Replace with |
|---|---|---|
| Em-dashes | Reads as AI cadence | Period, comma, or colon |
| Drama and theatrics ("a staggering leap", "the results are in") | Hype is not information | State the number and what it means |
| Hype verbs (unlock, supercharge, revolutionize, leverage) | Empty | The plain verb (raise, cut, move, change) |
| Vague abstractions ("key learnings", "actionable insights") | Says nothing | Name the actual finding |
| Generic labels ("Metric A", "the data shows") | Not named for this case | The real metric and the real subject |
| Hedge soup ("approximately ~around") | False caution | One number |
| Triplet aphorisms, italic eyebrows, pull-quote flourish | Literary decoration | Plain sentence |

## Keep

- Plain executive register. Short declarative sentences. Vary their length.
- Every label and caption names the specific business case, not a placeholder.
- First the number, then what it means, then what to do. Nothing else.
- One claim per sentence. If a sentence has no number or no decision in it, cut it.

## The test

Read the prose back. If it sounds like a press release, a LinkedIn post, or a
generic AI summary, rewrite it. If a peer would read it and say "obviously, just
tell me the number," you are close.

This mirrors the user's standing writing-style rule: no em-dashes, no AI slop,
rational and named for the specific case.

