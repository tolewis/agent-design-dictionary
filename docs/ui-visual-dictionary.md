---
title: "UI Visual Dictionary"
author: "@tolewis"
author_url: "https://x.com/tolewis"
companion_to: "ui-visual-dictionary.pdf"
entries: 156
sections: 9
---

# UI Visual Dictionary

By @tolewis (https://x.com/tolewis)

This file lists 156 standard names for screen layouts, components, states, styling, and motion. It is the shared vocabulary for asking a coding model to build a user interface.

The PDF shows a small picture of each item. This file says the same thing in words, so an agent without vision can follow it. When a user says "put a toast bottom-right" or "make it a bento grid," look the phrase up here and build what the entry describes.

## How to use this file

- Match the user's words to a term heading or to an entry's **Also called** line. Treat every alias as the same thing as the term.
- If the wording is not a heading, look it up in the **Alias index** at the end.
- **What it looks like / how it works** replaces the PDF picture. You do not need the PDF.
- **In code** gives a typical way to build the item. It is a starting point, not the only way.
- Entry numbers (#001…) match the tile numbers in the PDF.

## Contents

1. [Page Layout & Structure](#1-page-layout--structure) (#001–#028, 28 entries)
2. [Navigation](#2-navigation) (#029–#044, 16 entries)
3. [Inputs & Controls](#3-inputs--controls) (#045–#060, 16 entries)
4. [Containers & Overlays](#4-containers--overlays) (#061–#076, 16 entries)
5. [Data Display](#5-data-display) (#077–#092, 16 entries)
6. [Feedback & States](#6-feedback--states) (#093–#108, 16 entries)
7. [Visual Styling](#7-visual-styling) (#109–#124, 16 entries)
8. [Interaction & Motion](#8-interaction--motion) (#125–#140, 16 entries)
9. [Spacing & Layout Vocabulary](#9-spacing--layout-vocabulary) (#141–#156, 16 entries)
10. [Alias index](#alias-index)

## 1. Page Layout & Structure

The skeleton of a screen: regions, grids, and how content is framed.

### Header (#001)

- **Also called:** page header, top bar
- **What it is:** Top region of a page holding logo, title, and global actions.
- **What it looks like / how it works:** A full-width strip across the top of the page, usually 56–80 px tall. The logo sits at the left, page title or navigation in the middle, and account or global actions (search, sign in, avatar) at the right.
- **Use when:** Every page needs a consistent top identity and global actions.
- **In code:** `<header>`; often `sticky top-0` with a bottom border.

### Footer (#002)

- **Also called:** page footer, site footer
- **What it is:** Bottom region with secondary links, legal text, and contact info.
- **What it looks like / how it works:** A full-width block at the very bottom of the page, often on a darker or muted background. It holds columns of small links, a copyright line, legal links, and social icons.
- **Use when:** You need a place for secondary links, legal text, and contact info.
- **In code:** `<footer>`; a multi-column grid of link lists over a copyright row.

### Navbar (#003)

- **Also called:** top app bar
- **What it is:** Horizontal bar of primary navigation links across the top.
- **What it looks like / how it works:** A horizontal bar across the top: logo at the left, a row of 3–6 text links in the middle or right, and often a button such as "Sign up" at the far right. On small screens the links collapse into a hamburger menu.
- **Use when:** The site has a handful of top-level destinations.
- **In code:** `<nav>` inside `<header>`; MUI `AppBar`, shadcn `NavigationMenu`.

### Sidebar (#004)

- **Also called:** side panel
- **What it is:** Vertical column beside main content for navigation or tools.
- **What it looks like / how it works:** A tall vertical column, usually 200–280 px wide, running down the left (sometimes right) edge beside the main content. It holds a stack of navigation links or tool panels and scrolls separately from the content.
- **Use when:** An app has many sections or needs persistent tools beside the work area.
- **In code:** `<aside>`; `grid-template-columns: 240px 1fr`.

### Hero (#005)

- **Also called:** hero section, hero banner, jumbotron
- **What it is:** Large opening banner with headline, subtext, and a call to action.
- **What it looks like / how it works:** The first large block of a landing page, often full width and taller than the screen's first half. It has a big headline, one or two lines of supporting text, one or two buttons, and often an image or product screenshot beside or below.
- **Use when:** A page has to make its main pitch right away.
- **In code:** `<section>` with `text-5xl` headline and a primary button.

### Container (#006)

- **Also called:** wrapper, content container
- **What it is:** Centered wrapper that caps content width and adds side padding.
- **What it looks like / how it works:** An invisible box centered on the page with a maximum width (often 1200–1280 px) and side padding (16–32 px). Content inside never stretches wider than that, so it leaves equal empty margins on wide screens.
- **Use when:** Content should not stretch across very wide screens.
- **In code:** Tailwind `container mx-auto px-4` or `max-w-7xl mx-auto`.

### Grid (#007)

- **Also called:** 12-column grid
- **What it is:** Invisible columns that align content; items span N columns.
- **What it looks like / how it works:** The page width is divided into equal invisible columns, usually 12, with fixed gaps between them. Each element spans a whole number of columns, for example a 4-column card three times across, or an 8 + 4 split.
- **Use when:** Many blocks need to line up consistently across the page.
- **In code:** `display: grid; grid-template-columns: repeat(12, 1fr)`; `col-span-4`.

```text
[ 4 cols ][ 4 cols ][ 4 cols ]
[      8 cols      ][ 4 cols ]
```

### Columns (#008)

- **Also called:** multi-column
- **What it is:** Content divided side-by-side into equal or weighted vertical tracks.
- **What it looks like / how it works:** Content split into side-by-side vertical tracks, such as two equal halves, three equal thirds, or a wide-plus-narrow pair. Each track holds its own stack of content.
- **Use when:** Related blocks should be read side by side.
- **In code:** `grid-cols-2`, `grid-cols-3`, or `display: flex` with set widths.

### Gutter (#009)

- **Also called:** —
- **What it is:** Fixed gap between grid columns that keeps content from touching.
- **What it looks like / how it works:** The empty strip between two columns of a grid, a fixed width such as 16 or 24 px. It runs the full height of the grid, so columns never touch.
- **Use when:** Grid items need consistent breathing room between them.
- **In code:** `gap: 24px` / Tailwind `gap-6`.

### Bento grid (#010)

- **Also called:** bento layout, bento box grid
- **What it is:** Mosaic of rounded tiles in mixed sizes, like a bento box.
- **What it looks like / how it works:** A grid of rounded rectangle tiles of mixed sizes that fit together into a solid block: one big tile takes 2×2 cells, others are wide (2×1), tall (1×2), or small (1×1). Each tile shows one feature or stat.
- **Use when:** A feature overview should feel varied and visual, not a uniform list.
- **In code:** CSS Grid with `grid-auto-rows` and items using `col-span-2` / `row-span-2`.

```text
+---------+----+
|  big    | sm |
|  2x2    +----+
|         | sm |
+----+----+----+
| sm |  wide   |
+----+---------+
```

### Split view (#011)

- **Also called:** split pane
- **What it is:** Two resizable panes side by side, separated by a divider.
- **What it looks like / how it works:** Two panes side by side filling the space, separated by a thin vertical divider with a small grip. Dragging the divider makes one pane wider and the other narrower.
- **Use when:** Users compare or work in two areas at once, such as code and preview.
- **In code:** `react-resizable-panels`; shadcn `ResizablePanelGroup`.

### Holy grail layout (#012)

- **Also called:** —
- **What it is:** Header, footer, and three columns: nav, main, aside.
- **What it looks like / how it works:** A header bar across the top and a footer bar across the bottom. Between them are three columns: navigation on the left, the wide main content in the middle, and an aside (related info) on the right.
- **Use when:** A classic content site needs nav, main content, and a side rail.
- **In code:** `grid-template-areas: "header header header" "nav main aside" "footer footer footer"`.

```text
+--------------------------+
|          header          |
+------+-----------+-------+
| nav  |   main    | aside |
+------+-----------+-------+
|          footer          |
+--------------------------+
```

### Masonry (#013)

- **Also called:** masonry grid, Pinterest layout
- **What it is:** Columns of variable-height items packed tightly, Pinterest-style.
- **What it looks like / how it works:** Several equal-width columns where each item keeps its own height, and items stack straight down each column with no row lines. Tall and short cards interlock like bricks, with no gaps left by uneven rows.
- **Use when:** Showing images or cards of very different heights, such as a photo wall.
- **In code:** CSS `columns: 3`; Masonry.js; `react-masonry-css`.

### Above the fold (#014)

- **Also called:** —
- **What it is:** Content visible on first load, before any scrolling.
- **What it looks like / how it works:** The top part of the page that is visible as soon as it loads, before any scrolling. Picture a horizontal line at the bottom edge of the screen: everything above it is above the fold.
- **Use when:** Deciding what must be seen first: headline, main action, key value.
- **In code:** Size the hero to about `min-h-[80vh]`; keep the primary button inside it.

### Sticky (#015)

- **Also called:** position: sticky
- **What it is:** Scrolls normally, then pins to an edge once it reaches it.
- **What it looks like / how it works:** The element scrolls with the page like normal until it reaches a set edge (such as the top), then stays pinned there while the content beneath keeps scrolling. It unpins when its parent scrolls out of view.
- **Use when:** Headers, table headers, or sidebars should stay reachable while scrolling.
- **In code:** `position: sticky; top: 0`.

### Fixed (#016)

- **Also called:** position: fixed
- **What it is:** Stays put relative to the viewport while the page scrolls.
- **What it looks like / how it works:** The element is pinned to a spot in the browser window, such as the bottom-right corner, and never moves when the page scrolls. It is taken out of the page flow, so other content can slide under it.
- **Use when:** Chat launchers, cookie bars, or floating buttons must always be visible.
- **In code:** `position: fixed; bottom: 16px; right: 16px`.

### Z-index (#017)

- **Also called:** layering
- **What it is:** Stacking order deciding which overlapping element appears on top.
- **What it looks like / how it works:** When elements overlap, the one with the higher z-index is drawn on top. Picture a stack of cards: a modal (high number) covers a header (middle), which covers page content (low).
- **Use when:** Menus, modals, or tooltips appear hidden behind other content.
- **In code:** `z-index: 50`; Tailwind `z-50`. Only works on positioned elements.

### Whitespace (#018)

- **Also called:** negative space
- **What it is:** Intentional empty space that groups, separates, and lets designs breathe.
- **What it looks like / how it works:** Deliberate empty space around and between elements: wide margins, generous padding, and gaps between sections. More space around a group makes it read as one unit and makes the layout feel calm.
- **Use when:** A layout feels cramped or groups are hard to tell apart.
- **In code:** Larger padding and gap values, e.g. `py-24` between sections.

### Viewport (#019)

- **Also called:** —
- **What it is:** Visible area of the browser window or screen at any moment.
- **What it looks like / how it works:** The rectangle of the browser window or device screen that is visible right now. Its width and height change when the window is resized or the phone is rotated.
- **Use when:** Sizing things relative to the screen, or setting up mobile behavior.
- **In code:** `100vw`, `100vh`/`100dvh`; `<meta name="viewport" content="width=device-width, initial-scale=1">`.

### Breakpoint (#020)

- **Also called:** —
- **What it is:** Screen width where the layout switches, e.g. sm, md, lg.
- **What it looks like / how it works:** A set screen width where the layout changes, for example one column below 768 px and three columns above it. Common names: sm 640, md 768, lg 1024, xl 1280 px (Tailwind defaults).
- **Use when:** A layout must adapt between phone, tablet, and desktop.
- **In code:** `@media (min-width: 768px)`; Tailwind `md:grid-cols-3`.

### App shell (#021)

- **Also called:** —
- **What it is:** Persistent frame (top bar plus nav) that wraps every screen.
- **What it looks like / how it works:** The frame that stays the same on every screen of an app: a top bar and a side or bottom navigation. Only the content area inside the frame changes when you move between pages.
- **Use when:** Building a multi-page app with persistent navigation.
- **In code:** A root layout component (Next.js `app/layout.tsx`) wrapping `{children}`.

### Master–detail (#022)

- **Also called:** list–detail
- **What it is:** List on one side; selecting an item shows its details beside it.
- **What it looks like / how it works:** A list of items fills a narrow left pane; the item you select is highlighted, and its full details show in a wider pane to the right. On phones the two become separate screens: tap an item to open its detail.
- **Use when:** Browsing many records and viewing one at a time, like email.
- **In code:** Two-pane grid `grid-cols-[320px_1fr]` with selected-item state.

### Full-bleed (#023)

- **Also called:** —
- **What it is:** Element that stretches edge to edge, ignoring the content container.
- **What it looks like / how it works:** An element, such as a photo or colored band, that stretches from the left edge of the screen to the right edge, even though the text around it sits inside a narrower centered container.
- **Use when:** Images or section backgrounds should feel immersive.
- **In code:** Place it outside the container, or use `w-screen` with negative margins.

### Dashboard (#024)

- **Also called:** admin dashboard, analytics dashboard
- **What it is:** At-a-glance overview combining KPI cards, charts, and tables.
- **What it looks like / how it works:** A screen with a row of small KPI cards (number plus trend) along the top, charts in a grid below, and often a table at the bottom. Usually inside an app shell with a sidebar.
- **Use when:** People need an at-a-glance overview of many metrics.
- **In code:** CSS Grid of cards; chart library such as Recharts.

### Toolbar (#025)

- **Also called:** action bar, button bar
- **What it is:** Row of related action buttons, often grouped with separators.
- **What it looks like / how it works:** A horizontal row of small icon or text buttons for related actions, such as bold, italic, and underline, grouped with thin vertical separator lines. It usually sits above the content it acts on.
- **Use when:** Several related actions apply to one area, such as an editor or a table.
- **In code:** `role="toolbar"`; shadcn `ToggleGroup`; Radix `Toolbar`.

### Safe area (#026)

- **Also called:** —
- **What it is:** Screen region clear of notches, rounded corners, and home indicators.
- **What it looks like / how it works:** The inner area of a phone screen that is not covered by the camera notch, rounded corners, status bar, or home indicator bar. Content is padded inward so nothing important sits under those parts.
- **Use when:** Building for phones with notches or edge-to-edge screens.
- **In code:** `padding: env(safe-area-inset-top)`; React Native `SafeAreaView`.

### Scroll container (#027)

- **Also called:** overflow
- **What it is:** Box with its own scrollbar when content exceeds its height.
- **What it looks like / how it works:** A box with a fixed height whose content is taller than the box, so it gets its own scrollbar. The box scrolls on its own while the rest of the page stays still.
- **Use when:** A list, panel, or table must fit a fixed area.
- **In code:** `overflow-y: auto; max-height: 400px`.

### Section (#028)

- **Also called:** band
- **What it is:** Full-width horizontal band that groups one topic of a page.
- **What it looks like / how it works:** A full-width horizontal band of the page about one topic, such as features, testimonials, or pricing. Sections are stacked vertically, often with alternating background colors and generous top and bottom padding.
- **Use when:** A long page needs to be broken into clear topics.
- **In code:** `<section>` with `py-16` or more, content in a container.

## 2. Navigation

How people move between screens, sections, and states.

### Tabs (#029)

- **Also called:** —
- **What it is:** Switch between peer views in the same context; one active.
- **What it looks like / how it works:** A row of labels across the top of a panel. The active tab is marked with an underline or filled background, and only its panel's content shows below. Clicking another tab swaps the content in place.
- **Use when:** Switching between a few peer views of the same thing.
- **In code:** shadcn/Radix `Tabs`; `role="tablist"`.

### Breadcrumbs (#030)

- **Also called:** —
- **What it is:** Trail of parent pages showing where you are in the hierarchy.
- **What it looks like / how it works:** A single line of links near the top of the page showing the path to the current page, separated by slashes or chevrons, e.g. `Home > Products > Shoes`. The last item is the current page and is not a link.
- **Use when:** Content is nested in a hierarchy several levels deep.
- **In code:** `<nav aria-label="breadcrumb">`; shadcn `Breadcrumb`.

### Pagination (#031)

- **Also called:** —
- **What it is:** Numbered page controls for moving through long result sets.
- **What it looks like / how it works:** A row of numbered page buttons, usually under a list or table, e.g. `< 1 2 [3] 4 5 … 20 >`. The current page is highlighted, and previous and next arrows sit at each end.
- **Use when:** Results are too many for one page and users jump between pages.
- **In code:** shadcn `Pagination`; MUI `Pagination`.

### Stepper (#032)

- **Also called:** wizard steps
- **What it is:** Numbered progress through a multi-step flow like checkout.
- **What it looks like / how it works:** A horizontal row of numbered circles joined by a line, each with a label such as Cart, Shipping, Payment, Review. Completed steps show a check mark, the current step is highlighted, and future steps are greyed.
- **Use when:** A task has several ordered steps, like checkout or onboarding.
- **In code:** MUI `Stepper`; a custom list with step state.

```text
(✓)───(2)───( 3 )───( 4 )
Cart  Ship  Pay    Review
```

### Hamburger menu (#033)

- **Also called:** —
- **What it is:** Three-line icon that opens hidden navigation on small screens.
- **What it looks like / how it works:** An icon of three stacked horizontal lines, usually in a top corner. Tapping it opens a menu or a drawer that slides in from the side with the navigation links.
- **Use when:** Navigation must be hidden on small screens.
- **In code:** A button with `aria-expanded` that toggles a drawer; lucide `Menu` icon.

### Mega menu (#034)

- **Also called:** —
- **What it is:** Large dropdown panel showing many grouped links at once.
- **What it looks like / how it works:** A wide panel that drops down from a top navigation item, often as wide as the page. It shows many links grouped into columns with headings, sometimes with icons, descriptions, or a featured image.
- **Use when:** A large site has many destinations under a top-level menu.
- **In code:** shadcn `NavigationMenu` with a multi-column content panel.

### Command palette (#035)

- **Also called:** ⌘K menu, command menu, Cmd+K
- **What it is:** Searchable keyboard-launched list of every action and page.
- **What it looks like / how it works:** A centered floating box over a dimmed page, opened by a shortcut such as ⌘K or Ctrl+K. It has a search field at the top and a filtered list of actions and pages below; arrow keys move the highlight and Enter runs the item.
- **Use when:** Power users want fast keyboard access to everything.
- **In code:** `cmdk`; shadcn `Command` inside a `Dialog`.

### Bottom navigation (#036)

- **Also called:** tab bar
- **What it is:** Persistent row of 3–5 icon tabs at the bottom of mobile screens.
- **What it looks like / how it works:** A bar fixed along the bottom of a phone screen with 3–5 equal slots, each an icon with a short label. The current section's icon is filled or colored.
- **Use when:** A mobile app has a few top-level sections.
- **In code:** React Native tab navigator; MUI `BottomNavigation`.

### Segmented control (#037)

- **Also called:** button group
- **What it is:** Compact set of joined buttons choosing one of a few options.
- **What it looks like / how it works:** A single pill-shaped strip split into 2–5 joined segments, such as Day | Week | Month. The selected segment has a filled or raised background; picking one deselects the others.
- **Use when:** Switching between a few views or filters of the same content.
- **In code:** shadcn `ToggleGroup type="single"`; iOS `UISegmentedControl`.

### Navigation rail (#038)

- **Also called:** —
- **What it is:** Slim vertical strip of icons with labels for tablet and desktop.
- **What it looks like / how it works:** A slim vertical strip, about 72–80 px wide, down the left edge with a stack of icons, each with a tiny label under it. The current destination has a highlighted pill behind its icon.
- **Use when:** A tablet or desktop app has 3–7 destinations and needs to save width.
- **In code:** Material `NavigationRail`.

### Side nav (#039)

- **Also called:** nav drawer
- **What it is:** Vertical list of grouped sections and links in an app sidebar.
- **What it looks like / how it works:** A vertical list of navigation links in a left sidebar, grouped under small section headings, with icons. The current page's link is highlighted, and groups may collapse.
- **Use when:** An app or docs site has many pages in groups.
- **In code:** shadcn `Sidebar`; MUI `Drawer` with `List`.

### Search bar (#040)

- **Also called:** search field
- **What it is:** Text input with a magnifier icon for querying content.
- **What it looks like / how it works:** A rounded text box with a magnifying-glass icon at the left and placeholder text like "Search…". It may show a clear (×) button at the right and a dropdown of suggestions as you type.
- **Use when:** Users need to find content by typing.
- **In code:** `<input type="search">`; often with a debounced query.

### Table of contents (#041)

- **Also called:** scrollspy
- **What it is:** In-page section links that highlight as you scroll past them.
- **What it looks like / how it works:** A short list of links to the headings on the current page, usually in a right-hand column that stays in place as you scroll. The link for the section you are reading is highlighted and moves as you scroll.
- **Use when:** Long articles or docs pages need in-page navigation.
- **In code:** IntersectionObserver on headings to set the active link.

### Menubar (#042)

- **Also called:** —
- **What it is:** Desktop-style row of menus like File, Edit, View.
- **What it looks like / how it works:** A thin bar of text menus across the top of a desktop app: File, Edit, View, Help. Clicking a word opens a dropdown list of commands with their keyboard shortcuts shown at the right.
- **Use when:** A desktop-style app has many commands to organize.
- **In code:** shadcn/Radix `Menubar`.

### Link (#043)

- **Also called:** text link
- **What it is:** Inline clickable text, usually colored and underlined on hover.
- **What it looks like / how it works:** Clickable words inside a sentence, shown in the accent color and often underlined (always or on hover). Clicking takes you to another page or location.
- **Use when:** Navigating from within running text.
- **In code:** `<a href>`; Tailwind `text-blue-600 hover:underline`.

### Back button (#044)

- **Also called:** up navigation
- **What it is:** Top-left control returning to the previous or parent screen.
- **What it looks like / how it works:** A left-pointing arrow (often with the word "Back" or the parent screen's name) at the top-left of the screen. Tapping it returns to the previous or parent screen.
- **Use when:** A screen is nested below another and users need a way up.
- **In code:** `router.back()`; iOS navigation bar back button.

## 3. Inputs & Controls

Things people click, type into, toggle, and choose with.

### Primary button (#045)

- **Also called:** solid button, filled button, CTA button
- **What it is:** The single most important action on a screen, in brand color.
- **What it looks like / how it works:** A solid button filled with the brand color with white or high-contrast text, e.g. a blue "Save" button. There is usually only one per screen or form, and it is the most visible button.
- **Use when:** Marking the main action on a screen.
- **In code:** shadcn `<Button>` (default variant); MUI `variant="contained"`.

### Secondary button (#046)

- **Also called:** outline button, outlined button
- **What it is:** Lower-emphasis action beside a primary, often outlined or tinted.
- **What it looks like / how it works:** A button with a thin colored or grey outline and no fill (or a light tint), placed next to the primary button, e.g. "Cancel" beside "Save". It looks clearly less important than the primary.
- **Use when:** Offering an alternative action that should not compete with the main one.
- **In code:** shadcn `variant="outline"` or `"secondary"`; MUI `variant="outlined"`.

### Ghost button (#047)

- **Also called:** text button, link button, tertiary button
- **What it is:** Borderless, background-free button for tertiary actions.
- **What it looks like / how it works:** A button with no border and no background, just text or an icon in the accent or grey color. A faint background appears only on hover.
- **Use when:** Low-priority actions such as "Skip" or "Learn more".
- **In code:** shadcn `variant="ghost"` or `"link"`; MUI `variant="text"`.

### Switch (#048)

- **Also called:** toggle
- **What it is:** On/off control that applies immediately, like a light switch.
- **What it looks like / how it works:** A small pill-shaped track with a round knob. Off: the knob is at the left and the track is grey. On: the knob slides to the right and the track fills with color. The change takes effect immediately.
- **Use when:** Turning a setting on or off with immediate effect.
- **In code:** shadcn `Switch`; `role="switch"`.

### Checkbox (#049)

- **Also called:** —
- **What it is:** Square box for selecting zero, one, or many independent options.
- **What it looks like / how it works:** A small square box beside a label. When checked it fills with color and shows a check mark. Each box in a group is independent, so any number can be checked.
- **Use when:** Choosing several independent options, or agreeing to terms.
- **In code:** `<input type="checkbox">`; shadcn `Checkbox`.

### Radio group (#050)

- **Also called:** radio buttons
- **What it is:** Round options where exactly one choice can be selected.
- **What it looks like / how it works:** A vertical list of small circles each beside a label. The selected circle shows a filled dot in its center; selecting another moves the dot there, so only one is ever selected.
- **Use when:** Choosing exactly one of a few visible options.
- **In code:** `<input type="radio" name="…">`; shadcn `RadioGroup`.

### Select (#051)

- **Also called:** dropdown
- **What it is:** Closed field that opens a list to pick one value.
- **What it looks like / how it works:** A closed box showing the current value with a downward chevron at the right. Clicking opens a list of options below it; picking one closes the list and shows the choice in the box.
- **Use when:** Choosing one value from a list, especially more than about 5 options.
- **In code:** `<select>`; shadcn `Select`.

### Combobox (#052)

- **Also called:** autocomplete
- **What it is:** Text input plus filtered suggestions list; type to narrow choices.
- **What it looks like / how it works:** A text input that shows a dropdown list of matching suggestions as you type. The list narrows with each keystroke, and arrow keys plus Enter choose a suggestion.
- **Use when:** Picking from a long list where typing is faster than scrolling.
- **In code:** shadcn `Combobox` (Popover + Command); MUI `Autocomplete`.

### Slider (#053)

- **Also called:** range, range slider
- **What it is:** Drag a thumb along a track to choose a value or range. Not the same as a Carousel, which is also called a slider (#091).
- **What it looks like / how it works:** A horizontal track line with a round handle (thumb). The part of the track left of the thumb is filled with color. Dragging the thumb changes the value; a range slider has two thumbs with the filled part between them.
- **Use when:** Choosing an approximate value or range, like price or volume.
- **In code:** `<input type="range">`; shadcn `Slider`.

### Date picker (#054)

- **Also called:** calendar
- **What it is:** Field that opens a calendar grid for choosing a date.
- **What it looks like / how it works:** A date input with a small calendar icon. Clicking opens a popup month grid: a month and year header with previous and next arrows, a row of weekday letters, and a grid of day numbers. The chosen day is a filled circle.
- **Use when:** Users must enter a date and see it in calendar context.
- **In code:** shadcn `Calendar` in a `Popover`; `<input type="date">`.

### Text field (#055)

- **Also called:** input
- **What it is:** Single-line box for typing text, with a label above.
- **What it looks like / how it works:** A rectangular box with a thin border, a small label above it, and room for one line of text. When clicked, the border turns the accent color and a text cursor appears.
- **Use when:** Collecting a short piece of text such as a name or email.
- **In code:** `<label>` + `<input type="text">`; shadcn `Input`.

### Input adornment (#056)

- **Also called:** prefix, suffix
- **What it is:** Icons or text inside an input: leading search, trailing clear.
- **What it looks like / how it works:** Small icons or text placed inside the edges of a text field, such as a magnifier at the left, "$" before a price, ".com" after a domain, or a × clear button and an eye (show password) icon at the right.
- **Use when:** An input needs a unit, an icon, or a quick action inside it.
- **In code:** A relatively positioned wrapper with absolutely positioned icons and extra padding; MUI `InputAdornment`.

### Chips (#057)

- **Also called:** tag input
- **What it is:** Compact pills for entered values, filters, or choices; removable.
- **What it looks like / how it works:** Small rounded pills, each with a short text and often a small × to remove it. They sit in a row inside an input (entered tags or emails) or above a list (active filters), wrapping onto new lines.
- **Use when:** Showing several entered values or active filters compactly.
- **In code:** shadcn `Badge` with a remove button; MUI `Chip`.

### OTP input (#058)

- **Also called:** PIN, code input
- **What it is:** Row of single-digit boxes for one-time verification codes.
- **What it looks like / how it works:** A row of 4–6 separate small square boxes, each holding one digit. Typing fills a box and moves the cursor to the next one automatically; pasting a code fills all boxes.
- **Use when:** Entering a one-time verification code or PIN.
- **In code:** shadcn `InputOTP`; `autocomplete="one-time-code"`.

### Textarea (#059)

- **Also called:** multi-line input
- **What it is:** Resizable multi-line text box for longer messages or notes.
- **What it looks like / how it works:** A larger multi-line text box with a border, several lines tall, often with a small resize grip in the bottom-right corner. Text wraps onto new lines inside it.
- **Use when:** Collecting longer text such as comments or descriptions.
- **In code:** `<textarea rows="4">`; shadcn `Textarea`.

### Floating action button (#060)

- **Also called:** FAB
- **What it is:** Prominent round button floating over content for the main action.
- **What it looks like / how it works:** A round (or rounded square) button about 56 px across with a "+" or other icon, floating in the bottom-right corner above the content with a shadow. It stays in place while the content scrolls.
- **Use when:** A mobile screen has one main create action.
- **In code:** MUI `Fab`; `fixed bottom-4 right-4 rounded-full shadow-lg`.

## 4. Containers & Overlays

Surfaces that group content or float above the page.

### Card (#061)

- **Also called:** tile, panel
- **What it is:** Bounded surface grouping related content and actions about one subject.
- **What it looks like / how it works:** A rectangle with rounded corners and either a light border or a soft shadow, on a white or slightly raised background. Inside: often an image at the top, then a title, a line of text, and buttons or links at the bottom.
- **Use when:** Grouping one item's content so it can sit in a grid or list.
- **In code:** shadcn `Card` (`CardHeader`, `CardContent`, `CardFooter`).

### Modal (#062)

- **Also called:** dialog, popup, lightbox
- **What it is:** Window over a dimmed page that demands attention before continuing. The page behind is blocked until it closes.
- **What it looks like / how it works:** A white box centered on the screen with a title, content, and buttons (e.g. Cancel and Confirm) at the bottom right, often with a × in the top-right corner. The page behind is covered by a dark translucent layer and cannot be used until the box closes.
- **Use when:** The user must finish or dismiss something before continuing.
- **In code:** `<dialog>`; shadcn/Radix `Dialog`.

### Drawer (#063)

- **Also called:** sheet, side panel
- **What it is:** Panel that slides in from a screen edge over content.
- **What it looks like / how it works:** A tall panel that slides in from the left or right edge (or up from the bottom), covering part of the page, over a dimmed backdrop. It holds navigation, filters, or details and closes with a × or by clicking outside.
- **Use when:** Showing secondary content or navigation without leaving the page.
- **In code:** shadcn `Sheet` (`side="right"`); MUI `Drawer`.

### Bottom sheet (#064)

- **Also called:** —
- **What it is:** Mobile panel rising from the bottom edge, often with a grab handle.
- **What it looks like / how it works:** A panel that slides up from the bottom of a phone screen with rounded top corners and a short grey grab-handle bar at the top center. It can be dragged up to expand or down to dismiss.
- **Use when:** Showing options or details on mobile while keeping context.
- **In code:** `vaul` / shadcn `Drawer`; iOS `UISheetPresentationController`.

### Popover (#065)

- **Also called:** —
- **What it is:** Small anchored panel with interactive content, opened by a click.
- **What it looks like / how it works:** A small floating box attached to the button that opened it, with a little arrow pointing to that button. It holds interactive content, such as a short form or color picker, and closes when you click outside.
- **Use when:** Showing a small interactive panel next to its trigger.
- **In code:** shadcn/Radix `Popover`; Floating UI.

### Tooltip (#066)

- **Also called:** hover label, hint bubble
- **What it is:** Tiny hover label that explains an icon or control.
- **What it looks like / how it works:** A tiny dark rounded label with a few words of light text, appearing just above (or beside) an element while the pointer hovers over it or it has focus. It has no buttons and disappears when the pointer leaves.
- **Use when:** Explaining an icon-only button or a truncated value.
- **In code:** shadcn `Tooltip`; the HTML `title` attribute for the simplest case.

### Dropdown menu (#067)

- **Also called:** —
- **What it is:** List of actions that opens from a button, like an Options menu.
- **What it looks like / how it works:** A vertical list of actions that drops down under a button (often a "⋯" or chevron button), with a border and shadow. Each row is one action, sometimes with an icon and shortcut; dividers separate groups.
- **Use when:** Grouping several actions behind one button.
- **In code:** shadcn `DropdownMenu`.

### Context menu (#068)

- **Also called:** right-click menu
- **What it is:** Actions menu that appears at the pointer on right-click.
- **What it looks like / how it works:** The same kind of vertical action list as a dropdown, but it appears right at the mouse pointer when you right-click (or long-press) an item. Its actions apply to the item you clicked.
- **Use when:** Offering actions on a specific item without visible buttons.
- **In code:** shadcn `ContextMenu`; `oncontextmenu` handler.

### Accordion (#069)

- **Also called:** —
- **What it is:** Stacked headers that expand to reveal content, one section at a time.
- **What it looks like / how it works:** A vertical stack of header rows, each with a title and a chevron at the right. Clicking a header expands it to reveal its content below and turns the chevron; in single mode, opening one closes the others.
- **Use when:** Showing many sections (like FAQs) without a long page.
- **In code:** shadcn `Accordion type="single" collapsible`.

### Collapsible (#070)

- **Also called:** disclosure
- **What it is:** Single show/hide toggle that expands or collapses one region.
- **What it looks like / how it works:** One clickable header or "Show more" link with a chevron. Clicking it expands a hidden region directly below; clicking again collapses it.
- **Use when:** Hiding one optional block of content.
- **In code:** `<details><summary>`; shadcn `Collapsible`.

### Toast (#071)

- **Also called:** snackbar, notification toast
- **What it is:** Brief non-blocking message that pops up, then auto-dismisses.
- **What it looks like / how it works:** A small rounded box that slides in at a screen corner (often bottom-right or bottom-center) with a short message like "Saved", sometimes with an Undo button. It disappears on its own after a few seconds and does not block the page.
- **Use when:** Confirming an action briefly without interrupting the user.
- **In code:** `sonner` (`toast("Saved")`); MUI `Snackbar`.

### Banner (#072)

- **Also called:** announcement bar
- **What it is:** Full-width strip at the top with a site-wide message.
- **What it looks like / how it works:** A thin full-width colored strip across the very top of the site, above the header, with one line of text (and maybe a link and a × close button), e.g. "New: version 2.0 is live".
- **Use when:** Announcing something site-wide.
- **In code:** A full-width `<div role="region">` above `<header>`.

### Alert (#073)

- **Also called:** callout
- **What it is:** Inline colored box flagging info, warning, or error in context.
- **What it looks like / how it works:** A rectangular box inside the page content, tinted by its meaning (blue info, amber warning, red error, green success), with an icon at the left, a bold title, and a line of text.
- **Use when:** Flagging something important in context.
- **In code:** shadcn `Alert`; `role="alert"` for urgent messages.

### Alert dialog (#074)

- **Also called:** confirm dialog
- **What it is:** Modal asking to confirm a risky or destructive action.
- **What it looks like / how it works:** A small centered modal with a clear question ("Delete this project?"), a sentence about the consequences, and two buttons: Cancel and a red destructive button such as "Delete". Clicking outside does not close it.
- **Use when:** Confirming destructive or irreversible actions.
- **In code:** shadcn/Radix `AlertDialog`.

### Scrim (#075)

- **Also called:** backdrop, overlay
- **What it is:** Translucent dark layer behind an overlay that dims the page.
- **What it looks like / how it works:** A semi-transparent dark layer (black at about 40–60% opacity) that covers the whole page behind a modal or drawer. It dims the page, and clicking it usually closes the overlay.
- **Use when:** Focusing attention on an overlay.
- **In code:** `fixed inset-0 bg-black/50`; `::backdrop` for `<dialog>`.

### Hover card (#076)

- **Also called:** preview card
- **What it is:** Rich preview card shown when hovering a link or name.
- **What it looks like / how it works:** A rich floating card that appears after hovering a link or username for a moment: avatar, name, short bio, and stats. It disappears when the pointer leaves.
- **Use when:** Previewing a person or link without navigating.
- **In code:** shadcn/Radix `HoverCard`.

## 5. Data Display

Ways to present records, status, people, and numbers.

### Table (#077)

- **Also called:** data table
- **What it is:** Rows and columns of structured data with a header row.
- **What it looks like / how it works:** A grid of rows and columns with a bold header row naming each column. Rows are separated by thin lines or alternate light backgrounds (zebra stripes); numbers are usually right-aligned.
- **Use when:** Showing structured records to compare across fields.
- **In code:** `<table>`; shadcn `Table`.

### Data grid (#078)

- **Also called:** —
- **What it is:** Interactive table with sorting, filtering, selection, and resizable columns.
- **What it looks like / how it works:** A table with app-like controls: clickable column headers with sort arrows, filter inputs, a checkbox column for selecting rows, drag handles on column edges to resize, and pagination or virtual scrolling at the bottom.
- **Use when:** Users need to sort, filter, select, or edit large data sets.
- **In code:** TanStack Table; AG Grid; MUI `DataGrid`.

### List (#079)

- **Also called:** list item
- **What it is:** Vertical stack of rows, each with lead, text, and trailing parts.
- **What it looks like / how it works:** A vertical stack of rows separated by thin lines. Each row has a leading part (icon or avatar) at the left, a title with a smaller subtitle in the middle, and a trailing part (time, chevron, switch) at the right.
- **Use when:** Showing a set of similar items one per row.
- **In code:** `<ul>`/`<li>`; MUI `List` / `ListItem`.

### Avatar (#080)

- **Also called:** avatar group
- **What it is:** Round image or initials representing a person; may stack in groups.
- **What it looks like / how it works:** A small circle with a person's photo, or their initials on a colored background when there is no photo. In an avatar group, several circles overlap left to right with a white ring, ending in a "+3" circle.
- **Use when:** Representing people or accounts.
- **In code:** shadcn `Avatar` with `AvatarImage` and `AvatarFallback`.

### Badge (#081)

- **Also called:** count badge, counter
- **What it is:** Small dot or count on an icon or item signaling new items.
- **What it looks like / how it works:** A tiny circle or pill, usually red, pinned to the top-right corner of an icon (like a bell or inbox), containing a number such as "3". It may also be a plain dot with no number.
- **Use when:** Showing a count of new or unread items.
- **In code:** An absolutely positioned span at `-top-1 -right-1`; MUI `Badge`.

### Tag (#082)

- **Also called:** label, pill
- **What it is:** Short colored label that categorizes an item; often clickable.
- **What it looks like / how it works:** A short word or two in a small rounded rectangle or pill with a light tinted background and matching darker text, e.g. a green "Active" or blue "Design" label beside an item.
- **Use when:** Categorizing or labeling items at a glance.
- **In code:** shadcn `Badge`; `rounded-full px-2 text-xs`.

### Progress bar (#083)

- **Also called:** linear progress
- **What it is:** Horizontal bar showing how much of a task is complete.
- **What it looks like / how it works:** A thin horizontal track (grey) with a colored fill growing from the left. The filled length shows the percent complete, often with a "60%" label beside it.
- **Use when:** Showing progress of a task with a known amount of work.
- **In code:** `<progress value="60" max="100">`; shadcn `Progress`.

### Skeleton (#084)

- **Also called:** shimmer placeholder
- **What it is:** Grey placeholder shapes mimicking layout while content loads.
- **What it looks like / how it works:** Light grey blocks in the shapes of the coming content (a circle for an avatar, bars for lines of text, a rectangle for an image), shown while data loads. A soft lighter band often sweeps across them (shimmer).
- **Use when:** Loading content where the layout is known in advance.
- **In code:** shadcn `Skeleton`; `animate-pulse bg-muted rounded`.

### Spinner (#085)

- **Also called:** loading indicator
- **What it is:** Rotating ring showing work in progress of unknown length.
- **What it looks like / how it works:** A small circle outline with one colored arc that keeps rotating. It shows that something is happening but not how long it will take.
- **Use when:** Waiting for a short task of unknown length.
- **In code:** `animate-spin` on a ring icon (lucide `Loader2`); `role="status"`.

### Empty state (#086)

- **Also called:** zero state, blank slate
- **What it is:** What a screen shows when there is no data yet, with next step.
- **What it looks like / how it works:** A centered block in the middle of an otherwise empty area: a simple illustration or icon, a short heading like "No projects yet", one line of explanation, and a button such as "Create project".
- **Use when:** A list, search, or page has no data to show yet.
- **In code:** A centered flex column with icon, heading, text, and button.

### Stat card (#087)

- **Also called:** KPI card
- **What it is:** Card highlighting one key metric, its trend, and comparison.
- **What it looks like / how it works:** A small card with a label at the top ("Revenue"), one large number ("$48.2K"), and a small trend line below such as a green "▲ 12% vs last month", sometimes with a tiny sparkline.
- **Use when:** Highlighting one key metric on a dashboard.
- **In code:** A shadcn `Card` with a large `text-3xl` value and a delta line.

### Timeline (#088)

- **Also called:** activity feed
- **What it is:** Events in chronological order along a connecting line.
- **What it looks like / how it works:** A vertical line running down the left side with a small dot or icon at each event. Next to each dot are the event's text and its time, ordered newest-first or oldest-first.
- **Use when:** Showing a history of events or activity.
- **In code:** A list with a `border-l` line and absolutely positioned dots; MUI `Timeline`.

### Tree view (#089)

- **Also called:** —
- **What it is:** Expandable nested hierarchy, like folders in a file explorer.
- **What it looks like / how it works:** An indented list where each parent item has a small triangle or chevron. Clicking it expands to show its children one level further right, like folders and files in a file explorer.
- **Use when:** Showing nested hierarchies such as files or categories.
- **In code:** `role="tree"`; `react-arborist`; MUI `TreeView`.

### Kanban board (#090)

- **Also called:** —
- **What it is:** Columns of cards representing stages; cards move between them.
- **What it looks like / how it works:** A row of vertical columns side by side, each headed by a stage name such as To do, In progress, Done, and each holding a stack of small cards. Cards are dragged from one column to another as work moves.
- **Use when:** Tracking items through stages of a workflow.
- **In code:** `dnd-kit` with columns of sortable cards.

### Carousel (#091)

- **Also called:** slider, image slider, slideshow
- **What it is:** Horizontally scrolling set of slides with arrows and dot indicators. Not the same as the range Slider (#053).
- **What it looks like / how it works:** One wide slide visible at a time (or a row of cards), with left and right arrow buttons at the sides and a row of small dots below showing which slide is active. Slides move sideways when you click or swipe.
- **Use when:** Showing several images or items in limited space.
- **In code:** Embla Carousel; shadcn `Carousel`; CSS scroll snap.

### Description list (#092)

- **Also called:** key–value pairs
- **What it is:** Label-and-value rows for details like specs or settings.
- **What it looks like / how it works:** A two-column list of pairs: a grey label on the left ("Status", "Created", "Owner") and its value on the right, one pair per row.
- **Use when:** Showing the details or properties of one item.
- **In code:** `<dl>`, `<dt>`, `<dd>`.

## 6. Feedback & States

How a component looks as it is used, waits, succeeds, or fails.

### Hover (#093)

- **Also called:** :hover
- **What it is:** Visual change when the pointer rests over an interactive element.
- **What it looks like / how it works:** When the mouse pointer rests on a button, link, or row, it changes slightly: the background darkens or lightens, an underline appears, or the cursor becomes a pointing hand. It returns to normal when the pointer leaves.
- **Use when:** Showing that an element is interactive.
- **In code:** CSS `:hover`; Tailwind `hover:bg-muted`.

### Focus ring (#094)

- **Also called:** :focus-visible
- **What it is:** Outline around the element that has keyboard focus.
- **What it looks like / how it works:** A visible outline, often a 2 px colored ring with a small gap, drawn around the element that keyboard focus is on (for example after pressing Tab).
- **Use when:** Always, for keyboard users; never remove it without a replacement.
- **In code:** `:focus-visible { outline: 2px solid; outline-offset: 2px }`; Tailwind `focus-visible:ring-2`.

### Active (#095)

- **Also called:** pressed
- **What it is:** Momentary state while an element is being clicked or tapped.
- **What it looks like / how it works:** While a button is being pressed, it looks pushed in: slightly darker, slightly smaller (for example 95% scale), or with its shadow removed. It returns to normal when released.
- **Use when:** Giving instant feedback that a press registered.
- **In code:** CSS `:active`; Tailwind `active:scale-95`.

### Selected (#096)

- **Also called:** checked, current
- **What it is:** Persistent highlight showing the chosen item among options.
- **What it looks like / how it works:** The chosen item among several stays highlighted, e.g. with a filled background, a check mark, a bold label, or a colored left bar, until another is chosen.
- **Use when:** Showing which option, tab, row, or nav item is current.
- **In code:** `aria-selected`, `aria-current="page"`, or `aria-checked` plus styles.

### Disabled (#097)

- **Also called:** —
- **What it is:** Unavailable control: faded, non-interactive, with no hover response.
- **What it looks like / how it works:** The control is faded (about 40–50% opacity, grey text) and does nothing when clicked or hovered. The cursor may show "not-allowed".
- **Use when:** An action is unavailable right now.
- **In code:** `disabled` attribute; `disabled:opacity-50 disabled:pointer-events-none`.

### Loading state (#098)

- **Also called:** pending
- **What it is:** Control shows progress and blocks repeats while work is in flight.
- **What it looks like / how it works:** The button or area shows a small spinner (often replacing or next to its label, e.g. "Saving…") and cannot be clicked again until the work finishes.
- **Use when:** An action is running and must not be repeated.
- **In code:** `disabled={isPending}` and a spinner icon; `aria-busy="true"`.

### Error state (#099)

- **Also called:** invalid
- **What it is:** Red border, icon, and message when input fails validation.
- **What it looks like / how it works:** The input's border turns red, a small red error icon may appear inside it, and a short red message below explains the problem ("Enter a valid email").
- **Use when:** A field's value fails validation.
- **In code:** `aria-invalid="true"` with `aria-describedby` pointing to the message.

### Success state (#100)

- **Also called:** —
- **What it is:** Green confirmation that an action or input went through.
- **What it looks like / how it works:** A green check mark, green border, or short green message ("Saved", "Payment complete") confirming that something worked.
- **Use when:** Confirming that an action or input succeeded.
- **In code:** Green text or icon; a success toast or alert variant.

### Warning state (#101)

- **Also called:** caution
- **What it is:** Amber signal that something needs attention but is not broken.
- **What it looks like / how it works:** An amber or yellow box, border, or icon (often a triangle with "!") with a short message about something to check, such as "Your plan expires in 3 days".
- **Use when:** Something needs attention but has not failed.
- **In code:** An alert with a warning variant; amber colors.

### Inline validation (#102)

- **Also called:** —
- **What it is:** Live feedback beside a field as the user types, not after submit.
- **What it looks like / how it works:** As the user types or leaves a field, a check mark or error message appears right beside or below that field, without waiting for the form to be submitted.
- **Use when:** Catching mistakes early in forms.
- **In code:** Validate on change or blur; react-hook-form with zod.

### Helper text (#103)

- **Also called:** hint
- **What it is:** Small grey guidance under a field explaining what to enter.
- **What it looks like / how it works:** One short line of small grey text directly under an input, explaining what to enter, e.g. "Use at least 8 characters".
- **Use when:** A field needs guidance beyond its label.
- **In code:** A `<p>` linked by `aria-describedby`; shadcn `FormDescription`.

### Placeholder (#104)

- **Also called:** —
- **What it is:** Faint example text inside an empty input; vanishes on typing.
- **What it looks like / how it works:** Pale grey example text inside an empty input, such as "name@example.com". It disappears as soon as the user starts typing. It is not a replacement for a label.
- **Use when:** Showing an example format inside an empty field.
- **In code:** `placeholder="name@example.com"`.

### Indeterminate (#105)

- **Also called:** mixed
- **What it is:** Partial state: a parent checkbox when only some children are checked.
- **What it looks like / how it works:** A checkbox showing a horizontal dash instead of a check mark. It appears on a "select all" parent when only some of its child checkboxes are checked.
- **Use when:** A parent option represents a partially selected group.
- **In code:** `input.indeterminate = true`; `checked="indeterminate"` in Radix.

### Notification dot (#106)

- **Also called:** unread indicator
- **What it is:** Tiny colored dot signaling something new without a count.
- **What it looks like / how it works:** A tiny solid dot, usually red or the accent color, at the corner of an icon or beside a list item, with no number in it.
- **Use when:** Signaling something new without giving a count.
- **In code:** A small `rounded-full` span positioned on the icon.

### Read-only (#107)

- **Also called:** readonly
- **What it is:** Visible, selectable value that cannot be edited; unlike disabled.
- **What it looks like / how it works:** The value is shown in normal readable text (sometimes in a box without a border or on a light grey background) and can be selected and copied, but not changed. Unlike disabled, it is not faded.
- **Use when:** Showing a value the user may see and copy but not edit.
- **In code:** `readonly` attribute on an input, or plain text.

### Unsaved changes (#108)

- **Also called:** dirty state
- **What it is:** Signals edits not yet saved, often with a save bar.
- **What it looks like / how it works:** After the user edits something, a sign shows the edits are not saved: a dot on the tab title, "Unsaved changes" text, or a bar sliding up from the bottom with Discard and Save buttons. Leaving may trigger a warning.
- **Use when:** Users could lose edits by navigating away.
- **In code:** Compare form state to saved state (react-hook-form `isDirty`); `beforeunload` warning.

## 7. Visual Styling

Surface, depth, color, and type: the look rather than the layout.

### Elevation (#109)

- **Also called:** shadow, drop shadow, depth
- **What it is:** Perceived height of a surface, expressed through shadow depth.
- **What it looks like / how it works:** A raised surface casts a shadow under it: low elevation has a small sharp shadow (a card), higher elevation has a larger, softer, more offset shadow (a dropdown, then a modal on top). Higher things look closer to you.
- **Use when:** Showing which surfaces float above others.
- **In code:** `box-shadow`; Tailwind `shadow-sm` … `shadow-xl`.

### Border radius (#110)

- **Also called:** rounded corners
- **What it is:** How rounded corners are: sharp, small, large, or full pill.
- **What it looks like / how it works:** The roundness of an element's corners: 0 px is sharp and square, 4–8 px is slightly rounded, 12–16 px is soft, and a value of half the height or more makes a full pill or circle.
- **Use when:** Setting the overall feel: sharp and technical vs soft and friendly.
- **In code:** `border-radius`; Tailwind `rounded-md`, `rounded-xl`, `rounded-full`.

### Divider (#111)

- **Also called:** separator
- **What it is:** Thin line separating groups of content, horizontal or vertical.
- **What it looks like / how it works:** A thin light-grey line, 1 px thick, running across (horizontal) or down (vertical) between groups of content, sometimes with a small label in the middle such as "or".
- **Use when:** Separating groups without adding boxes.
- **In code:** `<hr>`; shadcn `Separator`; `border-t`.

### Glassmorphism (#112)

- **Also called:** frosted glass
- **What it is:** Translucent blurred panel over a colorful background.
- **What it looks like / how it works:** A panel that looks like frosted glass: semi-transparent white, with whatever is behind it blurred, a thin light border, and colorful shapes showing through softly.
- **Use when:** Layering panels over vivid backgrounds or images.
- **In code:** `backdrop-filter: blur(12px); background: rgba(255,255,255,.2)`; Tailwind `backdrop-blur-md bg-white/20`.

### Gradient (#113)

- **Also called:** linear gradient, radial gradient, mesh gradient
- **What it is:** Smooth blend between colors: linear, radial, or mesh.
- **What it looks like / how it works:** A smooth blend from one color to another across a surface: linear (left to right or at an angle), radial (from a center point outward), or mesh (several soft color blobs blended together).
- **Use when:** Backgrounds, buttons, or text that need more depth or energy.
- **In code:** `linear-gradient(90deg, #6366F1, #EC4899)`; `radial-gradient(...)`.

### Typography hierarchy (#114)

- **Also called:** type scale
- **What it is:** Distinct sizes and weights for display, headings, body, and captions.
- **What it looks like / how it works:** A set of clearly different text styles from biggest to smallest: a large bold display headline, smaller headings (H1, H2, H3), regular body text, and small grey captions. Size and weight show what is most important.
- **Use when:** Making the reading order of a page obvious.
- **In code:** `<h1>`–`<h6>`; Tailwind `text-4xl font-bold`, `text-base`, `text-sm text-muted-foreground`.

### Visual weight (#115)

- **Also called:** emphasis
- **What it is:** How strongly an element draws the eye through size, color, contrast.
- **What it looks like / how it works:** How much an element pulls the eye. Something big, dark, bold, brightly colored, or high-contrast has heavy weight; something small, light grey, or thin has light weight.
- **Use when:** Balancing a layout and pointing attention at what matters.
- **In code:** Adjust size, `font-weight`, color, and contrast.

### Density (#116)

- **Also called:** compact vs comfortable
- **What it is:** How tightly content is packed: compact, default, or comfortable.
- **What it looks like / how it works:** How much space is packed around content. Compact: small row heights (about 32 px), tight padding, more rows on screen. Comfortable: tall rows (about 56 px) and generous padding, fewer rows on screen.
- **Use when:** Tables and lists for experts (compact) or casual users (comfortable).
- **In code:** Size or density props (MUI `size="small"`), or padding tokens.

### Icon button (#117)

- **Also called:** —
- **What it is:** Button showing only an icon; needs an accessible label or tooltip.
- **What it looks like / how it works:** A square or round button that shows only an icon, such as a pencil, trash can, or "⋯", with no text label. It usually has a hover background and a tooltip naming its action.
- **Use when:** Compact toolbars and repeated row actions.
- **In code:** shadcn `<Button size="icon" aria-label="Delete">`.

### Filled vs outlined (#118)

- **Also called:** button variants, solid vs outline
- **What it is:** Style variants: solid fill, tonal tint, outline, or text-only.
- **What it looks like / how it works:** The same button in several looks: filled (solid brand color), tonal (light tint of the color), outlined (only a colored border), and text (only colored text). Each step down looks less important.
- **Use when:** Showing a ranking of importance among actions.
- **In code:** `variant="default" | "secondary" | "outline" | "ghost"` (shadcn); MUI `contained` / `outlined` / `text`.

### Dark mode (#119)

- **Also called:** dark theme, night mode
- **What it is:** Alternate color theme with dark surfaces and light text.
- **What it looks like / how it works:** The interface switches to dark backgrounds (near-black or dark grey) with light text, and accent colors are adjusted to stay readable. The layout stays the same; only the colors change.
- **Use when:** Offering a low-light theme or matching the system setting.
- **In code:** `prefers-color-scheme: dark`; Tailwind `dark:` variants with a `.dark` class.

### Accent color (#120)

- **Also called:** brand color, primary color
- **What it is:** One highlight color reserved for key actions and selected states.
- **What it looks like / how it works:** One bright color used sparingly for what matters, such as primary buttons, links, selected items, and focus rings, while everything else stays neutral grey.
- **Use when:** Guiding attention to key actions and keeping the brand consistent.
- **In code:** A CSS variable such as `--primary`; Tailwind `bg-primary`.

### Contrast (#121)

- **Also called:** WCAG ratio
- **What it is:** Lightness difference between text and background; affects readability.
- **What it looks like / how it works:** How much lighter or darker text is than its background, measured as a ratio from 1:1 (none) to 21:1 (black on white). WCAG AA requires at least 4.5:1 for normal text and 3:1 for large text.
- **Use when:** Checking that text is readable for everyone.
- **In code:** Contrast checkers; WCAG 2 contrast ratio formula.

### Hairline border (#122)

- **Also called:** stroke, 1px border, hairline
- **What it is:** Very thin 1px border that defines edges without heavy lines.
- **What it looks like / how it works:** A very thin 1 px line, usually light grey, around a card, input, or table, just enough to show its edge without looking heavy.
- **Use when:** Defining edges in a clean, minimal style.
- **In code:** `border: 1px solid #E5E7EB`; Tailwind `border border-border`.

### Neumorphism (#123)

- **Also called:** soft UI
- **What it is:** Soft extruded shapes using paired light and dark shadows.
- **What it looks like / how it works:** Shapes the same color as the background that look pressed out of it (or pressed in), made with a light shadow on the top-left and a dark shadow on the bottom-right. Everything looks like soft molded plastic.
- **Use when:** A tactile, soft look; contrast is often too low for key controls.
- **In code:** `box-shadow: -6px -6px 12px #fff, 6px 6px 12px #c8ccd3`.

### Diegetic UI (#124)

- **Also called:** in-world interface
- **What it is:** Interface that exists inside the scene itself, not an overlay or HUD.
- **What it looks like / how it works:** Interface elements that exist inside the scene instead of floating over it, e.g. a game's ammo count shown on the gun, or a map the character holds, instead of a heads-up display in the screen corner.
- **Use when:** Games, AR, and immersive experiences.
- **In code:** Render UI on 3D objects in the scene (Three.js, Unity world-space canvas).

## 8. Interaction & Motion

Gestures, movement, and timing that make an interface feel alive.

### Drag handle (#125)

- **Also called:** grip
- **What it is:** Dotted grip area you grab to reorder or resize an item.
- **What it looks like / how it works:** A small grip made of six dots in two columns (⋮⋮) or a few short lines, at the left edge of a row or card or at a panel edge. The cursor changes to a grab hand over it, and dragging it moves or resizes the item.
- **Use when:** Items can be reordered or resized by dragging.
- **In code:** lucide `GripVertical` icon; `cursor: grab`.

### Drag and drop (#126)

- **Also called:** DnD
- **What it is:** Pick an item up, move it, and release over a drop target.
- **What it looks like / how it works:** Press on an item and hold, move it (a semi-transparent copy follows the pointer), and release it over a target area, which highlights when you are over it. The item lands in the new place.
- **Use when:** Reordering lists, moving cards between columns, or uploading files.
- **In code:** `dnd-kit`; HTML5 drag events; a dropzone for files.

### Infinite scroll (#127)

- **Also called:** —
- **What it is:** More items load automatically as you near the bottom; no pages.
- **What it looks like / how it works:** A long list with no page numbers. When you scroll near the bottom, a small spinner appears and the next batch of items is added below, so the list keeps growing.
- **Use when:** Endless feeds where browsing matters more than finding a spot.
- **In code:** IntersectionObserver on a sentinel element; TanStack `useInfiniteQuery`.

### Pull to refresh (#128)

- **Also called:** —
- **What it is:** Drag down from the top of a list to reload it.
- **What it looks like / how it works:** At the top of a list, pull downward: a spinner or arrow appears in the gap above the list. Release past a threshold and the list reloads, then springs back up.
- **Use when:** Mobile feeds that users refresh manually.
- **In code:** React Native `RefreshControl`; iOS `UIRefreshControl`.

### Swipe actions (#129)

- **Also called:** —
- **What it is:** Swipe a row sideways to reveal actions like archive or delete.
- **What it looks like / how it works:** Slide a list row sideways with a finger: colored action buttons are revealed underneath at the edge, such as a red "Delete" on the right or a green "Archive" on the left. A full swipe may trigger the action at once.
- **Use when:** Quick actions on list items on touch screens.
- **In code:** `react-swipeable-list`; iOS `swipeActions`.

### Transition (#130)

- **Also called:** animation
- **What it is:** Animated change between states: fade, slide, scale, or expand.
- **What it looks like / how it works:** When something changes state, it animates instead of jumping: it fades in or out, slides, scales up or down, or expands. Typical UI transitions last 150–300 ms.
- **Use when:** Making changes easy to follow and less abrupt.
- **In code:** CSS `transition: opacity 200ms ease`; Framer Motion `animate`.

### Easing curve (#131)

- **Also called:** cubic-bezier
- **What it is:** Acceleration profile of motion: ease-in, ease-out, spring.
- **What it looks like / how it works:** The speed curve of an animation over time. Ease-in starts slow and ends fast; ease-out starts fast and ends slow (best for things entering); ease-in-out is slow at both ends; spring overshoots slightly and settles.
- **Use when:** Making motion feel natural instead of mechanical.
- **In code:** `cubic-bezier(0.16, 1, 0.3, 1)`; `ease-out`; Framer Motion `type: "spring"`.

### Micro-interaction (#132)

- **Also called:** —
- **What it is:** Small, focused animated response to one action, like a heart pop.
- **What it looks like / how it works:** A tiny animation tied to one action, e.g. a heart that pops bigger and turns red when liked, a check mark that draws itself, or a button that bounces slightly when pressed.
- **Use when:** Rewarding or confirming a single user action.
- **In code:** Short keyframe or spring animations; Lottie files.

### Optimistic UI (#133)

- **Also called:** optimistic update
- **What it is:** Show the result instantly, before the server confirms; roll back on error.
- **What it looks like / how it works:** When the user acts (likes, sends, moves an item), the screen updates instantly as if the server already agreed. If the server later reports an error, the change is undone and an error message appears.
- **Use when:** Actions that almost always succeed and should feel instant.
- **In code:** React `useOptimistic`; TanStack Query `onMutate` with rollback.

### Ripple (#134)

- **Also called:** ink ripple
- **What it is:** Expanding circle from the touch point on press (Material style).
- **What it looks like / how it works:** When you press a button or card, a circle of slightly darker color spreads outward from the exact touch point and fades away, filling the element.
- **Use when:** Touch feedback in Material-style interfaces.
- **In code:** MUI `ButtonBase` (`TouchRipple`); `android:background="?attr/selectableItemBackground"`.

### Shared element transition (#135)

- **Also called:** hero transition, morph, shared layout animation
- **What it is:** An element morphs from one screen into its place on the next.
- **What it looks like / how it works:** An element on the first screen, such as a thumbnail, smoothly grows and moves into its new spot on the next screen, such as the large header image, so the two screens feel connected.
- **Use when:** Navigating from a list item to its detail view.
- **In code:** Framer Motion `layoutId`; View Transitions API `view-transition-name`.

### Parallax (#136)

- **Also called:** —
- **What it is:** Background layers scroll slower than foreground, creating depth.
- **What it looks like / how it works:** As you scroll, background layers move more slowly than foreground content, so the page appears to have depth, like distant hills moving slower than nearby trees from a car window.
- **Use when:** Adding depth to hero sections or storytelling pages; use lightly.
- **In code:** `transform: translateY()` tied to scroll; Framer Motion `useScroll` + `useTransform`.

### Scroll snap (#137)

- **Also called:** —
- **What it is:** Scrolling settles precisely on item boundaries, like a carousel.
- **What it looks like / how it works:** After you stop scrolling, the scroll position settles exactly on the nearest item edge or center, so a full card or page is always in view instead of stopping halfway.
- **Use when:** Carousels, paged galleries, and full-screen sections.
- **In code:** `scroll-snap-type: x mandatory` on the container; `scroll-snap-align: center` on items.

### Progressive disclosure (#138)

- **Also called:** —
- **What it is:** Reveal advanced options only when needed, keeping the default simple.
- **What it looks like / how it works:** Only the basic options show at first. A link or button such as "Advanced settings" or "Show more options" reveals the extra controls below when clicked.
- **Use when:** Keeping simple tasks simple while still allowing advanced use.
- **In code:** A collapsible or accordion section.

### Lazy loading (#139)

- **Also called:** —
- **What it is:** Defer loading images or code until they scroll into view.
- **What it looks like / how it works:** Images or components below the visible area start out as placeholders and load only when they are about to scroll into view.
- **Use when:** Long pages with many images or heavy components.
- **In code:** `<img loading="lazy">`; `React.lazy()` with `Suspense`.

### Keyboard shortcut (#140)

- **Also called:** hotkey
- **What it is:** Key combo that triggers an action; often shown beside menu items.
- **What it looks like / how it works:** A key combination such as ⌘S or Ctrl+K that runs an action without the mouse. It is often shown in small grey key-style boxes at the right of menu items or in tooltips.
- **Use when:** Helping frequent users act faster.
- **In code:** A `keydown` listener; `react-hotkeys-hook`; `<kbd>` for display.

## 9. Spacing & Layout Vocabulary

CSS and Tailwind words that pin down exactly where things go.

### Padding vs margin (#141)

- **Also called:** box model
- **What it is:** Padding is space inside the border; margin is space outside it.
- **What it looks like / how it works:** Picture nested boxes: the content in the middle, then padding (space inside the border, which takes the element's background color), then the border, then margin (transparent space outside the border that pushes neighbors away).
- **Use when:** Deciding whether space belongs inside or outside an element.
- **In code:** `padding: 16px; margin: 16px`; Tailwind `p-4`, `m-4`.

```text
+--------- margin ---------+
|  +------ border ------+  |
|  |  +-- padding --+   |  |
|  |  |   content   |   |  |
|  |  +-------------+   |  |
|  +--------------------+  |
+--------------------------+
```

### Gap (#142)

- **Also called:** gap-4
- **What it is:** Uniform space between flex or grid children, without margins.
- **What it looks like / how it works:** The same fixed space appears between every pair of neighboring children in a flex or grid container, but not at the outer edges. No margins on the children are needed.
- **Use when:** Spacing items evenly in a row, column, or grid.
- **In code:** `gap: 1rem`; Tailwind `gap-4` (16 px).

### Align items (#143)

- **Also called:** cross axis
- **What it is:** Positions children on the cross axis: start, center, end, stretch.
- **What it looks like / how it works:** Lines items up across the row: in a horizontal row, `start` aligns them to the top, `center` to the middle, `end` to the bottom, and `stretch` makes them all as tall as the row. In a column, the same values apply left to right.
- **Use when:** Items of different heights in a row need lining up.
- **In code:** `align-items: center`; Tailwind `items-center`.

### Justify content (#144)

- **Also called:** main axis
- **What it is:** Distributes children along the main axis: start, center, end.
- **What it looks like / how it works:** Places items along the row's direction: `start` packs them at the left, `center` in the middle, `end` at the right. Related values (`between`, `around`, `evenly`) spread them out.
- **Use when:** Positioning a group of items along a row or column.
- **In code:** `justify-content: center`; Tailwind `justify-center`.

### Space between (#145)

- **Also called:** justify-between
- **What it is:** Pushes first and last items to the edges, spacing the rest evenly.
- **What it looks like / how it works:** The first item sits flush at the left edge and the last at the right edge, and any items between are spaced evenly. A typical use is a logo at the left and buttons at the right of a header.
- **Use when:** Pushing two groups to opposite ends of a row.
- **In code:** `justify-content: space-between`; Tailwind `justify-between`.

### Flexbox (#146)

- **Also called:** flex-row, flex-col
- **What it is:** One-dimensional layout: items flow in a row or a column.
- **What it looks like / how it works:** A container lines its children up in one direction, either a row (left to right) or a column (top to bottom). Children can grow, shrink, wrap, and be aligned along that line.
- **Use when:** One-dimensional layouts: toolbars, nav bars, stacks, centering.
- **In code:** `display: flex; flex-direction: row`; Tailwind `flex flex-col`.

### CSS Grid (#147)

- **Also called:** grid-cols, col-span
- **What it is:** Two-dimensional layout of rows and columns; items can span cells.
- **What it looks like / how it works:** A container defines rows and columns at once, like a spreadsheet. Children are placed into cells and can span several columns or rows, so both directions line up.
- **Use when:** Two-dimensional layouts such as card grids and page layouts.
- **In code:** `display: grid; grid-template-columns: repeat(3, 1fr)`; Tailwind `grid-cols-3`, `col-span-2`.

### Stack (#148)

- **Also called:** VStack, HStack
- **What it is:** Children laid out in a single line with consistent spacing.
- **What it looks like / how it works:** Children placed one after another in a single line, vertically (VStack) or horizontally (HStack), with the same space between each.
- **Use when:** Simple vertical or horizontal groupings with consistent spacing.
- **In code:** SwiftUI `VStack`/`HStack`; MUI `Stack`; Tailwind `flex flex-col gap-4` or `space-y-4`.

### Flex grow (#149)

- **Also called:** flex-1, fill
- **What it is:** Lets one item expand to fill remaining space while others stay fixed.
- **What it looks like / how it works:** In a row, one item stretches to take up all the leftover space while its neighbors keep their natural size, e.g. a search input that fills the space between a logo and a button.
- **Use when:** One element should fill the remaining width or height.
- **In code:** `flex: 1` / `flex-grow: 1`; Tailwind `flex-1`.

### Flex wrap (#150)

- **Also called:** —
- **What it is:** Items that overflow a row wrap onto the next line.
- **What it looks like / how it works:** Items in a row that do not fit on one line move down to start a new line below instead of shrinking or overflowing, like words wrapping in a paragraph.
- **Use when:** Tags, chips, or cards whose count varies.
- **In code:** `flex-wrap: wrap`; Tailwind `flex-wrap`.

### Aspect ratio (#151)

- **Also called:** —
- **What it is:** Fixed width-to-height proportion, e.g. 16:9 video or 1:1 avatar.
- **What it looks like / how it works:** The box keeps a fixed shape as its width changes: 16:9 is a wide video rectangle, 4:3 a standard photo, and 1:1 a square such as an avatar. The height is calculated from the width.
- **Use when:** Media and thumbnails must keep their proportions.
- **In code:** `aspect-ratio: 16 / 9`; Tailwind `aspect-video`, `aspect-square`.

### Max-width (#152)

- **Also called:** measure
- **What it is:** Upper limit on width, keeping text lines readable on wide screens.
- **What it looks like / how it works:** An element can be narrower but never wider than a set width. For text, a limit of about 60–75 characters per line (around 65ch) keeps paragraphs comfortable to read on wide screens.
- **Use when:** Text blocks or forms would otherwise stretch too wide.
- **In code:** `max-width: 65ch`; Tailwind `max-w-prose`, `max-w-md`.

### Truncation (#153)

- **Also called:** text-ellipsis
- **What it is:** Cuts overflowing single-line text and ends it with an ellipsis (…).
- **What it looks like / how it works:** A single line of text that is too long is cut off at the edge of its box, and the visible part ends with "…", e.g. "Quarterly report final v…".
- **Use when:** Long names or titles must fit on one line.
- **In code:** `overflow: hidden; text-overflow: ellipsis; white-space: nowrap`; Tailwind `truncate`.

### Line clamp (#154)

- **Also called:** —
- **What it is:** Limits a paragraph to N lines, then ends with an ellipsis.
- **What it looks like / how it works:** A paragraph is limited to a set number of lines, such as 2 or 3; anything beyond is hidden and the last visible line ends with "…".
- **Use when:** Card descriptions or previews must keep an even height.
- **In code:** `-webkit-line-clamp: 3` with `display: -webkit-box`; Tailwind `line-clamp-3`.

### Spacing scale (#155)

- **Also called:** 4-point grid, 8-point grid, spacing system
- **What it is:** Fixed set of spacing steps (4, 8, 12, 16, 24…) used everywhere.
- **What it looks like / how it works:** All margins, paddings, and gaps come from a short fixed list of sizes based on 4 or 8 px, such as 4, 8, 12, 16, 24, 32, 48, 64. Nothing uses odd values like 13 or 27 px.
- **Use when:** Keeping spacing consistent across a whole product.
- **In code:** Tailwind spacing units (`p-1` = 4 px, `p-4` = 16 px); design tokens.

### Absolute positioning (#156)

- **Also called:** inset, top-right
- **What it is:** Place an element at exact offsets inside a relative parent.
- **What it looks like / how it works:** The element is lifted out of normal flow and placed at exact distances from the edges of its nearest positioned parent, e.g. a badge 8 px from the top-right corner of a card.
- **Use when:** Overlays, badges, and decorations that sit on top of a parent.
- **In code:** Parent `position: relative`; child `position: absolute; top: 8px; right: 8px`; Tailwind `absolute top-2 right-2`, `inset-0`.

## Alias index

Every alias, A to Z, with the term it means. Look up the user's wording here when it is not a term heading.

- 12-column grid → Grid (#007)
- 1px border → Hairline border (#122)
- 4-point grid → Spacing scale (#155)
- 8-point grid → Spacing scale (#155)
- action bar → Toolbar (#025)
- activity feed → Timeline (#088)
- admin dashboard → Dashboard (#024)
- analytics dashboard → Dashboard (#024)
- animation → Transition (#130)
- announcement bar → Banner (#072)
- autocomplete → Combobox (#052)
- avatar group → Avatar (#080)
- backdrop → Scrim (#075)
- band → Section (#028)
- bento box grid → Bento grid (#010)
- bento layout → Bento grid (#010)
- blank slate → Empty state (#086)
- box model → Padding vs margin (#141)
- brand color → Accent color (#120)
- button bar → Toolbar (#025)
- button group → Segmented control (#037)
- button variants → Filled vs outlined (#118)
- calendar → Date picker (#054)
- callout → Alert (#073)
- caution → Warning state (#101)
- checked → Selected (#096)
- Cmd+K → Command palette (#035)
- code input → OTP input (#058)
- col-span → CSS Grid (#147)
- command menu → Command palette (#035)
- compact vs comfortable → Density (#116)
- confirm dialog → Alert dialog (#074)
- content container → Container (#006)
- count badge → Badge (#081)
- counter → Badge (#081)
- cross axis → Align items (#143)
- CTA button → Primary button (#045)
- cubic-bezier → Easing curve (#131)
- current → Selected (#096)
- dark theme → Dark mode (#119)
- data table → Table (#077)
- depth → Elevation (#109)
- dialog → Modal (#062)
- dirty state → Unsaved changes (#108)
- disclosure → Collapsible (#070)
- DnD → Drag and drop (#126)
- dropdown → Select (#051)
- drop shadow → Elevation (#109)
- emphasis → Visual weight (#115)
- FAB → Floating action button (#060)
- fill → Flex grow (#149)
- filled button → Primary button (#045)
- flex-1 → Flex grow (#149)
- flex-col → Flexbox (#146)
- flex-row → Flexbox (#146)
- :focus-visible → Focus ring (#094)
- frosted glass → Glassmorphism (#112)
- gap-4 → Gap (#142)
- grid-cols → CSS Grid (#147)
- grip → Drag handle (#125)
- hairline → Hairline border (#122)
- hero banner → Hero (#005)
- hero section → Hero (#005)
- hero transition → Shared element transition (#135)
- hint → Helper text (#103)
- hint bubble → Tooltip (#066)
- hotkey → Keyboard shortcut (#140)
- :hover → Hover (#093)
- hover label → Tooltip (#066)
- HStack → Stack (#148)
- image slider → Carousel (#091)
- ink ripple → Ripple (#134)
- input → Text field (#055)
- inset → Absolute positioning (#156)
- invalid → Error state (#099)
- in-world interface → Diegetic UI (#124)
- jumbotron → Hero (#005)
- justify-between → Space between (#145)
- key–value pairs → Description list (#092)
- ⌘K menu → Command palette (#035)
- KPI card → Stat card (#087)
- label → Tag (#082)
- layering → Z-index (#017)
- lightbox → Modal (#062)
- linear gradient → Gradient (#113)
- linear progress → Progress bar (#083)
- link button → Ghost button (#047)
- list–detail → Master–detail (#022)
- list item → List (#079)
- loading indicator → Spinner (#085)
- main axis → Justify content (#144)
- masonry grid → Masonry (#013)
- measure → Max-width (#152)
- mesh gradient → Gradient (#113)
- mixed → Indeterminate (#105)
- morph → Shared element transition (#135)
- multi-column → Columns (#008)
- multi-line input → Textarea (#059)
- nav drawer → Side nav (#039)
- negative space → Whitespace (#018)
- night mode → Dark mode (#119)
- notification toast → Toast (#071)
- optimistic update → Optimistic UI (#133)
- outline button → Secondary button (#046)
- outlined button → Secondary button (#046)
- overflow → Scroll container (#027)
- overlay → Scrim (#075)
- page footer → Footer (#002)
- page header → Header (#001)
- panel → Card (#061)
- pending → Loading state (#098)
- pill → Tag (#082)
- PIN → OTP input (#058)
- Pinterest layout → Masonry (#013)
- popup → Modal (#062)
- position: fixed → Fixed (#016)
- position: sticky → Sticky (#015)
- prefix → Input adornment (#056)
- pressed → Active (#095)
- preview card → Hover card (#076)
- primary color → Accent color (#120)
- radial gradient → Gradient (#113)
- radio buttons → Radio group (#050)
- range → Slider (#053)
- range slider → Slider (#053)
- readonly → Read-only (#107)
- right-click menu → Context menu (#068)
- rounded corners → Border radius (#110)
- scrollspy → Table of contents (#041)
- search field → Search bar (#040)
- separator → Divider (#111)
- shadow → Elevation (#109)
- shared layout animation → Shared element transition (#135)
- sheet → Drawer (#063)
- shimmer placeholder → Skeleton (#084)
- side panel → Sidebar (#004)
- side panel → Drawer (#063)
- site footer → Footer (#002)
- slider → Carousel (#091)
- slideshow → Carousel (#091)
- snackbar → Toast (#071)
- soft UI → Neumorphism (#123)
- solid button → Primary button (#045)
- solid vs outline → Filled vs outlined (#118)
- spacing system → Spacing scale (#155)
- split pane → Split view (#011)
- stroke → Hairline border (#122)
- suffix → Input adornment (#056)
- tab bar → Bottom navigation (#036)
- tag input → Chips (#057)
- tertiary button → Ghost button (#047)
- text button → Ghost button (#047)
- text-ellipsis → Truncation (#153)
- text link → Link (#043)
- tile → Card (#061)
- toggle → Switch (#048)
- top app bar → Navbar (#003)
- top bar → Header (#001)
- top-right → Absolute positioning (#156)
- type scale → Typography hierarchy (#114)
- unread indicator → Notification dot (#106)
- up navigation → Back button (#044)
- VStack → Stack (#148)
- WCAG ratio → Contrast (#121)
- wizard steps → Stepper (#032)
- wrapper → Container (#006)
- zero state → Empty state (#086)

---

UI Visual Dictionary, Markdown companion to `ui-visual-dictionary.pdf`. 156 entries in 9 sections. By @tolewis (https://x.com/tolewis).
