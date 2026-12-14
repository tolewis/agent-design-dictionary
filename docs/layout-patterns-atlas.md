---
title: "Layout Patterns Atlas"
author: "@tolewis"
author_url: "https://x.com/tolewis"
companion_to: "layout-patterns-atlas.pdf"
entries: 69
sections: 8
---

# Layout Patterns Atlas

By @tolewis (https://x.com/tolewis)

This file lists 69 whole-screen patterns, such as a pricing page, a settings page, or a chat app, that a coding model can build from the name alone. Each entry names the regions of the screen and the order they come in. The parts use terms from the UI Visual Dictionary.

The PDF shows a wireframe of each screen. This file describes the same wireframe in words, plus a small text sketch where one helps. When a user names a page type, start from the parts list and then apply their changes.

## How to use this file

- Match the user's words to a term heading or to an entry's **Also called** line. Treat every alias as the same thing as the term.
- If the wording is not a heading, look it up in the **Alias index** at the end.
- **What it looks like / how it works** replaces the PDF picture. You do not need the PDF.
- **In code** gives a typical way to build the item. It is a starting point, not the only way.
- Entry numbers (#01…) match the tile numbers in the PDF.

## Contents

1. [Marketing Pages](#1-marketing-pages) (#01–#06, 6 entries)
2. [Content & Reading](#2-content--reading) (#07–#15, 9 entries)
3. [App Screens](#3-app-screens) (#16–#24, 9 entries)
4. [Commerce](#4-commerce) (#25–#33, 9 entries)
5. [Communication & Social](#5-communication--social) (#34–#42, 9 entries)
6. [Data & Admin](#6-data--admin) (#43–#51, 9 entries)
7. [Flows & Auth](#7-flows--auth) (#52–#60, 9 entries)
8. [System & Edge Pages](#8-system--edge-pages) (#61–#69, 9 entries)
9. [Alias index](#alias-index)

## 1. Marketing Pages

Public pages that explain, persuade, and convert visitors.

### Landing page (#01)

- **Also called:** marketing page, homepage
- **What it is:** Single page that pitches one product and drives one call to action.
- **What it looks like / how it works:** One long vertical scroll of full-width sections. A top navbar (logo left, links, sign-up button right) sits over a big hero with headline, subtext, and one main button. Below it come a row of grey customer logos, a 3-column grid of feature cards, a customer quote, a colored call-to-action band with a single button, and a footer.
- **Key parts (in reading order):** navbar; hero; logo cloud; feature grid; testimonial; CTA band; footer
- **Use when:** Launching or selling one product with one goal, such as sign-ups.
- **In code:** Stacked `<section>` blocks inside a container; shadcn blocks or Tailwind UI marketing sections.

```text
[ navbar: logo ... links ... (Sign up) ]
[ HERO: headline / subtext / (Get started) ]
[ logo  logo  logo  logo  logo ]
[ feature ][ feature ][ feature ]
[ "testimonial quote" - name ]
[ CTA band: headline (Button) ]
[ footer ]
```

### Pricing page (#02)

- **Also called:** plans page, pricing table
- **What it is:** Side-by-side plan cards with prices, feature lists, and one highlighted tier.
- **What it looks like / how it works:** A centered heading with a Monthly / Yearly toggle under it, then three plan cards side by side. The middle card is the recommended tier: it has a colored border, a "Most popular" badge on its top edge, sits slightly taller, and has a filled button; the others have outline buttons. Each card lists the plan name, a large price, check-mark feature rows, and a button. An FAQ accordion follows below.
- **Key parts (in reading order):** segmented control (monthly/yearly); pricing cards; badge; feature list; FAQ accordion
- **Use when:** Visitors must compare plans and pick one.
- **In code:** A 3-column grid of `Card`s; a `ToggleGroup` for billing period; `Accordion` for FAQs.

```text
[ Monthly | Yearly ]
+--------+ +==Popular==+ +--------+
| Basic  | | Pro       | | Team   |
| $9     | | $29       | | $79    |
| ✓ ✓ ✓  | | ✓ ✓ ✓ ✓   | | ✓✓✓✓✓  |
| (Buy)  | | [Buy]     | | (Buy)  |
+--------+ +===========+ +--------+
```

### Feature page (#03)

- **Also called:** product tour, solution page
- **What it is:** Deep dive on one capability: alternating image and copy rows.
- **What it looks like / how it works:** A hero about one capability, then a zig-zag of rows: screenshot on the left with text on the right, then text left with screenshot right, alternating down the page. A row of 3–4 big statistics and a call-to-action band close the page.
- **Key parts (in reading order):** hero; zig-zag (alternating) sections; screenshot; stat row; CTA band
- **Use when:** Explaining one feature or use case in depth.
- **In code:** Alternate rows with `md:flex-row` and `md:flex-row-reverse`.

```text
[ hero ]
[ image ][ text  ]
[ text  ][ image ]
[ image ][ text  ]
[ 98% | 3x | 10k ]
[ CTA band ]
```

### About page (#04)

- **Also called:** company, team page
- **What it is:** Mission, story, and team grid that builds trust in who is behind it.
- **What it looks like / how it works:** A hero with the mission statement, then the company story as a vertical timeline of years and milestones, a row of key numbers, and a grid of team members, each shown as a round photo with name and role beneath. A footer ends the page.
- **Key parts (in reading order):** hero; timeline; team grid; avatar; stat row; footer
- **Use when:** Building trust by showing who is behind a product.
- **In code:** Sections with a timeline list and a `grid-cols-4` team grid of avatars.

### Blog index (#05)

- **Also called:** news, articles list
- **What it is:** Grid or list of posts with a featured story on top.
- **What it looks like / how it works:** A large featured post card across the top (big image left or above, title and excerpt beside it), a row of tag filter chips, then a grid of smaller post cards (image, tag, title, date), pagination at the bottom, and a newsletter sign-up box.
- **Key parts (in reading order):** featured card; card grid; tag filter chips; pagination; newsletter signup
- **Use when:** Listing articles or news posts.
- **In code:** A featured `Card`, then a `grid-cols-3` card grid with pagination.

### Waitlist page (#06)

- **Also called:** coming soon, pre-launch
- **What it is:** Minimal teaser with one email field to join the list.
- **What it looks like / how it works:** A nearly empty page with everything centered in a narrow column: product name or logo, a bold headline ("Something new is coming"), one line of text, and an email input joined to a "Join waitlist" button. Under it, a few overlapping avatars with "Join 2,400 others".
- **Key parts (in reading order):** centered container; headline; input + button; social proof avatars
- **Use when:** Collecting interest before launch.
- **In code:** A centered flex column; an `<input type="email">` plus button in one row.

## 2. Content & Reading

Long-form, reference, and media pages people read or watch.

### Article page (#07)

- **Also called:** blog post, story
- **What it is:** Readable single column with title, byline, body, and related links.
- **What it looks like / how it works:** A single centered text column about 65 characters wide. From the top: category tag, big title, byline row (author avatar, name, date, read time), a wide hero image, then the body text with subheadings and an indented pull quote in larger type. A row of share buttons and a set of related-article cards close the page.
- **Key parts (in reading order):** max-width (measure) column; byline; hero image; pull quote; share bar; related cards
- **Use when:** Long-form reading such as blog posts or news stories.
- **In code:** `max-w-prose mx-auto`; Tailwind Typography `prose` class.

### Docs page (#08)

- **Also called:** documentation, reference
- **What it is:** Three-column docs: nav tree, content with code blocks, on-page TOC.
- **What it looks like / how it works:** Three columns. Left: a navigation tree of doc pages grouped under headings, current page highlighted. Middle (widest): breadcrumbs, the page title, text, code blocks with a copy button, and colored callout boxes, ending with Previous / Next links. Right: a short "On this page" list of headings that highlights as you scroll.
- **Key parts (in reading order):** side nav (tree); breadcrumbs; code block with copy; callout; table of contents (scrollspy); prev/next
- **Use when:** Technical documentation and API references.
- **In code:** Docusaurus, Nextra, Mintlify, or Starlight; a three-column grid.

```text
+--------+---------------------+----------+
| Guide  | Home > Guide > Auth | On this  |
|  Intro | # Authentication    | page     |
| >Auth  | text ...            | - Setup  |
|  Hooks | [ code block  copy] | - Tokens |
| API    | [i] callout         | - Errors |
|  ...   | < Prev      Next >  |          |
+--------+---------------------+----------+
```

### Help center (#09)

- **Also called:** knowledge base, support
- **What it is:** Big search field over topic cards that route to help articles.
- **What it looks like / how it works:** A colored hero band with a big centered search field ("How can we help?"). Below it, a grid of topic cards (icon, title, short description), then a list of popular articles, and a "Still need help? Contact us" box at the bottom.
- **Key parts (in reading order):** hero search bar; category cards; popular articles list; contact CTA
- **Use when:** A support site that sends users to self-service answers.
- **In code:** Zendesk / Intercom-style help center; a search hero plus a card grid.

### Changelog (#10)

- **Also called:** release notes, what's new
- **What it is:** Reverse-chronological list of dated releases with tagged changes.
- **What it looks like / how it works:** A vertical timeline of releases, newest at the top. Each release has the date in a narrow left column and, on the right, a version badge (v2.4.0), a title, colored tags such as New, Fixed, or Improved, a short description, and sometimes a screenshot.
- **Key parts (in reading order):** timeline; date column; version badge; tags (New / Fixed / Improved); image
- **Use when:** Publishing release notes and product updates.
- **In code:** A list with a left date column and `border-l` timeline line.

### FAQ page (#11)

- **Also called:** questions, Q&A
- **What it is:** Grouped common questions, each expanding to its answer.
- **What it looks like / how it works:** A title and search field at the top, a row of category tabs below it, then a stack of question rows. Each question has a chevron at the right and expands to show its answer when clicked. A "Contact support" card sits at the end.
- **Key parts (in reading order):** search bar; category tabs; accordion; contact support card
- **Use when:** Answering common questions in one place.
- **In code:** `Tabs` plus `Accordion type="single" collapsible`.

### Gallery (#12)

- **Also called:** portfolio, photo grid
- **What it is:** Image-first grid that opens items in a full-screen lightbox.
- **What it looks like / how it works:** A page of image tiles with almost no text: filter chips across the top, then a masonry or even grid of photos. Hovering a tile darkens it and shows its title. Clicking opens the image large in a full-screen dark lightbox with left and right arrows and a close button.
- **Key parts (in reading order):** masonry or uniform grid; filter chips; hover overlay; lightbox (modal) with arrows
- **Use when:** Portfolios, photo collections, and visual work.
- **In code:** A CSS grid or columns layout; a lightbox library (yet-another-react-lightbox).

### Search results (#13)

- **Also called:** SERP, results page
- **What it is:** Query bar, filters, and ranked result rows with highlighted matches.
- **What it looks like / how it works:** A search bar across the top showing the query, a result count ("1,240 results"), a filter sidebar on the left with checkbox groups (facets), and a list of result rows on the right. Each row has a title link, URL or path, and a snippet with matched words bolded or highlighted. Pagination at the bottom.
- **Key parts (in reading order):** search bar; result count; filter sidebar; facets (checkbox); result list; pagination
- **Use when:** Showing ranked matches for a user's query.
- **In code:** Algolia InstantSearch; `<mark>` for highlighted matches.

### Watch page (#14)

- **Also called:** video player page, media page
- **What it is:** Large player with title and actions, plus an up-next list beside it.
- **What it looks like / how it works:** A large 16:9 video player at top left with a progress scrubber and controls along its bottom edge. Under it: the title, a channel row (avatar, name, Subscribe button), and action buttons (like, share, save), then comments. A narrow column on the right lists up-next videos as thumbnail plus title rows.
- **Key parts (in reading order):** video player (scrubber, controls); channel row with avatar; action buttons; up-next list; comments
- **Use when:** Video or media playback pages.
- **In code:** `<video controls>` or a player library (Video.js, Mux Player); a two-column grid.

### Legal page (#15)

- **Also called:** terms, privacy policy
- **What it is:** Long numbered text with a sticky TOC and last-updated date.
- **What it looks like / how it works:** A long legal document in a readable centered column, with a "Last updated" date under the title. A sticky table of contents on the left lists numbered sections (1. Data we collect, 2. How we use it…) as anchor links. A "Back to top" link appears near the end.
- **Key parts (in reading order):** sticky table of contents; numbered headings; max-width column; anchor links; back to top
- **Use when:** Terms of service, privacy policies, and other long legal text.
- **In code:** Sticky `<nav>` with anchor links to numbered `<h2 id>` headings.

## 3. App Screens

The everyday working screens inside a logged-in product.

### Dashboard (#16)

- **Also called:** overview, home, analytics dashboard
- **What it is:** At-a-glance KPIs, charts, and recent activity in one screen.
- **What it looks like / how it works:** Inside an app shell with a left side nav: a page title with a date range picker at top right, a row of 4 KPI cards (label, big number, green or red trend), then a line chart and a bar chart side by side, and a table of recent activity at the bottom.
- **Key parts (in reading order):** app shell; side nav; KPI cards; line chart; bar chart; recent activity table; date range picker
- **Use when:** An at-a-glance overview of key numbers inside a product.
- **In code:** CSS Grid of cards; Recharts or Tremor for charts.

```text
+------+---------------------------------+
| nav  | Overview          [Last 30 days]|
|      | [KPI] [KPI] [KPI] [KPI]         |
|      | [ line chart    ][ bar chart  ] |
|      | [ recent activity table       ] |
+------+---------------------------------+
```

### Settings page (#17)

- **Also called:** preferences, account settings
- **What it is:** Grouped options in sections with a secondary nav and save bar.
- **What it looks like / how it works:** A narrow left nav lists setting sections (Profile, Notifications, Billing, Security). The right side shows the current section as rows: label and helper text on the left, the control (text field, switch, or select) on the right. A red-bordered "Danger zone" box for deleting the account sits at the bottom, and a save bar sticks to the bottom when there are changes.
- **Key parts (in reading order):** side nav (settings sections); section headers; form rows; switch; select; danger zone; sticky save bar
- **Use when:** Letting users change account or app preferences.
- **In code:** A two-column layout; form rows with `Switch` and `Select`; a sticky unsaved-changes bar.

### Profile page (#18)

- **Also called:** user profile, account page
- **What it is:** Cover, avatar, bio, stats, and tabbed content about one person.
- **What it looks like / how it works:** A wide cover image across the top with a round avatar overlapping its bottom-left edge. Beside or below the avatar: name, handle, bio, a row of stats (posts, followers, following), and a Follow button. Below: tabs (Posts, Media, About) and the selected tab's card grid or feed.
- **Key parts (in reading order):** cover image; avatar; stat row; follow button; tabs; card grid / feed
- **Use when:** Showing one person or organization.
- **In code:** A relative cover with an absolutely positioned avatar; `Tabs` for content.

### Kanban workspace (#19)

- **Also called:** board view, task board
- **What it is:** Columns of draggable cards for tracking work through stages.
- **What it looks like / how it works:** A toolbar on top with filters and a view switcher (Board / List). Below, 3–5 vertical columns side by side (To do, In progress, Review, Done), each with a header and count and a stack of cards. Each card shows a title, colored tags, and assignee avatars. An "+ Add card" button sits at the bottom of each column.
- **Key parts (in reading order):** toolbar (filters, view switcher); kanban columns; cards with tags + avatars; add-card button
- **Use when:** Tracking tasks through workflow stages.
- **In code:** `dnd-kit` sortable columns; Trello / Linear-style boards.

```text
[ Filters  View: Board|List ]
To do(3)   Doing(2)   Done(4)
[card]     [card]     [card]
[card]     [card]     [card]
[card]     + Add      [card]
```

### Calendar view (#20)

- **Also called:** scheduler, week view
- **What it is:** Time grid of days and hours with event blocks you can drag.
- **What it looks like / how it works:** A small month calendar in the left column, a Day / Week / Month switch at the top. The main area is a week grid: 7 day columns across, hours down the left side. Events are colored rounded blocks spanning their time range, and a red horizontal line marks the current time.
- **Key parts (in reading order):** mini month calendar; day/week/month segmented control; time grid; event blocks; now indicator
- **Use when:** Scheduling and viewing events by time.
- **In code:** FullCalendar; `react-big-calendar`.

### File manager (#21)

- **Also called:** file browser, drive
- **What it is:** Folders and files in a grid or list, with a tree and upload action.
- **What it looks like / how it works:** A folder tree on the left. On the right: breadcrumbs of the current folder path, a toolbar (grid/list toggle, New folder, Upload), and the contents as a grid of folder and file icons with names (or rows with size and date). Selected items are highlighted and a details panel can open on the right.
- **Key parts (in reading order):** side nav (folder tree); breadcrumbs; toolbar (view toggle, upload); file grid / list; selection; details panel
- **Use when:** Browsing and managing files and folders.
- **In code:** A tree view plus a file grid; Google Drive / Dropbox-style layout.

### Document editor (#22)

- **Also called:** rich text editor, Notion-style page
- **What it is:** Clean writing canvas with a formatting toolbar and outline.
- **What it looks like / how it works:** A clean white page of text in a centered column, with a formatting toolbar on top (bold, italic, headings, lists). Typing "/" opens a small block menu. Each block has a drag handle (⋮⋮) on its left on hover. A comments sidebar may run on the right, and collaborators' avatars sit at the top right.
- **Key parts (in reading order):** toolbar (formatting); editor canvas; slash command menu; block drag handle; comments sidebar; presence avatars
- **Use when:** Writing and editing rich documents.
- **In code:** Tiptap, Lexical, BlockNote, or Slate.

### Canvas editor (#23)

- **Also called:** design tool, whiteboard, Figma-style
- **What it is:** Infinite canvas framed by layers, tools, and an inspector panel.
- **What it looks like / how it works:** A large grey canvas in the middle that pans and zooms, holding shapes and frames. A tool bar (select, frame, shape, text, pen) runs along the top or bottom, a layers list sits on the left, and a properties inspector (position, size, fill, stroke) is on the right. A selected shape shows a box with small square handles at its corners and edges, and a zoom control (e.g. 100%) sits in a corner.
- **Key parts (in reading order):** toolbar (tools); layers panel; canvas with selection handles; inspector (properties) panel; zoom control
- **Use when:** Design tools, whiteboards, and diagram editors.
- **In code:** tldraw, Excalidraw, or React Flow; an HTML `<canvas>` or SVG with pan and zoom.

### Notification center (#24)

- **Also called:** activity, inbox of alerts
- **What it is:** Grouped, filterable list of alerts with read/unread states and actions.
- **What it looks like / how it works:** A popover from a bell icon (or a full page) with tabs like All and Mentions. Alerts are grouped under "Today" and "Earlier". Each row has an avatar or icon, a line of text, a time, and a blue unread dot for unread items; some rows have inline buttons such as Accept or View.
- **Key parts (in reading order):** popover or page; tabs (All / Mentions); grouped list (Today, Earlier); unread dot; inline action buttons
- **Use when:** Collecting alerts and activity for a user.
- **In code:** A `Popover` with `Tabs` and a grouped list.

## 4. Commerce

Browsing, choosing, paying, and tracking: the shopping funnel.

### Storefront home (#25)

- **Also called:** shop homepage, e-commerce home
- **What it is:** Promo hero, category tiles, and product rails that invite browsing.
- **What it looks like / how it works:** A thin announcement bar on top, then a navbar with logo, a search field, and a cart icon with a count. A large promo hero (sale image and "Shop now"), a row of category tiles with images, and horizontal product rails (scrollable rows of product cards with image, name, price).
- **Key parts (in reading order):** announcement bar; navbar with search + cart; promo hero; category tiles; product carousel
- **Use when:** The front page of an online shop.
- **In code:** Shopify-style sections; horizontal carousels of product cards.

### Product listing page (#26)

- **Also called:** PLP, category page, catalog
- **What it is:** Grid of products with filters, sort, and result count.
- **What it looks like / how it works:** Breadcrumbs and a category title with a result count and a Sort dropdown at the right. A filter sidebar on the left holds checkbox groups, a two-thumb price slider, and color swatches. The main area is a grid of product cards (image, name, price, rating), with pagination at the bottom.
- **Key parts (in reading order):** breadcrumbs; filter sidebar; checkbox facets; price slider; swatches; sort select; product cards; pagination
- **Use when:** Browsing a category of products.
- **In code:** A two-column layout: filter `aside` plus `grid-cols-3` product grid.

```text
Home > Shoes            Sort [Popular v]
+---------+ [img] [img] [img]
| Size ☐  | name  name  name
| Color ● | $89   $120  $65
| Price   | [img] [img] [img]
| o----o  |
+---------+   < 1 2 3 >
```

### Product detail page (#27)

- **Also called:** PDP, item page
- **What it is:** Gallery, price, options, and a prominent add-to-cart with details below.
- **What it looks like / how it works:** A large product image gallery on the left with small thumbnails below or beside it. On the right: product name, star rating, price, color swatches, size chips, a quantity stepper, and a big Add to cart button, in a buy box that stays in view while scrolling. Tabs for description, specs, and reviews run below.
- **Key parts (in reading order):** image gallery + thumbnails; price; rating stars; variant selector (swatches, size chips); quantity stepper; sticky buy box; tabs
- **Use when:** Selling one product with options.
- **In code:** A two-column grid; the buy box `sticky top-20`.

### Cart page (#28)

- **Also called:** shopping cart, basket
- **What it is:** Line items with quantity and remove controls beside an order summary.
- **What it looks like / how it works:** A list of line items on the left: each row has a thumbnail, name and options, a quantity stepper (− 1 +), price, and a Remove link. On the right, an order summary card shows subtotal, shipping, tax, a promo code field, the total, and a large Checkout button.
- **Key parts (in reading order):** line items list; thumbnail; quantity stepper; remove link; promo code input; order summary card; checkout button
- **Use when:** Reviewing items before checkout.
- **In code:** A two-column layout; summary card `sticky`.

### Checkout (#29)

- **Also called:** checkout flow, payment page
- **What it is:** Focused form for shipping, delivery, and payment beside an order recap.
- **What it looks like / how it works:** A focused page with minimal navigation. A stepper at top (Shipping, Delivery, Payment). The left side has form sections: address fields with autocomplete, delivery options as selectable radio cards, and a card number input. The right side has an order summary with items and total. A big Pay button finishes it.
- **Key parts (in reading order):** stepper; form sections; address autocomplete; radio cards (delivery); card input; order summary; pay button
- **Use when:** Collecting shipping and payment details.
- **In code:** Stripe Elements or Payment Element; radio cards via `RadioGroup`.

### Order confirmation (#30)

- **Also called:** thank-you page, receipt
- **What it is:** Success message with order number, summary, and next steps.
- **What it looks like / how it works:** A centered green check icon and "Thank you for your order" headline, the order number, a summary card of items and total, the estimated delivery date, and a secondary "Continue shopping" button.
- **Key parts (in reading order):** success icon; order number; summary card; delivery estimate; secondary CTA (continue shopping)
- **Use when:** Confirming a completed purchase.
- **In code:** A centered success layout with an order summary card.

### Order tracking (#31)

- **Also called:** shipment status, delivery tracker
- **What it is:** Live progress of an order through shipping steps, often with a map.
- **What it looks like / how it works:** A horizontal progress stepper across the top (Ordered, Shipped, Out for delivery, Delivered) with the current step highlighted. Below: an ETA badge, carrier and tracking number, a map showing the package route, and a vertical timeline of scan events with times.
- **Key parts (in reading order):** progress stepper (horizontal); status timeline; map; carrier + tracking number; ETA badge
- **Use when:** Showing where an order is.
- **In code:** A stepper plus timeline; a map (Mapbox, Google Maps).

### Comparison page (#32)

- **Also called:** compare table, vs page
- **What it is:** Products or plans as columns, features as rows, differences highlighted.
- **What it looks like / how it works:** A table where each column is a product or plan and each row is a feature. Cells show check marks, crosses, or values. The header row with product names and buttons sticks to the top while scrolling, and the recommended column is tinted or outlined.
- **Key parts (in reading order):** sticky header row; comparison table; check / cross icons; highlighted column; CTA per column
- **Use when:** Comparing several products or plans feature by feature.
- **In code:** `<table>` with a `sticky top-0` header row.

### Booking page (#33)

- **Also called:** reservation, listing detail
- **What it is:** Listing details with a date-range picker and price breakdown card.
- **What it looks like / how it works:** A grid of listing photos at the top (one large plus four small). Below on the left: title, host, amenities list, a map, and reviews. On the right: a sticky reserve card with price per night, a date range picker, a guest stepper, a price breakdown, and a Reserve button.
- **Key parts (in reading order):** photo grid; amenities list; map; date range picker; guest stepper; sticky reserve card; reviews
- **Use when:** Booking stays, rentals, or appointments.
- **In code:** A two-column layout; date range picker in the sticky card.

## 5. Communication & Social

Screens for messaging, conversation, and community.

### Email inbox (#34)

- **Also called:** three-pane inbox, mail client
- **What it is:** Folders, a message list, and a reading pane side by side.
- **What it looks like / how it works:** Three panes side by side. Left: folders (Inbox, Sent, Drafts) with unread counts and a Compose button. Middle: the message list (sender, subject, preview, time), with unread messages in bold. Right: the reading pane showing the open email with a toolbar (archive, reply, forward).
- **Key parts (in reading order):** side nav (folders + counts); search bar; message list (unread bold); reading pane; toolbar (archive, reply); compose button
- **Use when:** Email and other message-centric tools.
- **In code:** A three-column grid; resizable panels.

```text
+---------+----------------+-----------------+
|(Compose)| Search...      | Subject line    |
| Inbox 12| Ana  Re: plan  | Ana -> me       |
| Sent    | Ben  Invoice   | message body... |
| Drafts  | Cy   Lunch?    | [Reply] [Fwd]   |
+---------+----------------+-----------------+
```

### Chat (#35)

- **Also called:** messenger, DM, team chat
- **What it is:** Conversation list beside a thread of message bubbles and a composer.
- **What it looks like / how it works:** A conversation list on the left (avatar with a green presence dot, name, last message, time). The right pane shows the open conversation: message bubbles, the other person's on the left in grey and yours on the right in the accent color, with timestamps. A "typing…" indicator may show, and a composer bar at the bottom has attach, text input, and send.
- **Key parts (in reading order):** conversation list; avatar + presence; message bubbles; timestamp; typing indicator; composer (input + attach + send)
- **Use when:** One-to-one or group messaging.
- **In code:** A two-pane layout; a scroll container pinned to the bottom.

### AI chat assistant (#36)

- **Also called:** chatbot, copilot, LLM chat
- **What it is:** Prompt box and streaming answers, with history and suggested prompts.
- **What it looks like / how it works:** A left sidebar of past conversations with a "New chat" button. The main area is a centered column: the user's message in a bubble, then the assistant's answer as formatted text that streams in word by word, with code blocks. When empty, suggestion chips appear. A rounded prompt box at the bottom holds attach, model picker, and send.
- **Key parts (in reading order):** conversation history sidebar; message stream; code block; suggestion chips; prompt composer (attach, model select, send)
- **Use when:** Chatting with an AI model or assistant.
- **In code:** Vercel AI SDK `useChat`; markdown rendering for answers.

### Social feed (#37)

- **Also called:** timeline, activity stream, news feed
- **What it is:** Endless column of posts with media and reactions, plus side rails.
- **What it looks like / how it works:** Three columns: a narrow navigation rail on the left, a center column of post cards, and a right rail with trends and "who to follow". At the top of the center is a composer ("What's happening?"). Each post card has avatar, name, time, text, optional image, and a row of reply, repost, like, share icons. More posts load as you scroll.
- **Key parts (in reading order):** navigation rail; composer; post card (avatar, media, actions); infinite scroll; trends sidebar; follow suggestions
- **Use when:** Social networks and activity streams.
- **In code:** A three-column grid; infinite scroll with IntersectionObserver.

### Thread view (#38)

- **Also called:** post detail, comments page
- **What it is:** One post at the top with nested replies and a reply box below.
- **What it looks like / how it works:** The original post as a card at top, then a reply box, then a sort select (Top / New) and replies. Replies are indented under their parents with thin vertical lines showing nesting, each with vote arrows and a Reply link, and "Show more replies" links for long branches.
- **Key parts (in reading order):** post card; reply composer; threaded comments; vote buttons; sort select; show-more link
- **Use when:** Discussion of one post, Reddit- or Hacker-News-style.
- **In code:** A recursive comment component with left border for nesting.

### Forum (#39)

- **Also called:** community board, discussion list
- **What it is:** Categories and topic rows with reply counts and last activity.
- **What it looks like / how it works:** A list of categories, then a table of topic rows: topic title with tag chips, reply count, view count, and last-post avatar and time. Pinned topics sit at the top with a pin badge, and a "New topic" button is at top right.
- **Key parts (in reading order):** category list; topic table (title, replies, views, last post); pinned badge; tag chips; new topic button
- **Use when:** Community discussion boards.
- **In code:** Discourse-style layout; `<table>` or list rows.

### Video call (#40)

- **Also called:** meeting room, conference view
- **What it is:** Grid of participant tiles with a control bar and optional side panel.
- **What it looks like / how it works:** A dark screen filled by a grid of participant video tiles, each with a name label in its corner. The active speaker's tile has a colored outline or is larger. A control bar floats at the bottom center with mute, camera, share screen, and a red Leave button. A chat or people panel can open on the right.
- **Key parts (in reading order):** participant grid (speaker highlight); name labels; control bar (mute, camera, share, leave); chat / people side panel
- **Use when:** Video meetings and calls.
- **In code:** A CSS grid of `<video>` tiles; LiveKit or Daily components.

```text
+-------+-------+-------+
| Ana   | Ben*  | Cy    |  * = speaking
+-------+-------+-------+
| Dee   | Eli   | You   |
+-------+-------+-------+
  ( mic )( cam )( share )( Leave )
```

### Contacts directory (#41)

- **Also called:** people list, team directory
- **What it is:** Searchable alphabetical list of people with a profile detail pane.
- **What it looks like / how it works:** A search field above an alphabetical list of people grouped under letter headings (A, B, C…), each row with avatar, name, and title. A thin A–Z index runs down the right edge for jumping. Selecting a person shows their profile in a detail pane with Message, Call, and Email buttons.
- **Key parts (in reading order):** search bar; alphabet index (A–Z); grouped list with avatars; detail pane; action buttons (message, call, email)
- **Use when:** Finding and contacting people.
- **In code:** A grouped list plus a detail pane (master–detail).

### Composer (#42)

- **Also called:** compose screen, new post, editor modal
- **What it is:** Focused full-screen or modal editor for writing one message or post.
- **What it looks like / how it works:** A focused editor in a modal or full-screen sheet. At the top: recipient chips in a To field and a subject field. The middle is the writing area with a formatting toolbar. At the bottom: attachments and a split Send button whose arrow part opens "Schedule send".
- **Key parts (in reading order):** modal or full-screen sheet; recipient chips; subject field; rich text toolbar; attachments; send / schedule split button
- **Use when:** Writing one email, message, or post.
- **In code:** A `Dialog` or sheet with a rich text editor.

## 6. Data & Admin

Internal tools for managing records, people, money, and systems.

### Admin table (#43)

- **Also called:** CRUD list, resource index, back office
- **What it is:** Searchable, filterable table of records with bulk actions and pagination.
- **What it looks like / how it works:** A page title with a primary "New record" button at top right. A toolbar holds search, filter buttons, and a columns toggle. Below is a data table with a checkbox on each row; selecting rows reveals a bulk action bar (Delete, Export). Pagination sits at the bottom.
- **Key parts (in reading order):** page header + primary button; toolbar (search, filters, column toggle); data grid; row checkboxes; bulk action bar; pagination
- **Use when:** Listing and managing records in an internal tool.
- **In code:** TanStack Table or AG Grid; react-admin; Refine.

```text
Customers                    [+ New]
[Search...] [Filter v] [Columns]
[x] Name        Email      Status
[x] Ana Ruiz    ana@...    Active
[ ] Ben Okafor  ben@...    Paused
-- 2 selected: [Delete] [Export] --
< 1 2 3 >
```

### Record detail (#44)

- **Also called:** detail page, CRM record, entity page
- **What it is:** One record's header, fields, related lists, and activity history.
- **What it looks like / how it works:** Breadcrumbs, then a header with the record name, a status badge, and action buttons. Tabs below (Overview, Activity, Related). The overview shows fields as label–value pairs, tables of related items (such as a customer's invoices), and a timeline of activity.
- **Key parts (in reading order):** breadcrumbs; record header; status badge; tabs; description list; related table; activity timeline
- **Use when:** Viewing and editing one record, such as a customer or deal.
- **In code:** A description list plus related tables; Salesforce-style record page.

### Analytics report (#45)

- **Also called:** reports, insights, BI dashboard
- **What it is:** Filterable charts and breakdown tables for exploring one metric over time.
- **What it looks like / how it works:** A date range picker and filter chips across the top, a row of KPI numbers, a large line chart of the main metric with a faint dashed line for the previous period, and a breakdown table below (by country, channel, or plan). An Export button sits at top right.
- **Key parts (in reading order):** date range picker; filter chips; KPI row; line chart (vs. prior period); breakdown table; export button
- **Use when:** Exploring one metric in depth over time.
- **In code:** Recharts / Tremor charts with a period comparison series.

### Map with list (#46)

- **Also called:** store locator, map + results, split map view
- **What it is:** Scrollable results list synced to pins on a large map.
- **What it looks like / how it works:** Split screen: a scrollable list of result cards on the left (name, rating, address, distance) and a large map on the right with pins (or numbered clusters when zoomed out). Hovering a card highlights its pin; clicking a pin opens a small popover. A "Search this area" button floats on the map after you pan.
- **Key parts (in reading order):** search bar; filter chips; results list (cards); map with pins / clusters; selected pin popover; "search this area" button
- **Use when:** Finding places, such as stores or rentals.
- **In code:** Mapbox GL or Google Maps with a synced list.

### Log viewer (#47)

- **Also called:** monitoring console, observability, events stream
- **What it is:** Dense, filterable, time-ordered event rows with a detail drawer.
- **What it looks like / how it works:** A dark or monospace screen. A query bar and time range picker at top, a small bar histogram of event counts over time, then a dense table of log rows (timestamp, colored level badge such as INFO/WARN/ERROR, service, message). A "Live tail" toggle streams new rows, and clicking a row opens a drawer with the full JSON.
- **Key parts (in reading order):** query bar; time range picker; histogram; log table (monospace); level badges; live tail toggle; detail drawer (JSON)
- **Use when:** Searching and watching logs or events.
- **In code:** A virtualized table; Grafana Loki / Datadog-style layout.

### Users & roles (#48)

- **Also called:** team members, access management, permissions
- **What it is:** Member list with role selectors, invites, and a permissions matrix.
- **What it looks like / how it works:** Tabs (Members, Roles, Invites) and an Invite button. A member table lists avatar, name, email, a role select (Admin, Editor, Viewer), and a status badge (Active, Pending). The Roles tab shows a permissions matrix: roles as columns, permissions as rows, and checkboxes in the cells.
- **Key parts (in reading order):** tabs; invite button; member table; role select; status badge; permissions matrix (checkbox grid)
- **Use when:** Managing team members and what they may do.
- **In code:** A data table with inline `Select`; a checkbox grid.

### Billing & usage (#49)

- **Also called:** subscription page, plan & payment
- **What it is:** Current plan, usage meters, payment method, and invoice history.
- **What it looks like / how it works:** A card for the current plan with its price and an Upgrade button, a set of usage bars (e.g. "8,200 / 10,000 API calls" with a progress fill), a row showing the saved card (brand logo, •••• 4242, Edit), and a table of invoices with dates, amounts, and Download links. A small Cancel subscription link sits at the bottom.
- **Key parts (in reading order):** plan card with upgrade button; usage progress bars; payment method row; invoices table with download; cancel link
- **Use when:** Showing plan, usage, and payment history.
- **In code:** Cards with `Progress` bars; Stripe customer portal for comparison.

### Integrations directory (#50)

- **Also called:** app marketplace, connectors
- **What it is:** Searchable grid of third-party apps with connect toggles and categories.
- **What it looks like / how it works:** A search field at top and a category list on the left (All, CRM, Messaging, Storage). The main area is a grid of app cards, each with a logo, name, one-line description, and a Connect button or a green "Connected" badge. Clicking a card opens a modal with details and permissions.
- **Key parts (in reading order):** search bar; category side nav; app cards (logo, name, blurb); connect button / connected badge; detail modal
- **Use when:** Browsing and connecting third-party apps.
- **In code:** A card grid with category filter; `Dialog` for details.

### Query editor (#51)

- **Also called:** SQL editor, data explorer, notebook
- **What it is:** Code editor for queries above a results grid, with a schema browser.
- **What it looks like / how it works:** A schema tree on the left (tables expanding to columns with types). The center top is a tabbed code editor with line numbers and syntax highlighting and a Run button; the bottom half shows results in a data grid, with a toggle to see them as a chart. Saved queries are listed in the sidebar.
- **Key parts (in reading order):** schema tree (tables, columns); tabbed code editor; run button; results data grid; chart / table toggle; saved queries
- **Use when:** Writing and running database queries.
- **In code:** Monaco or CodeMirror editor plus a data grid.

```text
+-----------+------------------------------+
| users     | [query1.sql] [query2.sql]    |
|  id int   | SELECT * FROM users  (Run >) |
|  email    |------------------------------|
| orders    | id | email      | created    |
|  ...      | 1  | a@x.com    | 2026-01-03 |
+-----------+------------------------------+
```

## 7. Flows & Auth

Multi-step journeys: getting in, getting set up, and finishing a task.

### Sign-in (#52)

- **Also called:** login page, auth screen
- **What it is:** Centered or split-screen form for email, password, and SSO options.
- **What it looks like / how it works:** Either a centered card or a split screen with a brand panel (color, image, or quote) on one half and the form on the other. The form has social buttons ("Continue with Google"), a divider line with "or" in the middle, email and password fields, a "Forgot password?" link, and a full-width Sign in button.
- **Key parts (in reading order):** split view (brand panel + form); social sign-in buttons; divider "or"; text fields; forgot-password link; primary button
- **Use when:** Letting returning users log in.
- **In code:** Auth.js, Clerk, or Supabase Auth UI; a two-column split.

```text
 BRAND PANEL   |  Sign in
 (color or     |  [ G  Continue with Google ]
  image)       |  ----------- or -----------
               |  [ email                   ]
               |  [ password                ]
               |  Forgot password?
               |  [         Sign in        ]
```

### Sign-up (#53)

- **Also called:** registration, create account
- **What it is:** Short account form with password rules, terms consent, and SSO shortcuts.
- **What it looks like / how it works:** A centered card with social sign-up buttons, an "or" divider, name, email, and password fields. Under the password field, a strength meter (a bar split into segments that fill red to green) and live rule checks (8+ characters, a number). A terms checkbox and a full-width Create account button finish it.
- **Key parts (in reading order):** centered card; social buttons; text fields; password strength meter; inline validation; terms checkbox; primary button
- **Use when:** Creating new accounts.
- **In code:** A form with inline validation (react-hook-form + zod).

### Onboarding flow (#54)

- **Also called:** welcome carousel, intro screens
- **What it is:** A few swipeable intro screens explaining value, then a get-started CTA.
- **What it looks like / how it works:** Full-screen slides, one at a time: each has an illustration in the top half, a headline and a short paragraph below. Page dots at the bottom show position, a Skip link is at the top right, and the last slide shows a large Get started button.
- **Key parts (in reading order):** carousel (full-screen slides); illustration; headline + body; page dots; skip link; primary button
- **Use when:** Introducing a mobile app on first launch.
- **In code:** A carousel with snap scrolling; React Native pager view.

### Setup wizard (#55)

- **Also called:** multi-step form, stepper flow
- **What it is:** Long setup split into ordered steps with progress and back/next.
- **What it looks like / how it works:** A vertical stepper on the left listing the steps (Company, Team, Integrations, Review) with check marks on finished ones. The right side shows the current step's header and form fields or radio cards, with Back and Continue buttons at the bottom and a progress bar at the top.
- **Key parts (in reading order):** vertical stepper; step header; form fields; radio cards; back + continue buttons; progress bar
- **Use when:** A long setup that must be split into ordered steps.
- **In code:** A step state machine; a vertical `Stepper`.

### Two-factor verification (#56)

- **Also called:** 2FA, OTP screen, verify code
- **What it is:** Focused screen asking for a one-time code sent by app, SMS, or email.
- **What it looks like / how it works:** A centered card with a shield or phone icon, a line such as "Enter the 6-digit code sent to •••• 1234", six single-digit boxes in a row, a Verify button, a "Resend code in 0:30" countdown link, and a "Use another method" link.
- **Key parts (in reading order):** centered card; icon; OTP input (6 boxes); verify button; resend link with countdown; other-method link
- **Use when:** Verifying identity with a one-time code.
- **In code:** shadcn `InputOTP`; `autocomplete="one-time-code"`.

### Password reset (#57)

- **Also called:** forgot password, magic link sent
- **What it is:** Two short screens: request a reset link, then "check your email".
- **What it looks like / how it works:** Two states of a centered card. First: an email field, a "Send reset link" button, and a "Back to sign in" link. Second: an envelope icon, "Check your email", the address it was sent to, and a resend link.
- **Key parts (in reading order):** centered card; email field; primary button; back to sign-in link; confirmation state with icon; resend link
- **Use when:** Letting users recover a forgotten password.
- **In code:** Two views of the same route, toggled after submit.

### Modal flow (#58)

- **Also called:** dialog flow, create-in-modal
- **What it is:** A short task done in a stacked dialog without leaving the page.
- **What it looks like / how it works:** The current page stays in place, dimmed by a scrim, with a dialog on top. The dialog has a title, a step indicator ("Step 1 of 2"), form fields, and a footer with Cancel and a primary button. After it finishes, the dialog closes and a toast says "Created".
- **Key parts (in reading order):** modal (dialog) over scrim; step indicator; form fields; footer with cancel + primary; toast on success
- **Use when:** A short task that should not leave the current page.
- **In code:** `Dialog` with internal step state; `toast()` on success.

### One-question form (#59)

- **Also called:** conversational form, Typeform-style survey
- **What it is:** One large question per screen, keyboard-driven, with a progress bar.
- **What it looks like / how it works:** One large question per screen in big type, with a question number ("3 →"). Answer choices are stacked buttons labeled A, B, C that can be picked by pressing those keys. An OK button with "press Enter" hint sits under it, and a thin progress bar runs along the top. Answering slides to the next question.
- **Key parts (in reading order):** progress bar; question number; large heading; choice list with key hints (A, B, C); OK button + Enter hint
- **Use when:** Surveys and sign-up forms that should feel conversational.
- **In code:** Typeform-style; a keyboard-driven step form.

### Getting-started checklist (#60)

- **Also called:** onboarding checklist, setup guide
- **What it is:** Dashboard card listing first tasks with progress toward a set-up account.
- **What it looks like / how it works:** A card on the dashboard titled "Get started" with a progress ring ("2 of 5"). Below it, a list of tasks: finished ones have a filled check and struck-through or grey text, unfinished ones have an empty circle and an inline button (e.g. "Invite team"). A small × dismisses the card.
- **Key parts (in reading order):** progress ring; checklist items (done / to do); inline CTA per task; dismiss button
- **Use when:** Guiding new users through first setup steps.
- **In code:** A `Card` with a checklist and progress ring.

## 8. System & Edge Pages

What users see when something is missing, broken, locked, or loading.

### 404 page (#61)

- **Also called:** not found, missing page
- **What it is:** Friendly "page not found" with search and links back to safety.
- **What it looks like / how it works:** A centered page with a very large "404", a simple illustration, a short line ("We couldn't find that page"), a search field, a "Go home" button, and a few helpful links.
- **Key parts (in reading order):** large status code; illustration; short explanation; search bar; primary button (go home); helpful links
- **Use when:** A link or URL leads nowhere.
- **In code:** Next.js `not-found.tsx`; a centered flex column.

### Error page (#62)

- **Also called:** 500, something went wrong, crash screen
- **What it is:** Apology for a server or app failure with retry and status link.
- **What it looks like / how it works:** A centered page with a warning icon or illustration, the status code (500), a plain message ("Something went wrong on our end"), a Try again button, a link to the status page, and a small copyable error ID for support.
- **Key parts (in reading order):** error icon; status code; plain-language message; retry button; status page link; error ID (copyable)
- **Use when:** An app or server failure.
- **In code:** Next.js `error.tsx`; React error boundary.

### Empty page (#63)

- **Also called:** zero state, first-run page
- **What it is:** A real screen with no data yet that teaches what goes here and how to start.
- **What it looks like / how it works:** The normal app frame (nav and header) with an empty content area showing a centered illustration, a headline ("No projects yet"), a sentence on what projects are, a primary "Create project" button, and links to import data or read docs.
- **Key parts (in reading order):** app shell; empty state (illustration, headline, body); primary CTA; import / docs link
- **Use when:** A new account or section has no data yet.
- **In code:** An empty-state component inside the app shell.

### Splash screen (#64)

- **Also called:** launch screen, loading screen
- **What it is:** Brief branded screen while the app boots, ideally under a second.
- **What it looks like / how it works:** A full screen in the brand color with the logo centered, and sometimes a small spinner or progress bar below it and a version number at the bottom. It shows for about a second while the app starts.
- **Key parts (in reading order):** centered logo; brand color background; spinner or progress bar; version / tagline (optional)
- **Use when:** Covering app start-up on mobile or desktop apps.
- **In code:** `expo-splash-screen`; native launch screen storyboard.

### Offline page (#65)

- **Also called:** no connection, offline mode
- **What it is:** Explains the connection is down, shows cached content, and retries.
- **What it looks like / how it works:** A banner at the top saying "You're offline", an illustration of a broken connection, a Retry button, and any cached content still shown below with "Last updated 2 h ago" badges. A small indicator shows when it reconnects.
- **Key parts (in reading order):** banner (offline); illustration; retry button; cached content (stale badge); auto-reconnect indicator
- **Use when:** The device loses its network connection.
- **In code:** `navigator.onLine` and `online`/`offline` events; a service worker cache.

### Access denied (#66)

- **Also called:** 403, permission required, locked page
- **What it is:** Explains you lack access and offers to request it or switch account.
- **What it looks like / how it works:** A centered card with a lock icon, "You don't have access to this page", a line showing the current signed-in account, a Request access button, a "Switch account" link, and a way to contact the admin.
- **Key parts (in reading order):** lock icon; message with current account; request access button; switch account link; contact admin
- **Use when:** A user reaches something they are not permitted to see.
- **In code:** A 403 route or permission guard component.

### Maintenance page (#67)

- **Also called:** scheduled downtime, we'll be right back
- **What it is:** Planned-downtime notice with expected return time and status link.
- **What it looks like / how it works:** A centered page with an illustration (e.g. tools), a headline "We'll be right back", the expected return time or a countdown, a status page link, social or support links, and a "Notify me" email field.
- **Key parts (in reading order):** illustration; headline; ETA / countdown; status page link; social / support links; subscribe for updates
- **Use when:** Planned downtime.
- **In code:** A static page served during maintenance.

### Status page (#68)

- **Also called:** system status, uptime page
- **What it is:** Public health of each service, uptime history, and incident updates.
- **What it looks like / how it works:** A large banner at top in green ("All systems operational") or amber/red during issues. Below, a list of components (API, Dashboard, Webhooks), each with a status dot and a row of 90 thin vertical bars, one per day, colored green, amber, or red. An incident timeline with dated updates and a Subscribe button follow.
- **Key parts (in reading order):** overall status banner; component list; status dots; uptime bars (90 days); incident timeline; subscribe
- **Use when:** Telling customers about service health and incidents.
- **In code:** Statuspage, Instatus, or a custom page; a flex row of 90 bars.

```text
[ ● All systems operational ]
API        ● ||||||||||||||||||||||||||  99.98%
Dashboard  ● |||||||||||||||||||!||||||  99.90%
Webhooks   ● ||||||||||||||||||||||||||  100%
```

### Paywall (#69)

- **Also called:** upgrade gate, premium lock, plan limit
- **What it is:** Blocks a premium feature with a preview, benefits, and upgrade path.
- **What it looks like / how it works:** The premium content is visible but blurred or covered with a lock icon. On top floats a card or modal: a headline ("Unlock Pro"), a list of benefits with check icons, the price, a large Upgrade button, and a small "Maybe later" link.
- **Key parts (in reading order):** blurred or locked preview; modal / overlay card; benefits list (check icons); price; upgrade button; "maybe later" link
- **Use when:** A free user tries a paid feature.
- **In code:** `filter: blur()` on the preview plus an overlay `Card` or `Dialog`.

## Alias index

Every alias, A to Z, with the term it means. Look up the user's wording here when it is not a term heading.

- 2FA → Two-factor verification (#56)
- 403 → Access denied (#66)
- 500 → Error page (#62)
- access management → Users & roles (#48)
- account page → Profile page (#18)
- account settings → Settings page (#17)
- activity → Notification center (#24)
- activity stream → Social feed (#37)
- analytics dashboard → Dashboard (#16)
- app marketplace → Integrations directory (#50)
- articles list → Blog index (#05)
- auth screen → Sign-in (#52)
- back office → Admin table (#43)
- basket → Cart page (#28)
- BI dashboard → Analytics report (#45)
- blog post → Article page (#07)
- board view → Kanban workspace (#19)
- catalog → Product listing page (#26)
- category page → Product listing page (#26)
- chatbot → AI chat assistant (#36)
- checkout flow → Checkout (#29)
- coming soon → Waitlist page (#06)
- comments page → Thread view (#38)
- community board → Forum (#39)
- company → About page (#04)
- compare table → Comparison page (#32)
- compose screen → Composer (#42)
- conference view → Video call (#40)
- connectors → Integrations directory (#50)
- conversational form → One-question form (#59)
- copilot → AI chat assistant (#36)
- crash screen → Error page (#62)
- create account → Sign-up (#53)
- create-in-modal → Modal flow (#58)
- CRM record → Record detail (#44)
- CRUD list → Admin table (#43)
- data explorer → Query editor (#51)
- delivery tracker → Order tracking (#31)
- design tool → Canvas editor (#23)
- detail page → Record detail (#44)
- dialog flow → Modal flow (#58)
- discussion list → Forum (#39)
- DM → Chat (#35)
- documentation → Docs page (#08)
- drive → File manager (#21)
- e-commerce home → Storefront home (#25)
- editor modal → Composer (#42)
- entity page → Record detail (#44)
- events stream → Log viewer (#47)
- Figma-style → Canvas editor (#23)
- file browser → File manager (#21)
- first-run page → Empty page (#63)
- forgot password → Password reset (#57)
- home → Dashboard (#16)
- homepage → Landing page (#01)
- inbox of alerts → Notification center (#24)
- insights → Analytics report (#45)
- intro screens → Onboarding flow (#54)
- item page → Product detail page (#27)
- knowledge base → Help center (#09)
- launch screen → Splash screen (#64)
- listing detail → Booking page (#33)
- LLM chat → AI chat assistant (#36)
- loading screen → Splash screen (#64)
- locked page → Access denied (#66)
- login page → Sign-in (#52)
- magic link sent → Password reset (#57)
- mail client → Email inbox (#34)
- map + results → Map with list (#46)
- marketing page → Landing page (#01)
- media page → Watch page (#14)
- meeting room → Video call (#40)
- messenger → Chat (#35)
- missing page → 404 page (#61)
- monitoring console → Log viewer (#47)
- multi-step form → Setup wizard (#55)
- new post → Composer (#42)
- news → Blog index (#05)
- news feed → Social feed (#37)
- no connection → Offline page (#65)
- notebook → Query editor (#51)
- not found → 404 page (#61)
- Notion-style page → Document editor (#22)
- observability → Log viewer (#47)
- offline mode → Offline page (#65)
- onboarding checklist → Getting-started checklist (#60)
- OTP screen → Two-factor verification (#56)
- overview → Dashboard (#16)
- payment page → Checkout (#29)
- PDP → Product detail page (#27)
- people list → Contacts directory (#41)
- permission required → Access denied (#66)
- permissions → Users & roles (#48)
- photo grid → Gallery (#12)
- plan limit → Paywall (#69)
- plan & payment → Billing & usage (#49)
- plans page → Pricing page (#02)
- PLP → Product listing page (#26)
- portfolio → Gallery (#12)
- post detail → Thread view (#38)
- preferences → Settings page (#17)
- pre-launch → Waitlist page (#06)
- premium lock → Paywall (#69)
- pricing table → Pricing page (#02)
- privacy policy → Legal page (#15)
- product tour → Feature page (#03)
- Q&A → FAQ page (#11)
- questions → FAQ page (#11)
- receipt → Order confirmation (#30)
- reference → Docs page (#08)
- registration → Sign-up (#53)
- release notes → Changelog (#10)
- reports → Analytics report (#45)
- reservation → Booking page (#33)
- resource index → Admin table (#43)
- results page → Search results (#13)
- rich text editor → Document editor (#22)
- scheduled downtime → Maintenance page (#67)
- scheduler → Calendar view (#20)
- SERP → Search results (#13)
- setup guide → Getting-started checklist (#60)
- shipment status → Order tracking (#31)
- shop homepage → Storefront home (#25)
- shopping cart → Cart page (#28)
- solution page → Feature page (#03)
- something went wrong → Error page (#62)
- split map view → Map with list (#46)
- SQL editor → Query editor (#51)
- stepper flow → Setup wizard (#55)
- store locator → Map with list (#46)
- story → Article page (#07)
- subscription page → Billing & usage (#49)
- support → Help center (#09)
- system status → Status page (#68)
- task board → Kanban workspace (#19)
- team chat → Chat (#35)
- team directory → Contacts directory (#41)
- team members → Users & roles (#48)
- team page → About page (#04)
- terms → Legal page (#15)
- thank-you page → Order confirmation (#30)
- three-pane inbox → Email inbox (#34)
- timeline → Social feed (#37)
- Typeform-style survey → One-question form (#59)
- upgrade gate → Paywall (#69)
- uptime page → Status page (#68)
- user profile → Profile page (#18)
- verify code → Two-factor verification (#56)
- video player page → Watch page (#14)
- vs page → Comparison page (#32)
- week view → Calendar view (#20)
- welcome carousel → Onboarding flow (#54)
- we'll be right back → Maintenance page (#67)
- what's new → Changelog (#10)
- whiteboard → Canvas editor (#23)
- zero state → Empty page (#63)

---

Layout Patterns Atlas, Markdown companion to `layout-patterns-atlas.pdf`. 69 entries in 8 sections. By @tolewis (https://x.com/tolewis).
