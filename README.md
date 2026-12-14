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

## Repository layout

```
src/
  build.py    builds the PDF (reportlab)
  sk.py       wireframe sketch helpers
  terms1.py   sections 1–2 and term sketches
  terms2.py   sections 3–5 and term sketches
  terms3.py   sections 6–9 and term sketches
docs/         published PDF and page-1 preview
fonts/        Inter and IBM Plex Mono (SIL OFL 1.1)
avatar.jpg    photo used in the @tolewis footer badge
```

## Rebuilding the PDF

Requirements:

- Python 3
- [reportlab](https://pypi.org/project/reportlab/) (`pip install reportlab`)
- Fonts already in `fonts/` at the repository root:
  - Inter static TTFs, version 4.001: `Inter-Regular.ttf`, `Inter-Medium.ttf`, `Inter-SemiBold.ttf`, `Inter-Bold.ttf`, `Inter-ExtraBold.ttf` (SIL Open Font License 1.1; see `fonts/OFL.txt`). The files used here carry the internal family name "Inter TL". Download Inter from [rsms/inter releases](https://github.com/rsms/inter/releases) if you need to replace them.
  - `IBMPlexMono-Medium.ttf` (SIL Open Font License 1.1; see `fonts/IBMPlexMono-OFL.txt`). `src/build.py` loads this repo-relative file first, then falls back to `/usr/share/fonts/truetype/sand-box/google/IBM Plex Mono/IBMPlexMono-Medium.ttf` if present. Download IBM Plex from [IBM/plex releases](https://github.com/IBM/plex/releases) if you need to replace it.
- Optional: `avatar.jpg` at the repository root, used in the @tolewis badge in the footer. If it is missing, the badge is drawn without the photo.

Then, from the repository root:

```bash
python3 src/build.py
```

This writes `ui-visual-dictionary.pdf` in the repository root. Pass a path to write somewhere else: `python3 src/build.py /tmp/ui-visual-dictionary.pdf`. The file in `docs/ui-visual-dictionary.pdf` is the published copy; do not overwrite it unless you intend to replace that document.

## Credit

Created by [@tolewis](https://x.com/tolewis) on X.

## Coming next

More dictionaries in the same style are coming.

## License

[MIT](LICENSE)

Inter is licensed under the [SIL Open Font License 1.1](fonts/OFL.txt). IBM Plex Mono is licensed under the [SIL Open Font License 1.1](fonts/IBMPlexMono-OFL.txt).
