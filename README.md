# Agent Design Dictionary

Visual dictionaries of design vocabulary for prompting coding agents and LLMs. By [@tolewis](https://x.com/tolewis).

![UI Visual Dictionary, page 1](docs/ui-visual-dictionary-preview.png)

## Why this exists

Coding models already know the standard names for interface parts. If you say "the bar at the top with three buttons that stays put," the model has to guess. If you say "sticky header with a segmented control," it knows exactly what you mean. Knowing more of these words lets you describe what you want more precisely.

Each dictionary pairs every term with a small wireframe sketch and a one-line description, so you can look up the right word by sight and then use it in a prompt.

## Documents

| Document | Pages | Terms | Sections | PDF |
|---|---|---|---|---|
| UI Visual Dictionary | 10 | 156 | 9 | [docs/ui-visual-dictionary.pdf](docs/ui-visual-dictionary.pdf) |
| Layout Patterns Atlas | 8 | 69 | 8 | [docs/layout-patterns-atlas.pdf](docs/layout-patterns-atlas.pdf) |
| Typography & Color Dictionary | 9 | 140 | 9 | [docs/typography-color-dictionary.pdf](docs/typography-color-dictionary.pdf) |
| Motion & Animation Dictionary | 9 | 140 | 9 | [docs/motion-animation-dictionary.pdf](docs/motion-animation-dictionary.pdf) |
| Agent Architecture Dictionary | 8 | 124 | 8 | [docs/agent-architecture-dictionary.pdf](docs/agent-architecture-dictionary.pdf) |
| Data Visualization Dictionary | 8 | 124 | 8 | [docs/data-visualization-dictionary.pdf](docs/data-visualization-dictionary.pdf) |

### UI Visual Dictionary

156 standard names for layouts, components, states, and motion, drawn from the vocabulary used by Material, Apple HIG, shadcn/ui, Radix, Tailwind, and MDN. Where a model may know a common alias, it is listed too, for example "toast (snackbar)".

| # | Section | Terms |
|---|---|---|
| 1 | Page Layout & Structure | 28 |
| 2 | Navigation | 16 |
| 3 | Inputs & Controls | 16 |
| 4 | Containers & Overlays | 16 |
| 5 | Data Display | 16 |
| 6 | Feedback & States | 16 |
| 7 | Visual Styling | 16 |
| 8 | Interaction & Motion | 16 |
| 9 | Spacing & Layout Vocabulary | 16 |

### Layout Patterns Atlas

![Layout Patterns Atlas, page 1](docs/layout-patterns-atlas-preview.png)

69 whole-screen patterns a coding model can build from a name alone. Name the pattern, then refine it with its key parts from the UI Visual Dictionary: "a three-pane inbox with a sticky toolbar" or "a product detail page with a sticky buy box" gets the right skeleton first time.

| # | Section | Terms |
|---|---|---|
| 1 | Marketing Pages | 6 |
| 2 | Content & Reading | 9 |
| 3 | App Screens | 9 |
| 4 | Commerce | 9 |
| 5 | Communication & Social | 9 |
| 6 | Data & Admin | 9 |
| 7 | Flows & Auth | 9 |
| 8 | System & Edge Pages | 9 |

### Typography & Color Dictionary

![Typography & Color Dictionary, page 1](docs/typography-color-dictionary-preview.png)

140 type and color terms a coding model maps straight to CSS and Tailwind: scales, spacing, palettes, tokens, contrast, and gradients, plus mood words. Say "tighter leading, tabular numbers, and a muted surface token," not "make the text look nicer." Each entry ends with its code hint.

| # | Section | Terms |
|---|---|---|
| 1 | Type Anatomy | 12 |
| 2 | Type Scale & Spacing | 16 |
| 3 | Typefaces & Features | 16 |
| 4 | Text Hierarchy & Layout | 16 |
| 5 | Color Models | 16 |
| 6 | Palettes & Harmony | 16 |
| 7 | Color Roles & Tokens | 16 |
| 8 | Contrast, Themes & Effects | 16 |
| 9 | Mood Words | 16 |

### Motion & Animation Dictionary

![Motion & Animation Dictionary, page 1](docs/motion-animation-dictionary-preview.png)

140 motion terms a coding model maps straight to CSS, Framer Motion, GSAP, and View Transitions: easing, springs, timing, transforms, layout and scroll animation, gestures, and performance. Say "ease-out 200ms with a 40ms stagger," not "make it feel smooth." Each entry ends with its code hint.

| # | Section | Terms |
|---|---|---|
| 1 | Easing Curves | 12 |
| 2 | Springs & Timing | 16 |
| 3 | Keyframes & Transforms | 16 |
| 4 | Enter, Exit & Layout | 16 |
| 5 | Page & Scroll | 16 |
| 6 | Interaction & Feedback | 16 |
| 7 | Loading & Progress | 16 |
| 8 | Gesture Motion | 16 |
| 9 | Loops, Performance & Tokens | 16 |

### Agent Architecture Dictionary

![Agent Architecture Dictionary, page 1](docs/agent-architecture-dictionary-preview.png)

124 terms for describing an AI agent's design to a coding model, from the core loop and MCP to orchestration, memory, safety, runtime, evals, and interaction. Say "orchestrator-workers, max_turns 20," not "make it smart."

| # | Section | Terms |
|---|---|---|
| 1 | Core Loop | 12 |
| 2 | Tools & MCP | 16 |
| 3 | Orchestration Patterns | 16 |
| 4 | Memory & Knowledge | 16 |
| 5 | Control & Safety | 16 |
| 6 | Runtime & Infrastructure | 16 |
| 7 | Evaluation & Observability | 16 |
| 8 | Interaction Patterns | 16 |

### Data Visualization Dictionary

![Data Visualization Dictionary, page 1](docs/data-visualization-dictionary-preview.png)

124 terms for asking a coding model for the right chart in Recharts, D3, Vega-Lite, Chart.js, ECharts, or matplotlib. Say "small multiples of a step line, log y," not "a nice graph."

| # | Section | Terms |
|---|---|---|
| 1 | Comparison | 12 |
| 2 | Trend & Time | 16 |
| 3 | Part-to-Whole & Distribution | 16 |
| 4 | Relationship, Flow & Geo | 16 |
| 5 | Chart Anatomy | 16 |
| 6 | Encoding & Interaction | 16 |
| 7 | Data & Grammar | 16 |
| 8 | Dashboards | 16 |

## Repository layout

```
src/
  build.py                         UI Visual Dictionary
  sk.py                            wireframe sketch helpers
  terms1.py                        sections 1–2 and term sketches
  terms2.py                        sections 3–5 and term sketches
  terms3.py                        sections 6–9 and term sketches
  layout-patterns-atlas/           Layout Patterns Atlas
  typography-color-dictionary/     Typography & Color Dictionary
  motion-animation-dictionary/     Motion & Animation Dictionary
  agent-architecture-dictionary/   Agent Architecture Dictionary
  data-visualization-dictionary/   Data Visualization Dictionary
docs/                              published PDFs and page-1 previews
fonts/                             Inter, IBM Plex, and type-specimen fonts (SIL OFL 1.1)
avatar.jpg                         photo used in the @tolewis footer badge
```

Each document folder under `src/` holds that document's reportlab build script and term sketches.

## Rebuilding the PDFs

Requirements:

- Python 3
- [reportlab](https://pypi.org/project/reportlab/) (`pip install reportlab`)
- [fontTools](https://pypi.org/project/fonttools/) (`pip install fonttools`) — used by the typography, motion, architecture, and data visualization dictionaries to read font metrics
- [numpy](https://pypi.org/project/numpy/) (`pip install numpy`) — used by the Data Visualization Dictionary
- Fonts already in `fonts/` at the repository root:
  - Inter static TTFs, version 4.001: `Inter-Regular.ttf`, `Inter-Medium.ttf`, `Inter-SemiBold.ttf`, `Inter-Bold.ttf`, `Inter-ExtraBold.ttf` (SIL Open Font License 1.1; see `fonts/OFL.txt`). The files used here carry the internal family name "Inter TL". Download Inter from [rsms/inter releases](https://github.com/rsms/inter/releases) if you need to replace them.
  - `IBMPlexMono-Medium.ttf` (SIL Open Font License 1.1; see `fonts/IBMPlexMono-OFL.txt`). `src/build.py` and `src/layout-patterns-atlas/build.py` load this repo-relative file first, then fall back to `/usr/share/fonts/truetype/sand-box/google/IBM Plex Mono/IBMPlexMono-Medium.ttf` if present. Download IBM Plex from [IBM/plex releases](https://github.com/IBM/plex/releases) if you need to replace it.
  - Additional type-specimen fonts used by the typography, motion, architecture, and data visualization dictionaries (also SIL Open Font License 1.1). Each of those documents registers them from `fonts/` via its `fonts.py`.
- Optional: `avatar.jpg` at the repository root, used in the @tolewis badge in the footer. If it is missing, the badge is drawn without the photo.

Then, from the repository root:

```bash
python3 src/build.py
python3 src/layout-patterns-atlas/build.py
python3 src/typography-color-dictionary/build.py
python3 src/motion-animation-dictionary/build.py
python3 src/agent-architecture-dictionary/build.py
python3 src/data-visualization-dictionary/build.py
```

Each command writes `<document>.pdf` in the repository root. Pass a path to write somewhere else: `python3 src/build.py /tmp/ui-visual-dictionary.pdf`. The files in `docs/` are the published copies; do not overwrite them unless you intend to replace that document.

## Credit

Created by [@tolewis](https://x.com/tolewis) on X.

## License

[MIT](LICENSE)

Inter is licensed under the [SIL Open Font License 1.1](fonts/OFL.txt). IBM Plex Mono is licensed under the [SIL Open Font License 1.1](fonts/IBMPlexMono-OFL.txt). Additional type-specimen fonts in `fonts/` are also licensed under the SIL Open Font License 1.1.
