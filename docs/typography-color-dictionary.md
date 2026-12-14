---
title: "Typography & Color Dictionary"
author: "@tolewis"
author_url: "https://x.com/tolewis"
companion_to: "typography-color-dictionary.pdf"
entries: 140
sections: 9
---

# Typography & Color Dictionary

By @tolewis (https://x.com/tolewis)

This file lists 140 terms for type and color: letter anatomy, font families, size and spacing, text layout, color models, palettes, design tokens, contrast, gradients, and complete style presets.

The PDF shows type specimens and color swatches. This file gives the actual values instead (hex codes, OKLCH and HSL numbers, rem sizes, ratios, and contrast results), so an agent can reproduce them exactly. When a user says "tighter tracking" or "a 60-30-10 palette," look it up here.

## How to use this file

- Match the user's words to a term heading or to an entry's **Also called** line. Treat every alias as the same thing as the term.
- If the wording is not a heading, look it up in the **Alias index** at the end.
- **What it looks like / how it works** replaces the PDF picture. You do not need the PDF.
- **In code** gives a typical way to build the item. It is a starting point, not the only way.
- Entry numbers (#001…) match the tile numbers in the PDF.

## Contents

1. [Type Anatomy](#1-type-anatomy) (#001–#012, 12 entries)
2. [Type Scale & Spacing](#2-type-scale--spacing) (#013–#028, 16 entries)
3. [Typefaces & Features](#3-typefaces--features) (#029–#044, 16 entries)
4. [Text Hierarchy & Layout](#4-text-hierarchy--layout) (#045–#060, 16 entries)
5. [Color Models](#5-color-models) (#061–#076, 16 entries)
6. [Palettes & Harmony](#6-palettes--harmony) (#077–#092, 16 entries)
7. [Color Roles & Tokens](#7-color-roles--tokens) (#093–#108, 16 entries)
8. [Contrast, Themes & Effects](#8-contrast-themes--effects) (#109–#124, 16 entries)
9. [Mood Words](#9-mood-words) (#125–#140, 16 entries)
10. [Alias index](#alias-index)

## 1. Type Anatomy

The named parts of letters and the lines they sit on.

### Baseline (#001)

- **Also called:** —
- **What it is:** Invisible line letters sit on; descenders drop below it.
- **What it looks like / how it works:** Picture a ruled line under a word: the flat bottoms of letters like a, x, and n rest on it, while the tails of g, p, and y hang below it. Text in a row of mixed sizes looks tidy when all sizes share one baseline.
- **Use when:** Lining up text of different sizes in one row, such as a price and its unit.
- **In code:** `align-items: baseline`; Tailwind `items-baseline`.

### x-height (#002)

- **Also called:** —
- **What it is:** Height of lowercase letters like x; drives perceived size.
- **What it looks like / how it works:** The height of a lowercase x, measured from the baseline to the flat tops of letters like x, v, and z. Two fonts at the same font size can look different in size because one has a taller x-height.
- **Use when:** Comparing how big fonts will look, or matching a fallback font's size.
- **In code:** `font-size-adjust: 0.5` (keeps x-height steady across fonts); `1ex` unit = x-height.

### Cap height (#003)

- **Also called:** —
- **What it is:** Height of flat capital letters above the baseline.
- **What it looks like / how it works:** The height of flat capitals like H, E, and T, measured from the baseline. It is lower than the full font size, which also includes space for accents and descenders.
- **Use when:** Aligning icons or boxes to the top of capital letters.
- **In code:** `1cap` unit; `text-box-edge: cap alphabetic`.

### Ascender & descender (#004)

- **Also called:** —
- **What it is:** Strokes rising above x-height (b, d) or dropping below baseline (p, y).
- **What it looks like / how it works:** In "bdpy", the stems of b and d rise above the x-height (ascenders), and the tails of p and y drop below the baseline (descenders). They set how much vertical room a line of text needs.
- **Use when:** Setting line height or clipping text without cutting off tails.
- **In code:** No direct property; affected by `line-height` and leading trim.

### Serif (#005)

- **Also called:** serif typeface
- **What it is:** Small finishing strokes on letter ends; feels classic, bookish.
- **What it looks like / how it works:** Small finishing strokes, or "feet", at the ends of letter strokes, like the little horizontal bars at the bottom of a T or the top of an l in Times or Garamond.
- **Use when:** A classic, literary, or editorial feel; long-form reading in print style.
- **In code:** Tailwind `font-serif`; `font-family: Georgia, "Times New Roman", serif`.

### Sans-serif (#006)

- **Also called:** sans
- **What it is:** Letters without serifs; the clean default for UI text.
- **What it looks like / how it works:** Letters with plain stroke ends and no feet, such as Inter, Helvetica, or Arial. Strokes are usually even in thickness, which reads cleanly on screens.
- **Use when:** Default UI text, apps, and dashboards.
- **In code:** Tailwind `font-sans`; `font-family: Inter, system-ui, sans-serif`.

### Monospace (#007)

- **Also called:** fixed-width
- **What it is:** Every character takes the same width; used for code and data.
- **What it looks like / how it works:** Every character, from a narrow "i" to a wide "m", takes exactly the same width, so characters line up in vertical columns like on a typewriter.
- **Use when:** Code, terminal output, IDs, and aligned data.
- **In code:** Tailwind `font-mono`; `font-family: ui-monospace, "JetBrains Mono", monospace`.

### Stroke contrast (#008)

- **Also called:** —
- **What it is:** Difference between thick and thin strokes; high reads elegant.
- **What it looks like / how it works:** How much thick and thin parts of letters differ. In a high-contrast serif (like Playfair), an "O" has very thick sides and hairline top and bottom; in a low-contrast sans (like Inter), the stroke is nearly even all around.
- **Use when:** Choosing between an elegant, fashion look (high) and a sturdy, neutral look (low).
- **In code:** Chosen by typeface, not a CSS property.

### Counter (#009)

- **Also called:** aperture
- **What it is:** Enclosed or partly open space inside letters like o, p, d, e.
- **What it looks like / how it works:** The hollow space inside letters: fully closed in o, p, d, and b, and partly open (the aperture) in e, c, and a. Large, open counters stay readable at small sizes.
- **Use when:** Picking fonts for small text or low-resolution screens.
- **In code:** Chosen by typeface.

### Glyph (#010)

- **Also called:** character vs glyph
- **What it is:** One character can be drawn as different glyphs in each font.
- **What it looks like / how it works:** One character, such as the letter a (Unicode U+0061), can be drawn many ways. The PDF shows the same "a" in four fonts (Inter, Garamond, the handwritten Caveat, and the heavy display face Abril Fatface): four glyphs, one character.
- **Use when:** Discussing why text looks different across fonts, or loading only some characters.
- **In code:** `@font-face { unicode-range: U+0000-00FF }`.

### Italic vs oblique (#011)

- **Also called:** —
- **What it is:** True italics are redrawn letterforms; obliques are slanted romans.
- **What it looks like / how it works:** True italic letters are redrawn with a cursive feel: the "a" often becomes single-story and the "f" gains a tail. Oblique letters are just the upright letters tilted to the right, with the same shapes.
- **Use when:** Emphasis, titles, and quotes; check whether a font has a real italic.
- **In code:** `font-style: italic` (or `oblique 10deg`); Tailwind `italic`.

### Ligature (#012)

- **Also called:** —
- **What it is:** Two or more letters merged into one glyph, like fi and fl.
- **What it looks like / how it works:** Letter pairs that collide, like f and i, are replaced by one combined shape: in "fi" the dot of the i merges into the hook of the f; in "fl" the f's hook joins the l.
- **Use when:** Polished body text in serif fonts; turn off for code if needed.
- **In code:** `font-variant-ligatures: common-ligatures` (or `none`).

## 2. Type Scale & Spacing

Sizes, weights, and the space in and around text.

### Type scale (#013)

- **Also called:** font size scale
- **What it is:** Fixed set of font sizes every text style picks from.
- **What it looks like / how it works:** A fixed list of font sizes used everywhere. Tailwind's start is xs 12 px, sm 14 px, base 16 px, lg 18 px, xl 20 px, 2xl 24 px, 3xl 30 px, continuing up to 9xl (128 px).
- **Use when:** Keeping text sizes consistent across a product.
- **In code:** Tailwind `text-xs` … `text-9xl`; CSS variables such as `--text-lg`.

### Modular scale (#014)

- **Also called:** ratio scale
- **What it is:** Sizes that grow by a fixed ratio, such as 1.25 or 1.5.
- **What it looks like / how it works:** Each size is the previous size times a fixed ratio. With the major third (×1.25) starting at 12 px, the sizes are 12, 15, 19, 24, 30 px. Other common ratios: 1.2 (minor third), 1.333 (perfect fourth), 1.5 (perfect fifth).
- **Use when:** Deriving a harmonious set of heading sizes from one number.
- **In code:** `--step-1: calc(var(--step-0) * 1.25)`; tools such as Utopia or typescale.com.

### Font size (#015)

- **Also called:** —
- **What it is:** Size of the type, in px or rem; 16px is the body default.
- **What it looks like / how it works:** The nominal height of the type. Examples: 12 px for fine print, 16 px for body (the browser default, = 1 rem), 24 px for a subheading, 32 px for a heading.
- **Use when:** Setting the size of any text.
- **In code:** `font-size: 1rem`; Tailwind `text-base` = 1 rem = 16 px.

### rem vs em (#016)

- **Also called:** relative units
- **What it is:** rem scales from the root size; em compounds from its parent.
- **What it looks like / how it works:** rem is always relative to the root (html) font size: if the root is 16 px, 2rem = 32 px anywhere. em is relative to the parent: inside a card set to 1.25em (20 px), 2em = 40 px, so em values multiply when nested.
- **Use when:** rem for consistent sizes; em for things that should scale with their parent, like icon size or padding in a button.
- **In code:** `font-size: 2rem` vs `padding: 0.5em`.

### Fluid type (#017)

- **Also called:** responsive type
- **What it is:** Size scales smoothly with viewport width, between limits.
- **What it looks like / how it works:** A headline that is small in a narrow window and grows smoothly as the window widens, with no jumps at breakpoints, but never below a minimum or above a maximum.
- **Use when:** Hero headlines that must fit phones and look big on desktops.
- **In code:** `font-size: clamp(2rem, 5vw, 4rem)` (32 px min, 64 px max).

### Line height (#018)

- **Also called:** leading
- **What it is:** Vertical distance between lines of text; tighter for headings.
- **What it looks like / how it works:** The distance from one line's baseline to the next. The PDF compares tight (1.2× the font size), where lines sit close for headings, with relaxed (1.7×), where lines are airy for paragraphs. Body text usually uses about 1.5.
- **Use when:** Headings tight (1.1–1.25); body text comfortable (1.5–1.7).
- **In code:** `line-height: 1.5`; Tailwind `leading-tight` (1.25), `leading-relaxed` (1.625).

### Letter spacing (#019)

- **Also called:** tracking
- **What it is:** Uniform space added between all letters in a run of text.
- **What it looks like / how it works:** Extra space added evenly between all letters of a word. The PDF shows one word three ways: tight (−0.06em, letters nearly touching), normal, and very wide (0.25em, letters spread out).
- **Use when:** Tighten big headlines slightly; widen small all-caps labels.
- **In code:** `letter-spacing: -0.02em`; Tailwind `tracking-tight` (−0.025em), `tracking-widest` (0.1em).

### Kerning (#020)

- **Also called:** —
- **What it is:** Spacing tweaks for specific letter pairs, such as AV or To.
- **What it looks like / how it works:** Spacing adjustments for particular letter pairs that would otherwise leave awkward gaps. In "AVATAR", unkerned, A and V leave a wide wedge of space; kerned, they tuck closer together so the word looks evenly spaced.
- **Use when:** Headlines and logos where uneven gaps show.
- **In code:** `font-kerning: normal` (on by default in most browsers).

### Font weight (#021)

- **Also called:** —
- **What it is:** Stroke thickness from Thin 100 to Black 900.
- **What it looks like / how it works:** How thick the letter strokes are, on a numeric scale: 100 Thin, 200 Extra Light, 300 Light, 400 Regular, 500 Medium, 600 Semibold, 700 Bold, 800 Extra Bold, 900 Black. 400 and 700 are the usual normal and bold.
- **Use when:** Creating hierarchy without changing size.
- **In code:** `font-weight: 600`; Tailwind `font-thin` … `font-black`.

### Word spacing (#022)

- **Also called:** —
- **What it is:** Space between words; rarely changed, but it affects texture.
- **What it looks like / how it works:** The gap between words. Normal spacing looks even; a wider setting (e.g. +0.25em) visibly spreads words apart and makes a line look loose.
- **Use when:** Rarely; small all-caps or display text sometimes needs a little more.
- **In code:** `word-spacing: 0.25em`.

### Paragraph spacing (#023)

- **Also called:** —
- **What it is:** Gap between paragraphs, usually about one line height.
- **What it looks like / how it works:** Space between one paragraph and the next, usually about one line of text tall, so paragraphs separate clearly without indents.
- **Use when:** Any multi-paragraph text.
- **In code:** `margin-bottom: 1em`; Tailwind `space-y-4` or `mb-4`.

### Vertical rhythm (#024)

- **Also called:** baseline grid
- **What it is:** Line heights and gaps that snap to a shared baseline unit.
- **What it looks like / how it works:** Picture faint horizontal guide lines every 4 or 8 px down the page. Every line of text, including the heading, has a baseline that lands on one of those lines, so text in neighboring columns lines up across.
- **Use when:** Dense editorial or multi-column layouts that should feel orderly.
- **In code:** Line heights and margins in multiples of 4 px; Tailwind `leading-6` (24 px).

### Measure (#025)

- **Also called:** line length
- **What it is:** Characters per line; 45–75 keeps long text comfortable.
- **What it looks like / how it works:** The number of characters in one line of a paragraph. 45–75 characters (about 65 is ideal) is comfortable; much longer lines make the eye lose its place returning to the next line.
- **Use when:** Setting the width of any reading column.
- **In code:** `max-width: 65ch`; Tailwind `max-w-prose` (65ch).

### Optical size (#026)

- **Also called:** opsz
- **What it is:** Font cuts tuned for small text (open) or large display (tight).
- **What it looks like / how it works:** Some fonts have versions tuned for size: a text cut for small sizes has looser spacing, larger openings, and sturdier thin strokes; a display cut for large sizes is tighter and more refined.
- **Use when:** Using one variable font across tiny captions and huge headlines.
- **In code:** `font-optical-sizing: auto`; `font-variation-settings: "opsz" 32`.

### Leading trim (#027)

- **Also called:** text-box trim
- **What it is:** Removes the extra space above caps and below the baseline.
- **What it looks like / how it works:** Text boxes normally include extra empty space above the capitals and below the baseline. Trimming removes it, so the top of the box sits on the cap height and the bottom on the baseline, and padding around text looks truly even.
- **Use when:** Buttons, badges, and cards where text must look perfectly centered.
- **In code:** `text-box: trim-both cap alphabetic` (CSS `text-box-trim`).

### Hanging punctuation (#028)

- **Also called:** —
- **What it is:** Quotes and bullets pushed outside the text edge so letters align.
- **What it looks like / how it works:** Opening quotation marks and bullets are pushed into the left margin, so the letters of every line, not the quote mark, line up on one straight left edge.
- **Use when:** Polished editorial text and pull quotes.
- **In code:** `hanging-punctuation: first` (Safari only today); negative text-indent elsewhere.

## 3. Typefaces & Features

Choosing, pairing, and loading fonts, plus OpenType extras.

### Typeface vs font (#029)

- **Also called:** family vs file
- **What it is:** A typeface is the design family; a font is one weight or style of it.
- **What it looks like / how it works:** A typeface is the whole family design, such as Inter. A font is one specific style or file in it, such as Inter Light, Inter Regular, Inter SemiBold, or Inter Black. The PDF shows the family name over a list of those individual fonts.
- **Use when:** Being precise about what to load or license.
- **In code:** One `@font-face` rule per font file within a `font-family`.

### Font stack (#030)

- **Also called:** fallback stack
- **What it is:** Ordered list of fonts; the browser uses the first one available.
- **What it looks like / how it works:** An ordered list of font names. The browser tries the first; if that font is missing or not loaded, it falls back to the next, and finally to a generic family like sans-serif.
- **Use when:** Every `font-family` declaration.
- **In code:** `font-family: Inter, system-ui, -apple-system, "Segoe UI", sans-serif`.

### System font (#031)

- **Also called:** native font stack
- **What it is:** Uses each OS’s own UI font: fast, familiar, no download.
- **What it looks like / how it works:** Text uses the operating system's own interface font: SF Pro (San Francisco) on Apple devices, Segoe UI on Windows, Roboto on Android. Nothing downloads, and it looks native on each device.
- **Use when:** Fast-loading apps and tools that should feel native.
- **In code:** `font-family: system-ui, -apple-system, "Segoe UI", Roboto, sans-serif`.

### Display face (#032)

- **Also called:** headline font
- **What it is:** Expressive typeface built for big sizes like hero titles.
- **What it looks like / how it works:** A typeface with strong character meant for large sizes: very bold, condensed, high-contrast, or decorative, such as Abril Fatface or Bebas Neue. It looks great in a hero title but tiring in a paragraph.
- **Use when:** Headlines, hero titles, posters.
- **In code:** A `font-display` token class at `text-6xl`; e.g. Playfair Display, Clash Display.

### Text face (#033)

- **Also called:** body font
- **What it is:** Typeface designed to stay readable in long paragraphs at small sizes.
- **What it looks like / how it works:** A calm typeface with open counters, a generous x-height, and sturdy strokes, built to stay readable for long paragraphs at 14–18 px, such as IBM Plex Serif or Inter.
- **Use when:** Paragraphs, articles, and UI body text.
- **In code:** A `font-body` token at `text-base`; e.g. Inter, Source Serif, Literata.

### Slab serif (#034)

- **Also called:** Egyptian
- **What it is:** Serifs as thick blocky slabs; sturdy, technical, or retro.
- **What it looks like / how it works:** A serif typeface whose serifs are thick rectangular blocks, about as heavy as the letter strokes, like Rockwell or Arvo. It looks sturdy, typewriter-like, or retro.
- **Use when:** Strong headlines, technical or Western/retro branding.
- **In code:** `font-family: Arvo, Roboto Slab, serif`.

### Geometric sans (#035)

- **Also called:** —
- **What it is:** Sans built from circles and straight lines; friendly and modern.
- **What it looks like / how it works:** A sans-serif built from near-perfect circles, straight lines, and triangles: the "o" is a circle, the "a" often single-story. Examples: Futura, Poppins, Montserrat.
- **Use when:** Friendly, modern brands and headlines.
- **In code:** `font-family: Poppins, sans-serif`.

### Script (#036)

- **Also called:** handwritten
- **What it is:** Cursive or hand-drawn letterforms for personality, used sparingly.
- **What it looks like / how it works:** Letters that look handwritten or drawn with a pen or brush, often joined like cursive.
- **Use when:** A personal touch in a logo, signature, or one short accent line; never body text.
- **In code:** `font-family: "Caveat", cursive`.

### Font pairing (#037)

- **Also called:** —
- **What it is:** Two complementary faces, often serif headings with sans body.
- **What it looks like / how it works:** Two typefaces chosen to work together, typically a serif for headings with a sans-serif for body text. The PDF example sets the heading "Slow mornings" in Playfair (serif) over body text in Inter (sans).
- **Use when:** Giving a site a distinct voice while keeping body text readable.
- **In code:** Tailwind `font-serif` on headings plus `font-sans` on body.

### Variable font (#038)

- **Also called:** —
- **What it is:** One file holding a continuous range of weights, widths, or more.
- **What it looks like / how it works:** A single font file that contains a continuous range of a style axis, so you can use any weight between 100 and 900 (e.g. 650), not only the fixed steps. Some also vary width, slant, or optical size.
- **Use when:** Needing many weights with one download, or animating weight.
- **In code:** `font-weight: 650`; `font-variation-settings: "wght" 650, "wdth" 90`.

### Web font (#039)

- **Also called:** @font-face
- **What it is:** Font file downloaded with the page instead of relying on the OS.
- **What it looks like / how it works:** A font file loaded from your server or a font service along with the page, so text looks the same on every device. While it loads, text may show in a fallback font and then swap.
- **Use when:** Any custom brand font on the web.
- **In code:** `@font-face { src: url(inter.woff2); font-display: swap }`; `next/font`.

### Tabular numbers (#040)

- **Also called:** tnum
- **What it is:** Equal-width digits so columns of numbers line up.
- **What it looks like / how it works:** Every digit has the same width, so in a column of numbers the ones, tens, and hundreds line up vertically and numbers don't jiggle when they change.
- **Use when:** Tables, prices, timers, and counters.
- **In code:** `font-variant-numeric: tabular-nums`; Tailwind `tabular-nums`.

### Oldstyle figures (#041)

- **Also called:** text figures
- **What it is:** Numerals that rise and dip like lowercase, blending into text.
- **What it looks like / how it works:** Numbers that behave like lowercase letters: 0, 1, 2 sit at x-height, while 3, 4, 5, 7, 9 drop below the baseline and 6, 8 rise above. Lining figures, in contrast, all stand cap-height tall.
- **Use when:** Numbers inside running text in elegant serif typography.
- **In code:** `font-variant-numeric: oldstyle-nums` (or `lining-nums`).

### Small caps (#042)

- **Also called:** —
- **What it is:** Capital letterforms at roughly x-height, for acronyms and labels.
- **What it looks like / how it works:** Capital letter shapes drawn only about as tall as lowercase letters, designed with matching stroke weight, e.g. "NASA" in small caps sits at the height of the surrounding lowercase text.
- **Use when:** Acronyms and labels inside running text.
- **In code:** `font-variant-caps: small-caps`.

### All caps (#043)

- **Also called:** uppercase
- **What it is:** Every letter capitalized; add tracking and keep it short.
- **What it looks like / how it works:** Every letter capitalized, e.g. "SECTION TITLE". It reads best short, slightly smaller, and with a little extra letter spacing.
- **Use when:** Short labels, eyebrows, buttons, and tags.
- **In code:** `text-transform: uppercase`; Tailwind `uppercase tracking-wider`.

### Faux bold & italic (#044)

- **Also called:** synthesized styles
- **What it is:** Browser-faked styles used when the real font file is missing.
- **What it looks like / how it works:** If the real bold or italic font file is missing, the browser fakes it: smearing strokes thicker for bold or slanting the regular letters for italic. Results look blurry, clumsy, or wrongly spaced.
- **Use when:** Checking that all used weights and styles are actually loaded.
- **In code:** `font-synthesis: none` to forbid faking.

## 4. Text Hierarchy & Layout

Roles text plays on a page, and how lines break and align.

### Heading levels (#045)

- **Also called:** H1–H6
- **What it is:** Ranked titles that outline a page, from H1 down to H6.
- **What it looks like / how it works:** A ranked outline of titles: one H1 per page (largest, e.g. text-4xl bold), then H2 for main sections, H3 for subsections, and so on down to H6, each a step smaller or lighter.
- **Use when:** Structuring any page, for both readers and screen readers.
- **In code:** `<h1>` … `<h6>`; Tailwind `text-4xl font-bold`, `text-2xl font-semibold`.

### Eyebrow (#046)

- **Also called:** overline, kicker
- **What it is:** Small uppercase label above a heading that sets context.
- **What it looks like / how it works:** A small all-caps label in the accent color with wide letter spacing, sitting just above a large heading, e.g. "PRICING" above "Plans for every team".
- **Use when:** Giving a heading context or a category.
- **In code:** Tailwind `text-xs font-semibold uppercase tracking-widest text-primary`.

### Lead (#047)

- **Also called:** lede, intro paragraph
- **What it is:** Larger first paragraph that summarizes the page before body text.
- **What it looks like / how it works:** The first paragraph under a title, set noticeably larger (about 20 px) and often in a softer grey, summing up the page before normal body text starts.
- **Use when:** Articles and landing sections that need a summary.
- **In code:** Tailwind `text-xl text-muted-foreground`.

### Body text (#048)

- **Also called:** paragraph
- **What it is:** Default running text: regular weight, about 16px, generous leading.
- **What it looks like / how it works:** Regular-weight text at about 16 px, dark grey or near-black, with line height around 1.5–1.75.
- **Use when:** All running text.
- **In code:** Tailwind `text-base leading-7`.

### Caption (#049)

- **Also called:** —
- **What it is:** Small muted text describing an image, figure, or table.
- **What it looks like / how it works:** A line of smaller (about 12–14 px) grey text directly under an image, chart, or table, describing it.
- **Use when:** Describing figures, photos, and tables.
- **In code:** `<figcaption>`; Tailwind `text-sm text-muted-foreground`.

### Label (#050)

- **Also called:** form label
- **What it is:** Short text naming a field or control, set above or beside it.
- **What it looks like / how it works:** Short medium-weight text, about 14 px, directly above a form field (or beside a checkbox), naming what the field is.
- **Use when:** Every form control.
- **In code:** `<label for="…">`; Tailwind `text-sm font-medium`.

### Pull quote (#051)

- **Also called:** blockquote
- **What it is:** Short excerpt set large to break up long text and add emphasis.
- **What it looks like / how it works:** A short sentence copied from the article and set large (around 24 px), often italic or in the accent color, with a thick left border or big quotation marks, breaking up long text.
- **Use when:** Highlighting a key line in a long article.
- **In code:** `<blockquote>` with Tailwind `text-2xl italic border-l-4 pl-6`.

### Text alignment (#052)

- **Also called:** —
- **What it is:** Left, center, right, or justified alignment of lines in a block.
- **What it looks like / how it works:** How lines line up in a block: left (straight left edge), center (each line centered), right (straight right edge), or justified (straight edges on both sides).
- **Use when:** Left for reading; center for short headings; right for numbers in tables.
- **In code:** `text-align: left | center | right | justify`.

### Ragged vs justified (#053)

- **Also called:** —
- **What it is:** Ragged-right edges vs justified blocks that can open rivers of space.
- **What it looks like / how it works:** Ragged right: lines end at natural word breaks, leaving an uneven right edge and even word gaps. Justified: words are spread so both edges are straight, which can open white "rivers" of space running down through the paragraph.
- **Use when:** Prefer ragged right on screens; justify only with hyphenation.
- **In code:** Tailwind `text-left` vs `text-justify`.

### Text balance (#054)

- **Also called:** balanced wrap
- **What it is:** Evens out line lengths in short headings so no line is stranded.
- **What it looks like / how it works:** In a short heading, the browser evens out line lengths. Instead of "Build interfaces your users" on line 1 and "love" alone on line 2, it breaks as "Build interfaces" / "your users love".
- **Use when:** Headings and short centered text.
- **In code:** `text-wrap: balance`; Tailwind `text-balance`.

### Text pretty (#055)

- **Also called:** pretty wrap
- **What it is:** Avoids a lone short word on the last line of paragraphs.
- **What it looks like / how it works:** For paragraphs, the browser adjusts the last few line breaks so the final line has more than one short word on it, avoiding a lone word at the end.
- **Use when:** Body paragraphs and descriptions.
- **In code:** `text-wrap: pretty`; Tailwind `text-pretty`.

### Orphans & widows (#056)

- **Also called:** —
- **What it is:** Single lines stranded at the top or bottom of a column or page.
- **What it looks like / how it works:** An orphan is a paragraph's first line left alone at the bottom of a column or page; a widow is its last line pushed alone to the top of the next column or page.
- **Use when:** Print, PDFs, and multi-column layouts.
- **In code:** `orphans: 2; widows: 2`.

### Truncation (#057)

- **Also called:** text-overflow: ellipsis
- **What it is:** Cuts overflow with an ellipsis after one line or N lines.
- **What it looks like / how it works:** Overflowing text is cut and ends with "…": either after one line (e.g. "Quarterly-planning-notes-final-v…") or after a set number of lines, such as two.
- **Use when:** Fitting long names or descriptions into fixed space.
- **In code:** Tailwind `truncate` (one line) or `line-clamp-2` (N lines).

### Hyphenation (#058)

- **Also called:** —
- **What it is:** Breaks long words across lines with a hyphen to tame ragged edges.
- **What it looks like / how it works:** Long words are split across lines with a hyphen at the break, e.g. "Internationaliz-" / "ation", which evens out ragged right edges in narrow columns.
- **Use when:** Narrow columns, justified text, long-word languages such as German.
- **In code:** `hyphens: auto` with a correct `lang` attribute; Tailwind `hyphens-auto`.

### Drop cap (#059)

- **Also called:** initial
- **What it is:** Oversized first letter spanning several lines at a story’s start.
- **What it looks like / how it works:** The first letter of a story is enlarged to span about three lines of text, sitting in the top-left corner with the following lines wrapped around it, like "Once upon a time" with a giant O.
- **Use when:** Opening long editorial or literary pieces.
- **In code:** `p::first-letter { float: left; font-size: 3.5em }`; Tailwind `first-letter:text-5xl first-letter:float-left`.

### Underline offset (#060)

- **Also called:** text decoration
- **What it is:** Distance, thickness, and color of underlines on links.
- **What it looks like / how it works:** Control over link underlines: how far below the letters they sit, how thick they are, and their color. The default underline cuts through descenders; an offset of 4 px with 2 px thickness sits cleanly below.
- **Use when:** Styling links so underlines look deliberate.
- **In code:** `text-underline-offset: 4px; text-decoration-thickness: 2px`; Tailwind `underline-offset-4 decoration-2`.

## 5. Color Models

The dimensions a color is described with, and the formats code uses.

### Hue (#061)

- **Also called:** —
- **What it is:** The color family itself, an angle from 0 to 360 on the wheel.
- **What it looks like / how it works:** The position of a color on the color wheel, given as an angle: 0° red, 30° orange, 60° yellow, 120° green, 180° cyan, 240° blue, 300° magenta. The PDF shows 12 swatches at 30° steps with the same saturation and lightness (e.g. hsl(0 80% 55%) = #E83030, hsl(240 80% 55%) = #3030E8).
- **Use when:** Changing the color family while keeping intensity and brightness.
- **In code:** `hsl(240 80% 55%)`; Tailwind `hue-rotate-90`.

### Saturation (#062)

- **Also called:** —
- **What it is:** How intense a color is, from grey (0%) to fully vivid (100%).
- **What it looks like / how it works:** How far a color is from grey. The PDF shows hue 243 at lightness 55% with saturation stepping 0 → 90%: #8C8C8C (grey), #7D7B9D, #6D6AAF, #5E59C0, #4E47D1, #3F36E2, #2F25F4 (vivid blue-violet).
- **Use when:** Making a color more intense or more muted.
- **In code:** `hsl(243 75% 59%)` (2nd value); Tailwind `saturate-150`.

### Lightness (#063)

- **Also called:** value
- **What it is:** How close a color is to black (0%) or white (100%).
- **What it looks like / how it works:** How close a color is to black or white. Hue 243 at saturation 70% with lightness 10 → 94%: #09082B (near-black navy), #15115F, #211B98, #2D25D0, #5952E0, #8B86EA, #BCBAF3, #E6E5FA (near-white lavender).
- **Use when:** Making lighter tints and darker shades of the same color.
- **In code:** `hsl(243 75% 59%)` (3rd value).

### Chroma (#064)

- **Also called:** —
- **What it is:** Colorfulness measured perceptually, as in OKLCH; 0 is grey.
- **What it looks like / how it works:** Colorfulness as the eye perceives it, from 0 (grey) upward. At OKLCH lightness 62% and hue 265 (blue), chroma 0 → 0.20 goes #868686, #7A869F, #6F85B7, #6284CE, #5680E6, #497CFD. Above about 0.20, this blue is outside the sRGB screen range and cannot get more vivid.
- **Use when:** Adjusting intensity in OKLCH without changing perceived brightness.
- **In code:** `oklch(62% 0.20 265)` (the middle number).

### HSL (#065)

- **Also called:** hue-saturation-lightness
- **What it is:** Color as hue angle, saturation %, and lightness %; easy to tweak.
- **What it looks like / how it works:** Three numbers: hue angle (0–360), saturation (0–100%), and lightness (0–100%). Example: hsl(243 75% 59%) is an indigo blue, about #5048E5. Change one number to rotate the hue, mute it, or lighten it.
- **Use when:** Quick manual color tweaks.
- **In code:** `hsl(243 75% 59%)`; with alpha `hsl(243 75% 59% / 0.5)`.

### OKLCH (#066)

- **Also called:** perceptual color
- **What it is:** Lightness, chroma, hue tuned to human vision, so equal L looks equally bright.
- **What it looks like / how it works:** Lightness, chroma, and hue designed to match human vision. In HSL, colors with the same L = 50% look very uneven (yellow #F2CC0D glows, blue #0D0DF2 looks dark). In OKLCH, colors at L = 70% and chroma 0.14 look equally bright: #E97871, #D58D25, #A4A528, #54B66E, #1BB3BA, #53A3F2, #AC89E8.
- **Use when:** Building palettes and scales with even steps; modern CSS themes.
- **In code:** `oklch(70% 0.15 145)`; Tailwind v4 colors are defined in OKLCH.

### Hex & RGB (#067)

- **Also called:** —
- **What it is:** Red, green, blue channels 0–255, written as #RRGGBB or rgb().
- **What it looks like / how it works:** A color as red, green, and blue amounts from 0 to 255. Indigo #4F46E5 is R 79 (hex 4F), G 70 (46), B 229 (E5), the same color as rgb(79 70 229).
- **Use when:** Exact color values in code and design tools.
- **In code:** `#4F46E5`; `rgb(79 70 229)`; Tailwind `bg-[#4F46E5]`.

### Color wheel (#068)

- **Also called:** —
- **What it is:** Hues arranged in a circle; the map behind every harmony rule.
- **What it looks like / how it works:** A ring of hues going around a circle: red at the top (0°), through yellow and green (120°), cyan, blue (240°), magenta, and back to red. Opposite points are complementary colors.
- **Use when:** Explaining or picking color harmonies.
- **In code:** Visual tool; hue angles in `hsl()` or `oklch()` follow the same circle.

### Tint (#069)

- **Also called:** —
- **What it is:** A color mixed with white; lighter and softer.
- **What it looks like / how it works:** The base color mixed with more and more white. From indigo #4F46E5: 20% white #726BEA, 40% #9590EF, 60% #B9B5F5, 80% #DCDAFA. Each step is lighter and softer.
- **Use when:** Light backgrounds, hover fills, and badges in a brand color.
- **In code:** `color-mix(in srgb, #4F46E5, white 40%)`.

### Shade (#070)

- **Also called:** —
- **What it is:** A color mixed with black; deeper and heavier.
- **What it looks like / how it works:** The base color mixed with black. From #4F46E5: 20% black #3F38B7, 40% #2F2A89, 60% #201C5C, 80% #100E2E. Each step is deeper and heavier.
- **Use when:** Hover/pressed states and text in a brand color.
- **In code:** `color-mix(in srgb, #4F46E5, black 40%)`.

### Tone (#071)

- **Also called:** —
- **What it is:** A color mixed with grey; calmer and more muted.
- **What it looks like / how it works:** The base color mixed with mid grey (#8E8E8E). From #4F46E5: 20% #5C54D4, 40% #6863C2, 60% #7571B1, 80% #81809F. It gets calmer and dustier, not lighter or darker.
- **Use when:** Muted, sophisticated variants of a brand color.
- **In code:** `color-mix(in srgb, #4F46E5, gray 40%)`.

### Warm vs cool (#072)

- **Also called:** color temperature
- **What it is:** Reds, oranges, yellows feel warm; blues, greens, violets feel cool.
- **What it looks like / how it works:** Warm colors are reds, oranges, and yellows (e.g. #E75F66, #E56636, #D57700); they feel energetic and seem to come forward. Cool colors are greens, blues, and violets (e.g. #029E72, #0891C9, #8D73D1); they feel calm and seem to recede.
- **Use when:** Setting the emotional tone of a palette.
- **In code:** Warm hues ≈ 0–90° in OKLCH; cool ≈ 150–300°.

### Perceptual lightness (#073)

- **Also called:** luminance
- **What it is:** How bright a color looks; yellow beats blue at equal HSL L.
- **What it looks like / how it works:** How bright a color appears, not its numeric HSL lightness. Four colors all at HSL L = 50% (yellow #FFFF00, green #00CC00, red #FF0000, blue #0000FF) turn into very different greys in greyscale: #F6F6F6, #AEAEAE, #7E7E7E, #4D4D4D. Yellow looks far brighter than blue.
- **Use when:** Choosing text colors and checking contrast; prefer OKLCH L or relative luminance.
- **In code:** OKLCH `L`; WCAG relative luminance (0.2126 R + 0.7152 G + 0.0722 B, linearized).

### Wide gamut (#074)

- **Also called:** Display P3
- **What it is:** Color spaces beyond sRGB with more vivid reds and greens on modern screens.
- **What it looks like / how it works:** A larger range of colors than standard sRGB. On a chart of all visible colors, the Display P3 triangle is larger than the sRGB triangle, reaching more vivid reds and greens. Pure P3 red looks more intense than #FF0000 on supporting screens.
- **Use when:** Vivid brand colors on modern phones and laptops, with sRGB fallbacks.
- **In code:** `color(display-p3 1 0 0)`; `@media (color-gamut: p3)`.

### Alpha (#075)

- **Also called:** opacity, transparency
- **What it is:** Transparency channel; 0 is invisible, 1 is solid.
- **What it looks like / how it works:** The transparency of a color from 0 (invisible) to 1 (solid). The PDF shows indigo boxes at 100%, 75%, 50%, and 25% over a checkerboard, which shows through more as alpha drops.
- **Use when:** Overlays, scrims, subtle tints, and disabled looks.
- **In code:** `rgb(0 0 0 / 0.5)`; Tailwind `bg-black/50`.

### color-mix() (#076)

- **Also called:** color mixing
- **What it is:** CSS function blending two colors in a chosen color space.
- **What it looks like / how it works:** Blends two colors in a chosen color space. Indigo #4F46E5 + amber #F59E0B at 50/50 in OKLCH gives a dusty pink-mauve (about #BB76B5) rather than a muddy grey.
- **Use when:** Deriving tints, shades, hover states, or blends right in CSS.
- **In code:** `color-mix(in oklch, #4F46E5 50%, #F59E0B)`.

## 6. Palettes & Harmony

Ways to pick colors that belong together, and palette moods.

### Monochromatic (#077)

- **Also called:** —
- **What it is:** One hue in several lightness and saturation steps.
- **What it looks like / how it works:** One hue in several light-to-dark steps, e.g. a blue at 200 #C9D9FF, 400 #799CFF, 600 #4061E2, 800 #263D97. Everything matches because only lightness and intensity change.
- **Use when:** Calm, cohesive designs; single-brand UIs.
- **In code:** Tailwind `blue-200`, `blue-500`, `blue-800`.

### Analogous (#078)

- **Also called:** —
- **What it is:** Neighboring hues on the wheel; harmonious and low tension.
- **What it looks like / how it works:** Two or three hues next to each other on the wheel, about 30° apart. Example at hues 200, 230, 260: sky blue #3AA8DF, royal blue #3A55DF, violet #713ADF.
- **Use when:** Harmonious, low-tension palettes and gradients.
- **In code:** Base hue ±30°.

### Complementary (#079)

- **Also called:** —
- **What it is:** Opposite hues; maximum contrast, great for a single accent.
- **What it looks like / how it works:** Two hues directly opposite on the wheel, 180° apart. Example: indigo at 243° (#423ADF) and yellow-lime at 63° (#D7DF3A). Together they create the strongest contrast.
- **Use when:** One accent that must pop against a main color.
- **In code:** Base hue + 180°.

### Split-complementary (#080)

- **Also called:** —
- **What it is:** A base hue plus the two neighbors of its opposite.
- **What it looks like / how it works:** A base hue plus the two hues on either side of its opposite (base +150° and +210°). Example: indigo 243° (#423ADF), orange 33° (#DF953A), green-yellow 93° (#84DF3A). Strong contrast, less harsh than complementary.
- **Use when:** Lively palettes that are still balanced.
- **In code:** Base hue + 150° and + 210°.

### Triadic (#081)

- **Also called:** —
- **What it is:** Three hues spaced evenly at 120°; lively and balanced.
- **What it looks like / how it works:** Three hues evenly spaced 120° apart, forming a triangle on the wheel. Example: indigo 243° (#423ADF), red 3° (#DF423A), green 123° (#3ADF42).
- **Use when:** Playful, energetic palettes; usually one hue dominates.
- **In code:** Base hue + 120° and + 240°.

### Tetradic (#082)

- **Also called:** square harmony, rectangle harmony
- **What it is:** Four hues in two complementary pairs; rich, hard to balance.
- **What it looks like / how it works:** Four hues forming a square (or rectangle) on the wheel, two complementary pairs. Example: indigo 243° (#423ADF), pink 333° (#DF3A84), yellow 63° (#D7DF3A), green 153° (#3ADF95).
- **Use when:** Rich, varied palettes; let one hue lead and use the rest sparingly.
- **In code:** Base hue + 90°, + 180°, + 270°.

### Grey ramp (#083)

- **Also called:** neutral scale
- **What it is:** Pure greys from near-white to near-black for text, borders, surfaces.
- **What it looks like / how it works:** A strip of pure neutral greys from near-white to near-black in 11 steps: 50 #F5F5F5, 100 #E9E9E9, 200 #D9D9D9, 300 #C1C1C1, 400 #A1A1A1, 500 #868686, 600 #707070, 700 #5B5B5B, 800 #484848, 900 #393939, 950 #242424.
- **Use when:** Text, borders, dividers, and surfaces.
- **In code:** Tailwind `gray-50` … `gray-950` (`neutral-*` for pure grey).

### Tinted neutrals (#084)

- **Also called:** warm greys, cool greys
- **What it is:** Greys with a hint of hue, like slate (blue) or stone (warm).
- **What it looks like / how it works:** Grey ramps with a slight hue mixed in. Slate leans blue (#DFEBFB → #2D3A4B), zinc is almost neutral with a hint of violet (#E9E9ED → #39393E), stone leans warm brown (#F0E8E2 → #403731).
- **Use when:** Matching neutrals to the brand's warmth or coolness.
- **In code:** Tailwind `slate`, `zinc`, `stone`.

### Color scale (#085)

- **Also called:** 50–950 ramp
- **What it is:** Eleven numbered steps of one hue; 500 is the base.
- **What it looks like / how it works:** One hue as 11 numbered steps from very light (50) to very dark (950), with 500 as the base. Blue example: 50 #F1F5FC, 100 #DFEAFE, 200 #C6DAFE, 300 #9FC1FF, 400 #6D9FFE, 500 #3D7EFC, 600 #2766E2, 700 #1A51BD, 800 #144097, 900 #133476, 950 #09214F.
- **Use when:** Giving every color the same set of usable steps.
- **In code:** Tailwind `blue-50` … `blue-950`.

### Brand color (#086)

- **Also called:** —
- **What it is:** The signature hue tied to identity, used for logo and key actions.
- **What it looks like / how it works:** The one signature color of a brand, shown on the logo and main buttons. The PDF example is a brand "Lumen" with a rounded-square logo and a "Get started" button in indigo #4F46E5.
- **Use when:** Identity and primary actions.
- **In code:** `--brand: #4F46E5`.

### Brand roles (#087)

- **Also called:** primary, secondary, accent
- **What it is:** Ranked brand colors: main action, supporting action, highlight.
- **What it looks like / how it works:** Brand colors ranked by job: primary (indigo #4F46E5) on the main "Save" button, secondary (light indigo #E0E7FF with dark indigo text) on a supporting "Preview" button, and accent (amber #F59E0B) on a small "New" badge.
- **Use when:** Assigning brand colors to UI parts consistently.
- **In code:** Tailwind/shadcn `bg-primary`, `bg-secondary`, `bg-accent`.

### 60-30-10 rule (#088)

- **Also called:** —
- **What it is:** 60% neutral, 30% secondary, 10% accent for balance.
- **What it looks like / how it works:** A split of color by area: 60% a dominant neutral (light slate #F1F5F9 background), 30% a secondary color (dark slate #334155, e.g. the sidebar), and 10% an accent (orange #F97316, e.g. the main button).
- **Use when:** Balancing a palette so the accent stays special.
- **In code:** A design guideline, not a property.

### Pastel (#089)

- **Also called:** —
- **What it is:** High-lightness, low-chroma colors; soft, gentle, friendly.
- **What it looks like / how it works:** Light, soft colors with low intensity: pink #FDD1D6, peach #F8D8B4, mint #CAE8C3, sky #B2E8FA, lavender #E3D6FE.
- **Use when:** Gentle, friendly, or youthful designs.
- **In code:** `oklch(90% 0.06 h)` with any hue h.

### Muted (#090)

- **Also called:** desaturated
- **What it is:** Low-chroma, mid-lightness colors; calm, sophisticated, quiet.
- **What it looks like / how it works:** Mid-light colors with little intensity, slightly greyed: dusty rose #A27B74, olive-khaki #928564, sage #718F76, slate teal #648E9B, grey-violet #8581A3.
- **Use when:** Calm, sophisticated, grown-up designs.
- **In code:** `oklch(62% 0.05 h)`.

### Vibrant (#091)

- **Also called:** saturated
- **What it is:** High-chroma colors at full strength; loud, energetic, playful.
- **What it looks like / how it works:** Fully saturated, intense colors: red #FE314F, amber #C47D04, green #11AB51, blue #468BFE, magenta #DF36D8, often on a dark background.
- **Use when:** Energetic, playful, loud brands.
- **In code:** `oklch(65% 0.25 h)`.

### Earth tones (#092)

- **Also called:** —
- **What it is:** Browns, terracotta, olive, and sand drawn from nature.
- **What it looks like / how it works:** Colors from soil, wood, and plants: terracotta #9A4F2E, clay #C27C4E, sand #D9C3A0, olive #6B7045, dark brown #4A3B2F, on a cream background (#F3ECE0).
- **Use when:** Natural, organic, outdoorsy, or handmade brands.
- **In code:** Custom tokens such as `--terracotta`, `--olive`, `--sand`.

## 7. Color Roles & Tokens

Named jobs for colors, so themes swap values, not code.

### Design tokens (#093)

- **Also called:** —
- **What it is:** Named variables holding design values, shared by design and code.
- **What it looks like / how it works:** A list of named variables, each holding a value: --primary #4F46E5, --background #FFFFFF, --foreground #0F172A, --muted #F1F5F9, --border #E2E8F0. Code uses the names, never the raw values.
- **Use when:** Sharing one source of truth between design and code; theming.
- **In code:** `:root { --color-primary: #4F46E5 }`; `color: var(--color-primary)`.

### Primitive vs semantic (#094)

- **Also called:** global vs alias tokens
- **What it is:** Raw palette values vs role names that point to them.
- **What it looks like / how it works:** Two layers of tokens. Primitive tokens are raw palette entries (indigo-600 = #4F46E5). Semantic tokens name a job (primary) and point to a primitive. Components use only semantic tokens: palette → role → button.
- **Use when:** Theming and rebranding without editing components.
- **In code:** `--primary: var(--indigo-600)`.

### Background & foreground (#095)

- **Also called:** —
- **What it is:** The page color and the default text color on top of it.
- **What it looks like / how it works:** Two paired colors: background is the page color and foreground is the default text color. Light theme: #FFFFFF with text #0F172A. Dark theme: #0B1120 with text #E2E8F0.
- **Use when:** The base of any color theme.
- **In code:** shadcn `bg-background text-foreground`.

### Surface (#096)

- **Also called:** card, popover
- **What it is:** Containers that sit on the background, like cards, sheets, and menus.
- **What it looks like / how it works:** Containers that sit on top of the page background: a white card with a thin border (#E2E8F0) and soft shadow on a light grey page (#F1F5F9), and a popover floating above the card with a stronger shadow.
- **Use when:** Defining colors for cards, sheets, menus, and dialogs.
- **In code:** shadcn `bg-card`, `bg-popover`.

### Surface elevation (#097)

- **Also called:** layers
- **What it is:** Raised layers get lighter in dark mode, or more shadow in light.
- **What it looks like / how it works:** Layers stacked by height. In dark mode, higher layers are lighter: page #0B1120, surface-1 #111827, surface-2 #1F2937, surface-3 #374151, each nested inside the previous. In light mode, higher layers get more shadow instead.
- **Use when:** Showing depth in dark themes, where shadows are hard to see.
- **In code:** Tokens `surface-1`, `surface-2`, `surface-3`.

### Muted (#098)

- **Also called:** subtle
- **What it is:** Low-emphasis fill and text for secondary info and quiet areas.
- **What it looks like / how it works:** Quiet colors for secondary content: a light grey fill (#F1F5F9) for a notes box, and mid-grey text (#64748B) for details like "Placed 3 days ago" under a dark title.
- **Use when:** Secondary info, metadata, and quiet background areas.
- **In code:** shadcn `bg-muted text-muted-foreground`.

### On-color (#099)

- **Also called:** foreground pair
- **What it is:** Text color guaranteed readable on a given fill, like on-primary.
- **What it looks like / how it works:** The text color designed to sit on a fill. White on primary indigo #4F46E5 gives 6.3:1 contrast; dark brown #422006 on yellow #FDE047 gives 11.1:1; white on red #DC2626 gives 4.8:1. All pass for normal text.
- **Use when:** Text and icons on any colored button, badge, or banner.
- **In code:** shadcn `text-primary-foreground`; Material `on-primary`.

### Border (#100)

- **Also called:** divider
- **What it is:** Hairline color for card edges, dividers, and table rules.
- **What it looks like / how it works:** The light hairline color for card edges, dividers, and table row lines, e.g. #E2E8F0 between rows of a table inside a slightly darker #CBD5E1 outer edge.
- **Use when:** All separating lines.
- **In code:** shadcn `border-border`; Tailwind `divide-y`.

### Input (#101)

- **Also called:** field border
- **What it is:** Border color for form controls, often a step darker than border.
- **What it looks like / how it works:** The border color for form fields, a step darker than the general border so fields are easy to find, e.g. #94A3B8 around a "Name" text box.
- **Use when:** Inputs, selects, and textareas.
- **In code:** shadcn `border-input`.

### Ring (#102)

- **Also called:** focus ring
- **What it is:** Outline color shown around a focused control for keyboard users.
- **What it looks like / how it works:** The color of the focus outline. A focused input or button gets a 2 px light indigo (#818CF8) ring with a small gap between it and the element.
- **Use when:** Every focusable control.
- **In code:** Tailwind `ring-2 ring-ring ring-offset-2`; `focus-visible:` variants.

### Success (#103)

- **Also called:** positive
- **What it is:** Green role for completed, saved, or healthy states.
- **What it looks like / how it works:** Green feedback. Example alert: pale green background #F0FDF4, green border #86EFAC, dark green text and check icon #15803D, saying "Payment received".
- **Use when:** Completed, saved, or healthy states.
- **In code:** Tailwind `bg-green-50 text-green-700`.

### Warning (#104)

- **Also called:** caution
- **What it is:** Amber role for risky, pending, or needs-attention states.
- **What it looks like / how it works:** Amber feedback. Example alert: cream background #FFFBEB, amber border #FCD34D, dark amber text and "!" icon #B45309, saying "Storage almost full".
- **Use when:** Risky, pending, or needs-attention states.
- **In code:** Tailwind `bg-amber-50 text-amber-800`.

### Danger (#105)

- **Also called:** destructive, error
- **What it is:** Red role for errors and destructive actions like delete.
- **What it looks like / how it works:** Red feedback. Example alert: pale red background #FEF2F2, red border #FCA5A5, dark red text and "!" icon #B91C1C, saying "Card declined". Destructive buttons use solid red with white text.
- **Use when:** Errors and destructive actions such as Delete.
- **In code:** shadcn `bg-destructive text-white`.

### Info (#106)

- **Also called:** neutral notice
- **What it is:** Blue role for tips, notices, and neutral system messages.
- **What it looks like / how it works:** Blue feedback. Example alert: pale blue background #EFF6FF, blue border #93C5FD, dark blue text and "i" icon #1D4ED8, saying "New version ready".
- **Use when:** Tips, notices, and neutral system messages.
- **In code:** Tailwind `bg-blue-50 text-blue-700`.

### Chart palette (#107)

- **Also called:** categorical colors
- **What it is:** Distinct, equally weighted hues for data series in charts.
- **What it looks like / how it works:** Five distinct hues of similar brightness for data series, e.g. blue #537FEB, teal #029E72, amber #C46D01, red #D9525A, violet #A564D1, shown on a grouped bar chart. None stands out more than another.
- **Use when:** Charts with several categories or series.
- **In code:** shadcn `--chart-1` … `--chart-5`.

### Selection & highlight (#108)

- **Also called:** mark
- **What it is:** Background for selected text or highlighted search matches.
- **What it looks like / how it works:** Background colors behind text: a yellow highlight (#FDE68A) behind matched search words, and a light indigo (#C7D2FE) behind text the user has selected.
- **Use when:** Search matches, selected text, and highlighted terms.
- **In code:** `<mark>`; `::selection { background: … }`; Tailwind `selection:bg-yellow-200`.

## 8. Contrast, Themes & Effects

Readability rules, light and dark themes, gradients, and blends.

### Contrast ratio (#109)

- **Also called:** —
- **What it is:** Luminance ratio between text and background, from 1:1 to 21:1.
- **What it looks like / how it works:** A number comparing the brightness of text and background, from 1:1 (same color) to 21:1 (black on white). Examples on white: light grey #B0B5BE = 2.1:1 (fails), grey #6B7280 = 4.8:1 (passes), near-black #111827 = 17.7:1 (passes).
- **Use when:** Checking that text and icons are readable.
- **In code:** WCAG 2 formula; minimum 4.5:1 body text, 3:1 large text.

### WCAG AA (#110)

- **Also called:** —
- **What it is:** Accessibility baseline: 4.5:1 for body text, 3:1 for large text and UI.
- **What it looks like / how it works:** The common accessibility target. On white: #767676 body text (16 px) = 4.5:1, passes; #949494 large text (24 px) = 3.0:1, passes for large only; #A3A3A3 body text = 2.5:1, fails.
- **Use when:** The usual minimum for any product.
- **In code:** 4.5:1 normal text; 3:1 large text (24 px, or 18.66 px bold) and UI icons/borders.

### WCAG AAA (#111)

- **Also called:** —
- **What it is:** Enhanced level: 7:1 for body text and 4.5:1 for large text.
- **What it looks like / how it works:** The stricter level. On white: #595959 body text = 7.0:1, passes; #333333 = 12.6:1, passes; #767676 large text = 4.5:1, passes for large.
- **Use when:** Government, health, or high-accessibility products.
- **In code:** 7:1 normal text; 4.5:1 large text.

### Color-blind safe (#112)

- **Also called:** CVD-friendly
- **What it is:** Colors that stay distinct for color-blind users.
- **What it looks like / how it works:** Colors chosen to stay distinguishable for people with color-vision deficiency. Red #D7263D and green #3BA55C both turn into similar olive-browns (#8A7D37 and #988E61) under deuteranopia, so they fail. Blue #2563EB and orange #F59E0B stay distinct (#0064E8 and #D0B914).
- **Use when:** Charts and status colors; also add icons or labels, never color alone.
- **In code:** Prefer blue/orange pairs; simulate with browser dev tools.

### Dark mode (#113)

- **Also called:** dark theme
- **What it is:** Light text on dark surfaces, swapped by system setting or toggle.
- **What it looks like / how it works:** The same screen with dark colors: a light page (#F1F5F9) with white cards and dark text becomes a near-black page (#0B1120) with dark slate cards (#1E293B) and light text (#F1F5F9). A toggle switch turns indigo when on.
- **Use when:** Offering a low-light theme or following the system setting.
- **In code:** Tailwind `dark:bg-slate-900 dark:text-white`; `prefers-color-scheme`.

### Theme tokens (#114)

- **Also called:** light and dark values, light/dark tokens
- **What it is:** One token name, a different value per theme.
- **What it looks like / how it works:** Each token has a light and a dark value: --background #FFFFFF / #0B1120, --foreground #0F172A / #F1F5F9, --card #F8FAFC / #1E293B, --primary #4F46E5 / #818CF8. Switching themes swaps values; component code stays the same.
- **Use when:** Supporting light and dark themes cleanly.
- **In code:** `:root { --background: #fff } .dark { --background: #0B1120 }`.

### Forced colors (#115)

- **Also called:** high contrast mode
- **What it is:** OS mode that replaces your palette with a few system colors.
- **What it looks like / how it works:** When the user turns on a high-contrast mode, the OS replaces page colors with a few system colors: e.g. a black background, white text, yellow links, and cyan button text and borders. Custom backgrounds and shadows disappear.
- **Use when:** Testing accessibility; make sure borders and focus rings still show.
- **In code:** `@media (forced-colors: active)`; system colors `Canvas`, `CanvasText`, `LinkText`, `ButtonText`.

### Linear gradient (#116)

- **Also called:** —
- **What it is:** Colors blending along a straight line at a chosen angle.
- **What it looks like / how it works:** Colors blend smoothly along a straight line, e.g. from indigo (#6366F1) on the left to pink (#EC4899) on the right at 90°.
- **Use when:** Buttons, hero backgrounds, and borders that need energy.
- **In code:** `linear-gradient(90deg, #6366F1, #EC4899)`; Tailwind `bg-gradient-to-r from-indigo-500 to-pink-500`.

### Radial gradient (#117)

- **Also called:** —
- **What it is:** Colors radiating outward from a center point in a circle or ellipse.
- **What it looks like / how it works:** Colors spread outward from a center point in rings: pale yellow (#FDE68A) in the center, orange (#F97316), then dark brown (#7C2D12) at the edges, like a glowing sun.
- **Use when:** Spotlights, glows, and soft vignettes.
- **In code:** `radial-gradient(circle, #FDE68A, #F97316, #7C2D12)`.

### Conic gradient (#118)

- **Also called:** —
- **What it is:** Colors sweeping around a center like clock hands; pie charts and rings.
- **What it looks like / how it works:** Colors sweep around a center point like a clock hand. The PDF shows a full rainbow wheel and a progress ring: 72% of the ring filled in indigo, the rest pale, with "72%" in the middle.
- **Use when:** Pie charts, progress rings, and color wheels in pure CSS.
- **In code:** `conic-gradient(#4F46E5 0 72%, #A5B4FC 72% 100%)`.

### Mesh gradient (#119)

- **Also called:** aurora, blob gradient
- **What it is:** Several soft color blobs blended freely across a surface.
- **What it looks like / how it works:** Several large, soft, blurry color blobs (violet, sky blue, pink, amber) melting into each other across a pale background, with no clear direction, like an aurora.
- **Use when:** Modern hero backgrounds and decorative panels.
- **In code:** Several layered `radial-gradient()`s, or big blurred shapes (`blur-3xl`).

### Gradient text (#120)

- **Also called:** —
- **What it is:** Text filled with a gradient by clipping the background to the glyphs.
- **What it looks like / how it works:** The letters of a word are filled with a gradient instead of a flat color, e.g. "Gradient" running from indigo (#4F46E5) through pink (#DB2777) to amber (#F59E0B).
- **Use when:** Hero headlines and highlighted words.
- **In code:** Tailwind `bg-gradient-to-r from-indigo-600 to-amber-500 bg-clip-text text-transparent`.

### Duotone (#121)

- **Also called:** —
- **What it is:** Image remapped to two colors, shadows in one and highlights in another.
- **What it looks like / how it works:** A photo reduced to two colors: dark areas become one color (navy #1E1B4B) and light areas another (pink #F472B6), with blends between.
- **Use when:** Giving mixed photos a consistent brand look.
- **In code:** `grayscale` image plus a color layer with `mix-blend-mode: multiply`/`screen`; or an SVG filter.

### Image overlay (#122)

- **Also called:** scrim
- **What it is:** Dark or tinted layer over a photo so text on top stays readable.
- **What it looks like / how it works:** A dark gradient laid over the bottom of a photo, transparent at the top and about 70% black at the bottom, so white text on top ("Coastal trails / 12 routes · 3 days") stays readable.
- **Use when:** Text on top of images.
- **In code:** Tailwind `bg-gradient-to-t from-black/70 to-transparent`.

### Blend mode (#123)

- **Also called:** mix-blend-mode
- **What it is:** How a layer’s colors combine with what is below, e.g. multiply.
- **What it looks like / how it works:** How a layer's colors combine with the layer below. With multiply, three overlapping circles (cyan, pink, yellow) produce darker colors where they overlap, like overlapping colored inks; screen does the opposite and lightens.
- **Use when:** Duotones, textures, and overlapping graphic shapes.
- **In code:** `mix-blend-mode: multiply`; Tailwind `mix-blend-multiply`, `mix-blend-screen`.

### Colored glow (#124)

- **Also called:** colored shadow
- **What it is:** Soft shadow tinted with the element’s own color.
- **What it looks like / how it works:** A soft blurred shadow in the element's own color instead of grey, e.g. an indigo "Launch" button on a dark navy background surrounded by a faint indigo glow.
- **Use when:** Highlighting a key button or card, especially on dark backgrounds.
- **In code:** Tailwind `shadow-lg shadow-indigo-500/50`; `box-shadow: 0 8px 30px rgb(99 102 241 / .5)`.

## 9. Mood Words

Style adjectives translated into concrete type and color choices.

### Minimal (#125)

- **Also called:** —
- **What it is:** Lots of white space, one typeface, one quiet accent, nothing extra.
- **What it looks like / how it works:** A white page with a thin grey border, a light-weight headline ("Less, but better.") in near-black, a small grey nav line, and lots of empty space. Palette: white #FFFFFF, light grey #E5E5E5, black #111111, one blue accent #2563EB.
- **Use when:** Clean, quiet, content-first products.
- **In code:** One sans font, light weights, 1 accent color, generous spacing.

### Editorial (#126)

- **Also called:** magazine
- **What it is:** Serif display headlines, columns, thin rules, warm paper tones.
- **What it looks like / how it works:** Warm paper background (#F6F1E7), a small rust-colored kicker ("ESSAY · NO. 14"), a large serif headline ("The Long Read") in near-black (#1C1917), three narrow text columns, and thin rules. Accent rust #9A3412, grey #A8A29E.
- **Use when:** Magazines, blogs, and long-form publishing.
- **In code:** Serif display (e.g. Playfair) + cream background + 1 px rules.

### Brutalist (#127)

- **Also called:** neo-brutalism
- **What it is:** Raw thick borders, hard offset shadows, mono type, loud flat color.
- **What it looks like / how it works:** A bright yellow background (#FDE047), a white box with a thick black border and a solid black shadow offset down-right, big black monospace text "BUILD IT RAW.", and a pink (#FF5C8A) "CLICK" button with its own hard black shadow.
- **Use when:** Bold, attention-grabbing, indie or anti-corporate brands.
- **In code:** `border-4 border-black shadow-[6px_6px_0_#000]`, mono font, flat bright colors.

### Playful (#128)

- **Also called:** —
- **What it is:** Rounded type, bright candy colors, pill shapes, and bouncy blobs.
- **What it looks like / how it works:** A light peach background (#FFF7ED) with soft yellow and mint circles, a rounded purple headline ("Let's play!") in a bubbly font (Fredoka), a pink pill button and an outlined purple pill. Palette: purple #7C3AED, pink #F472B6, yellow #FDE68A, mint #34D399.
- **Use when:** Kids, games, casual consumer apps.
- **In code:** `rounded-full` buttons, Fredoka or similar rounded font, bright candy colors.

### Premium (#129)

- **Also called:** luxury
- **What it is:** Black or deep tones, gold accents, refined serif, generous tracking.
- **What it looks like / how it works:** A near-black background (#0C0A09), "MAISON" in widely spaced gold (#C8A96A) serif capitals, an italic serif tagline in off-white (#F5F5F4), and a thin gold-outlined "DISCOVER" button.
- **Use when:** Luxury, fashion, and high-end products.
- **In code:** Black + gold, refined serif, wide letter spacing, thin lines.

### Technical (#130)

- **Also called:** developer, engineering
- **What it is:** Mono type, visible grids, dark slate, one sharp signal color.
- **What it looks like / how it works:** A dark slate background (#0F172A) with a faint grid, monospace text like "$ deploy --prod" in cyan (#22D3EE) and log lines in grey (#94A3B8).
- **Use when:** Developer tools, APIs, infrastructure products.
- **In code:** Mono font, visible grid, dark slate + one cyan signal color.

### Corporate (#131)

- **Also called:** enterprise
- **What it is:** Navy and white, a sturdy sans, strict grid, predictable layout.
- **What it looks like / how it works:** A white page with a navy (#1E3A8A) top bar holding the logo "Northwind" and links, a solid sans headline "Trusted by 4,000 teams", and three equal cards in a strict grid. Palette: navy, blue #3B82F6, off-white #F8FAFC, near-black #0F172A.
- **Use when:** B2B, finance, enterprise software.
- **In code:** Navy + white, Inter, 8 px grid, conventional layout.

### Retro (#132)

- **Also called:** vintage, 70s
- **What it is:** Warm 70s palette, chunky slab or script type, stripes and badges.
- **What it looks like / how it works:** A cream background (#FBEFD5) with three horizontal stripes of orange (#E76F2E), mustard (#F2A541), and teal (#2A9D8F), a brown script headline "Groovy", and a chunky slab-serif subtitle "SUMMER SOUNDS".
- **Use when:** Nostalgic, music, food, or event brands.
- **In code:** Orange + mustard + teal, slab (Arvo) or script (Pacifico) type, stripes.

### Organic (#133)

- **Also called:** natural, earthy
- **What it is:** Sage and clay tones, soft curves, humanist serif, paper texture.
- **What it looks like / how it works:** An off-white paper background (#F4F1EA) with soft sage (#C9D5B5) and clay (#E8C7A8) circles at the corners, a humanist serif headline "Rooted in care" in dark olive (#3F4A2F), and a rounded green (#6B8F5E) "Explore" button.
- **Use when:** Wellness, skincare, food, sustainability brands.
- **In code:** Sage + clay, Lora serif, soft curves.

### Futuristic (#134)

- **Also called:** sci-fi, neon
- **What it is:** Near-black base, neon gradients and glows, wide geometric type.
- **What it looks like / how it works:** A near-black background (#05060F) with violet and cyan glow blobs, a wide geometric word "HYPERION" filled with a cyan → purple → pink gradient, and a pill "Enter" button with a purple outline and glow.
- **Use when:** AI, crypto, gaming, and sci-fi products.
- **In code:** Dark + neon gradients and glows, Space Grotesk, wide tracking.

### Friendly (#135)

- **Also called:** approachable
- **What it is:** Rounded geometric sans, soft warm hues, big radii, plain words.
- **What it looks like / how it works:** A pale blue background (#EEF4FF) with a white card with large rounded corners, an orange avatar circle, "Hi Sam!" in a rounded geometric font (Poppins), a soft blue progress bar, and a rounded blue (#3B82F6) "Let's go" button.
- **Use when:** Consumer apps, onboarding, friendly SaaS.
- **In code:** Poppins, soft hues, `rounded-2xl`, plain wording.

### Bold (#136)

- **Also called:** high impact
- **What it is:** Huge heavy type, two high-contrast colors, big blocks of solid color.
- **What it looks like / how it works:** A solid red background (#EF233C) with huge heavy black text "GO BIG" and white "OR GO HOME." in a very heavy font (Archivo Black). Only red, black, and white.
- **Use when:** Campaigns, sports, posters, bold statements.
- **In code:** Archivo Black (or similar), 2–3 high-contrast colors, huge sizes.

### Calm (#137)

- **Also called:** serene
- **What it is:** Soft desaturated blues and greens, airy spacing, light weights.
- **What it looks like / how it works:** A pale blue-green background (#EEF5F6) with soft overlapping circles, a light-weight headline "Breathe in." in deep teal-grey (#2F4F57), a softer subtitle, and a muted teal (#7FA7AE) rounded "Begin" button.
- **Use when:** Meditation, health, and wellbeing apps.
- **In code:** Soft teal, light font weights, airy spacing.

### Cozy (#138)

- **Also called:** warm and homey, homey
- **What it is:** Warm creams and browns, rounded serif, soft shadows, low contrast.
- **What it looks like / how it works:** A warm cream background (#FBF3E8) with a softly shadowed card, a rounded serif title "Sunday soup" in cocoa brown (#5C3D2E), a warm brown (#A0522D) "Cook this" button, and low overall contrast.
- **Use when:** Recipes, home, hospitality, and comfort brands.
- **In code:** Cream + cocoa, Lora serif, `shadow-sm`.

### Monochrome (#139)

- **Also called:** black & white
- **What it is:** Only black, white, and greys; contrast and type do all the work.
- **What it looks like / how it works:** A layout split into a black half (#0A0A0A) with "Black" in white and a white half with "White" in black, in a very heavy sans, plus a row of grey swatches (#262626, #525252, #A3A3A3, #E5E5E5). No hue at all.
- **Use when:** Photography, fashion, and type-driven designs.
- **In code:** `neutral-950` + white, no accent hue.

### Glassy (#140)

- **Also called:** glassmorphism
- **What it is:** Frosted translucent panels over colorful blurred backgrounds.
- **What it looks like / how it works:** A colorful gradient background (indigo → pink → amber) with blurred cyan and purple circles, and a frosted, semi-transparent white panel on top with a thin white border showing "Balance $12,480" in white.
- **Use when:** Modern fintech, OS-style, or media UIs over vivid backgrounds.
- **In code:** Tailwind `backdrop-blur-md bg-white/20 border border-white/30`.

## Alias index

Every alias, A to Z, with the term it means. Look up the user's wording here when it is not a term heading.

- 50–950 ramp → Color scale (#085)
- 70s → Retro (#132)
- accent → Brand roles (#087)
- aperture → Counter (#009)
- approachable → Friendly (#135)
- aurora → Mesh gradient (#119)
- balanced wrap → Text balance (#054)
- baseline grid → Vertical rhythm (#024)
- black & white → Monochrome (#139)
- blob gradient → Mesh gradient (#119)
- blockquote → Pull quote (#051)
- body font → Text face (#033)
- card → Surface (#096)
- categorical colors → Chart palette (#107)
- caution → Warning (#104)
- character vs glyph → Glyph (#010)
- colored shadow → Colored glow (#124)
- color mixing → color-mix() (#076)
- color temperature → Warm vs cool (#072)
- cool greys → Tinted neutrals (#084)
- CVD-friendly → Color-blind safe (#112)
- dark theme → Dark mode (#113)
- desaturated → Muted (#090)
- destructive → Danger (#105)
- developer → Technical (#130)
- Display P3 → Wide gamut (#074)
- divider → Border (#100)
- earthy → Organic (#133)
- Egyptian → Slab serif (#034)
- engineering → Technical (#130)
- enterprise → Corporate (#131)
- error → Danger (#105)
- fallback stack → Font stack (#030)
- family vs file → Typeface vs font (#029)
- field border → Input (#101)
- fixed-width → Monospace (#007)
- focus ring → Ring (#102)
- @font-face → Web font (#039)
- font size scale → Type scale (#013)
- foreground pair → On-color (#099)
- form label → Label (#050)
- glassmorphism → Glassy (#140)
- global vs alias tokens → Primitive vs semantic (#094)
- H1–H6 → Heading levels (#045)
- handwritten → Script (#036)
- headline font → Display face (#032)
- high contrast mode → Forced colors (#115)
- high impact → Bold (#136)
- homey → Cozy (#138)
- hue-saturation-lightness → HSL (#065)
- initial → Drop cap (#059)
- intro paragraph → Lead (#047)
- kicker → Eyebrow (#046)
- layers → Surface elevation (#097)
- leading → Line height (#018)
- lede → Lead (#047)
- light and dark values → Theme tokens (#114)
- light/dark tokens → Theme tokens (#114)
- line length → Measure (#025)
- luminance → Perceptual lightness (#073)
- luxury → Premium (#129)
- magazine → Editorial (#126)
- mark → Selection & highlight (#108)
- mix-blend-mode → Blend mode (#123)
- native font stack → System font (#031)
- natural → Organic (#133)
- neo-brutalism → Brutalist (#127)
- neon → Futuristic (#134)
- neutral notice → Info (#106)
- neutral scale → Grey ramp (#083)
- opacity → Alpha (#075)
- opsz → Optical size (#026)
- overline → Eyebrow (#046)
- paragraph → Body text (#048)
- perceptual color → OKLCH (#066)
- popover → Surface (#096)
- positive → Success (#103)
- pretty wrap → Text pretty (#055)
- primary → Brand roles (#087)
- ratio scale → Modular scale (#014)
- rectangle harmony → Tetradic (#082)
- relative units → rem vs em (#016)
- responsive type → Fluid type (#017)
- sans → Sans-serif (#006)
- saturated → Vibrant (#091)
- sci-fi → Futuristic (#134)
- scrim → Image overlay (#122)
- secondary → Brand roles (#087)
- serene → Calm (#137)
- serif typeface → Serif (#005)
- square harmony → Tetradic (#082)
- subtle → Muted (#098)
- synthesized styles → Faux bold & italic (#044)
- text-box trim → Leading trim (#027)
- text decoration → Underline offset (#060)
- text figures → Oldstyle figures (#041)
- text-overflow: ellipsis → Truncation (#057)
- tnum → Tabular numbers (#040)
- tracking → Letter spacing (#019)
- transparency → Alpha (#075)
- uppercase → All caps (#043)
- value → Lightness (#063)
- vintage → Retro (#132)
- warm and homey → Cozy (#138)
- warm greys → Tinted neutrals (#084)

---

Typography & Color Dictionary, Markdown companion to `typography-color-dictionary.pdf`. 140 entries in 9 sections. By @tolewis (https://x.com/tolewis).
