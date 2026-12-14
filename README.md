# Agent Design Dictionary

Visual dictionaries of design vocabulary for prompting coding agents and LLMs. By [@tolewis](https://x.com/tolewis).

## Documents

| Document | Pages | Terms | Sections | PDF | Markdown |
|---|---|---|---|---|---|
| UI Visual Dictionary | 10 | 156 | 9 | [docs/ui-visual-dictionary.pdf](docs/ui-visual-dictionary.pdf) | [docs/ui-visual-dictionary.md](docs/ui-visual-dictionary.md) |
| Layout Patterns Atlas | 8 | 69 | 8 | [docs/layout-patterns-atlas.pdf](docs/layout-patterns-atlas.pdf) | [docs/layout-patterns-atlas.md](docs/layout-patterns-atlas.md) |
| Typography & Color Dictionary | 9 | 140 | 9 | [docs/typography-color-dictionary.pdf](docs/typography-color-dictionary.pdf) | [docs/typography-color-dictionary.md](docs/typography-color-dictionary.md) |
| Motion & Animation Dictionary | 9 | 140 | 9 | [docs/motion-animation-dictionary.pdf](docs/motion-animation-dictionary.pdf) | [docs/motion-animation-dictionary.md](docs/motion-animation-dictionary.md) |
| Agent Architecture Dictionary | 8 | 124 | 8 | [docs/agent-architecture-dictionary.pdf](docs/agent-architecture-dictionary.pdf) | [docs/agent-architecture-dictionary.md](docs/agent-architecture-dictionary.md) |
| Data Visualization Dictionary | 8 | 124 | 8 | [docs/data-visualization-dictionary.pdf](docs/data-visualization-dictionary.pdf) | [docs/data-visualization-dictionary.md](docs/data-visualization-dictionary.md) |

Each PDF has a Markdown companion for agents without vision. It describes every term in plain words: what it is, what it looks like, when to use it, and how it's written in code, plus an alias index. Hand the `.md` file to an agent and it knows what you mean without seeing the PDF.

### UI Visual Dictionary

156 standard names for layouts, components, states, and motion, drawn from the vocabulary used by Material, Apple HIG, shadcn/ui, Radix, Tailwind, and MDN. Where a model may know a common alias, it is listed too, for example "toast (snackbar)".

### Layout Patterns Atlas

69 whole-screen patterns a coding model can build from a name alone. Name the pattern, then refine it with its key parts from the UI Visual Dictionary: "a three-pane inbox with a sticky toolbar" or "a product detail page with a sticky buy box" gets the right skeleton first time.

### Typography & Color Dictionary

140 type and color terms a coding model maps straight to CSS and Tailwind: scales, spacing, palettes, tokens, contrast, and gradients, plus mood words. Say "tighter leading, tabular numbers, and a muted surface token," not "make the text look nicer." Each entry ends with its code hint.

### Motion & Animation Dictionary

140 motion terms a coding model maps straight to CSS, Framer Motion, GSAP, and View Transitions: easing, springs, timing, transforms, layout and scroll animation, gestures, and performance. Say "ease-out 200ms with a 40ms stagger," not "make it feel smooth." Each entry ends with its code hint.

### Agent Architecture Dictionary

124 terms for describing an AI agent's design to a coding model, from the core loop and MCP to orchestration, memory, safety, runtime, evals, and interaction. Say "orchestrator-workers, max_turns 20," not "make it smart."

### Data Visualization Dictionary

124 terms for asking a coding model for the right chart in Recharts, D3, Vega-Lite, Chart.js, ECharts, or matplotlib. Say "small multiples of a step line, log y," not "a nice graph."

## Glossary

A precise name is cheaper than a paragraph: the model already knows "sticky header"; it has to guess at "the bar at the top that stays put."

**UI Visual Dictionary.** Parts of an interface: layout regions, navigation, inputs, overlays, data display, feedback states, styling, interaction, and spacing. Use it when you are specifying a screen piece by piece and need the standard word for each part.

**Layout Patterns Atlas.** Whole-screen skeletons: marketing pages, reading and media, app screens, commerce, messaging and social, admin tools, auth and flows, and edge pages (empty, error, loading). Use it when you want the model to start from a named page type, then refine it with parts from the UI dictionary.

**Typography & Color Dictionary.** How type and color are specified: letter anatomy, scales and spacing, typefaces, hierarchy, color models, palettes, tokens, contrast and themes, and mood words. Use it when the look of text and color matters, and you want CSS or Tailwind terms instead of "make it nicer."

**Motion & Animation Dictionary.** How things move: easing, springs and timing, keyframes and transforms, enter and exit, page and scroll, hover and tap feedback, loading, gestures, and performance tokens. Use it when you care about the motion, not just the end state.

**Agent Architecture Dictionary.** How an agent is built: the core loop, tools and MCP, orchestration, memory, safety, runtime, evals, and how people talk to it. Use it when you are designing or prompting for the agent's structure, not its UI.

**Data Visualization Dictionary.** How to ask for a chart: comparison, time, part-to-whole, relationships and maps, chart anatomy, encodings, data shapes, and dashboards. Use it when you need a specific chart in a specific library, not "a nice graph."

## Credit

Created by [@tolewis](https://x.com/tolewis) on X.

## License

[MIT](LICENSE)
