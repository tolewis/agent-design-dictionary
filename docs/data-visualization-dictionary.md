---
title: "Data Visualization Dictionary"
author: "@tolewis"
author_url: "https://x.com/tolewis"
companion_to: "data-visualization-dictionary.pdf"
entries: 124
sections: 8
---

# Data Visualization Dictionary

By @tolewis (https://x.com/tolewis)

This file lists 124 terms for asking a coding model for the right chart in Recharts, D3, Vega-Lite, Chart.js, ECharts, or matplotlib. It covers chart types, chart anatomy, encodings and interaction, data shaping, and dashboard parts.

The PDF draws each chart from sample data. This file says what the chart looks like in words (the marks, the axes, and how the data maps onto them) and when to pick it. When a user says "small multiples of a step line, log y," look up each phrase here.

## How to use this file

- Match the user's words to a term heading or to an entry's **Also called** line. Treat every alias as the same thing as the term.
- If the wording is not a heading, look it up in the **Alias index** at the end.
- **What it looks like / how it works** replaces the PDF picture. You do not need the PDF.
- **In code** gives a typical way to build the item. It is a starting point, not the only way.
- Entry numbers (#001…) match the tile numbers in the PDF.

## Contents

1. [Comparison](#1-comparison) (#001–#012, 12 entries)
2. [Trend & Time](#2-trend--time) (#013–#028, 16 entries)
3. [Part-to-Whole & Distribution](#3-part-to-whole--distribution) (#029–#044, 16 entries)
4. [Relationship, Flow & Geo](#4-relationship-flow--geo) (#045–#060, 16 entries)
5. [Chart Anatomy](#5-chart-anatomy) (#061–#076, 16 entries)
6. [Encoding & Interaction](#6-encoding--interaction) (#077–#092, 16 entries)
7. [Data & Grammar](#7-data--grammar) (#093–#108, 16 entries)
8. [Dashboards](#8-dashboards) (#109–#124, 16 entries)
9. [Alias index](#alias-index)

## 1. Comparison

Compare values across categories: bars, dots, and their kin.

### Bar chart (#001)

- **Also called:** horizontal bar
- **What it is:** Bars along a category axis; best for ranked items or long labels.
- **What it looks like / how it works:** Categories are listed down the left side (the y axis) and each has a horizontal bar extending right; bar length is the value. Bars are usually sorted longest at the top, and long category names fit easily.
- **Use when:** Ranked comparisons or long category labels.
- **In code:** Chart.js `indexAxis: 'y'`; Recharts `<BarChart layout="vertical">`; Vega-Lite `mark: "bar"` with the category on y.

### Column chart (#002)

- **Also called:** vertical bar
- **What it is:** Vertical bars for a few categories or time buckets.
- **What it looks like / how it works:** Categories run along the bottom (x axis) and each has a vertical bar rising from zero; bar height is the value.
- **Use when:** A few categories or time buckets (months, quarters).
- **In code:** Vega-Lite `mark: "bar"`; Recharts `<BarChart><Bar dataKey="v" />`.

### Grouped bar (#003)

- **Also called:** clustered bar
- **What it is:** Side-by-side bars compare series within each category.
- **What it looks like / how it works:** For each category, two to four bars stand side by side, one per series, each in its own color (e.g. 2025 and 2026 next to each other for every region), with a small gap between groups.
- **Use when:** Comparing a few series within each category.
- **In code:** Vega-Lite `xOffset: {field: "series"}`; Recharts multiple `<Bar>` without `stackId`.

### Stacked bar (#004)

- **Also called:** stacked column
- **What it is:** Segments stack so each bar shows a total and its parts.
- **What it looks like / how it works:** Each bar is split into colored segments stacked on top of each other, one per series; the full bar height is the total and each segment is a part.
- **Use when:** Showing totals and their makeup.
- **In code:** Recharts `<Bar stackId="a" />` on each series; Vega-Lite `stack: "zero"`.

### 100% stacked bar (#005)

- **Also called:** normalized stack
- **What it is:** Every bar fills 100%, so shares compare instead of totals.
- **What it looks like / how it works:** Every bar is stretched to the same full height (100%), so segments show percentage shares rather than amounts; the y axis runs 0–100%.
- **Use when:** Comparing composition across categories when totals differ.
- **In code:** Vega-Lite `stack: "normalize"`; ECharts/Chart.js: convert to percentages first.

### Diverging bar (#006)

- **Also called:** butterfly, Likert chart
- **What it is:** Bars run left or right of a midpoint: gain vs loss, agree vs not.
- **What it looks like / how it works:** A vertical center line marks a midpoint (zero or neutral). Bars extend left for negative values (loss, disagree) and right for positive (gain, agree), often in two contrasting colors. Likert versions stack several shades on each side.
- **Use when:** Likert survey scales, gain vs loss, above vs below a midpoint.
- **In code:** Bars with negative values on a horizontal bar chart; Vega-Lite with a diverging color scale.

### Lollipop chart (#007)

- **Also called:** stem plot
- **What it is:** A thin stem and dot; a lighter bar for many categories.
- **What it looks like / how it works:** Each category has a thin line (stem) from the axis to its value, topped with a dot, like a lollipop. It shows the same thing as a bar with less ink.
- **Use when:** Many categories where heavy bars would look cluttered.
- **In code:** matplotlib `plt.stem(x, y)`; a rule plus a point mark in Vega-Lite.

### Dot plot (#008)

- **Also called:** Cleveland dot plot
- **What it is:** Dots on a shared scale; compares values without heavy bar ink.
- **What it looks like / how it works:** Each category is a row with a single dot placed along a shared horizontal scale; no bars. Rows are usually sorted by value. Several dots per row can compare series.
- **Use when:** Precise comparisons with minimal ink; values not starting at zero.
- **In code:** Vega-Lite `mark: "point"`; Observable Plot `Plot.dot`.

### Bullet chart (#009)

- **Also called:** bullet graph
- **What it is:** A bar against a target tick over qualitative range bands.
- **What it looks like / how it works:** Each row is one measure (the PDF shows Revenue $M, Profit, NPS, Orders). A single dark horizontal bar (the actual value) sits over two or three grey bands of increasing darkness (poor, OK, good ranges), with a short vertical tick marking the target.
- **Use when:** KPI vs target in compact space, instead of a gauge.
- **In code:** Layered bars plus a rule; Nivo `Bullet`.

```text
[░░░░░░░▒▒▒▒▒▒▓▓▓▓▓]   grey range bands
[██████████   |    ]   bar = actual, | = target
```

### Dumbbell chart (#010)

- **Also called:** DNA chart, range plot
- **What it is:** Two dots joined by a line show the gap between two values.
- **What it looks like / how it works:** Each row (e.g. a team: Design, Eng, Sales, Ops, Support, Legal) has two dots, such as last year and this year, connected by a horizontal line; the line length shows the gap and its direction shows increase or decrease.
- **Use when:** Before vs after, gaps between two groups.
- **In code:** A rule from value A to value B plus two point marks.

### Radar chart (#011)

- **Also called:** spider, star chart
- **What it is:** Values on radial axes compare a few items across many traits.
- **What it looks like / how it works:** Several axes radiate from a center like spokes (one per trait). Each item's values are plotted on the spokes and joined into a closed polygon, often filled translucent. Two or three items overlap for comparison.
- **Use when:** Comparing a few items across 5–8 traits; hard to read precisely.
- **In code:** Recharts `<RadarChart>`; Chart.js `type: 'radar'`.

### Pictogram (#012)

- **Also called:** isotype, pictorial bar
- **What it is:** Repeated icons stand for counts; friendly but less precise.
- **What it looks like / how it works:** Rows of small identical icons, here little person figures, where each icon stands for a fixed count ("each figure = 1,000 commuters"); one row per category (Walk, Bike, Transit, Car), so longer rows mean more.
- **Use when:** Friendly, public-facing counts; less precise than bars.
- **In code:** ECharts `type: 'pictorialBar'`; repeated SVG icons.

## 2. Trend & Time

Change over time, ranks, uncertainty, schedules, and markets.

### Line chart (#013)

- **Also called:** time series
- **What it is:** Points joined in order to show change over time.
- **What it looks like / how it works:** Points ordered by time along the x axis are joined by a line; the line's rise and fall shows the trend. Several series get several colored lines.
- **Use when:** Continuous change over time.
- **In code:** Recharts `<LineChart data={rows}><Line dataKey="v" />`; Vega-Lite `mark: "line"`.

### Area chart (#014)

- **Also called:** filled line
- **What it is:** A line with the area below filled to stress volume.
- **What it looks like / how it works:** A line chart with the region between the line and the zero baseline filled with color (often translucent), emphasizing volume.
- **Use when:** One series where magnitude over time matters.
- **In code:** Recharts `<Area type="monotone" dataKey="v" />`; Vega-Lite `mark: "area"`.

### Stacked area (#015)

- **Also called:** cumulative area
- **What it is:** Areas stack so the top edge is the total over time.
- **What it looks like / how it works:** Several filled areas stacked on top of each other over time; each band's thickness is one series and the top edge is the total.
- **Use when:** Totals over time and how each part contributes.
- **In code:** matplotlib `plt.stackplot(x, ys)`; Recharts `<Area stackId="1">`.

### Step line (#016)

- **Also called:** step chart
- **What it is:** Holds each value until the next change: prices, rates, plans.
- **What it looks like / how it works:** The line stays flat at each value until the moment it changes, then jumps straight up or down, like a staircase, e.g. an interest rate that holds for weeks between changes.
- **Use when:** Values that change at discrete moments: prices, rates, plan tiers.
- **In code:** Recharts `<Line type="step" />`; Vega-Lite `interpolate: "step-after"`.

### Sparkline (#017)

- **Also called:** word-sized chart
- **What it is:** A tiny axis-free line that shows shape inline with text.
- **What it looks like / how it works:** A tiny line chart, about the size of a word, with no axes, gridlines, or labels; often the last point is marked with a dot. It sits inline next to a number.
- **Use when:** Showing the trend beside a number in text, tables, or KPI tiles.
- **In code:** A small `<LineChart>` with axes hidden; `react-sparklines`.

### Slope chart (#018)

- **Also called:** slopegraph
- **What it is:** Lines join two points in time to show who rose and who fell.
- **What it looks like / how it works:** Two vertical axes, one for each time point (left = before, right = after). Each item (the PDF uses languages: Python, JS, Go, Java, Rust, C#) is a straight line from its left value to its right value, so upward lines rose and downward lines fell. Labels sit at both ends.
- **Use when:** Two periods with many items.
- **In code:** Line chart with only two x values; label both ends.

### Bump chart (#019)

- **Also called:** rank chart
- **What it is:** Rank over time; lines cross as positions change.
- **What it looks like / how it works:** Rank (1st, 2nd, 3rd…) on the y axis with 1 at the top, time on x. Each item is a colored line with dots that moves up or down as its rank changes; lines cross when items swap places.
- **Use when:** League tables and rankings over time.
- **In code:** Line chart on rank with a reversed y axis.

### Streamgraph (#020)

- **Also called:** ThemeRiver
- **What it is:** Stacked areas around a center line; organic, not precise.
- **What it looks like / how it works:** Stacked areas flowing around a wavy center line instead of a flat baseline, so the chart looks like a river of colored layers swelling and shrinking. Good for overall shape, not exact values.
- **Use when:** Organic overview of many categories over time.
- **In code:** Recharts `stackOffset="wiggle"`; d3 `stackOffsetWiggle`.

### Horizon chart (#021)

- **Also called:** horizon graph
- **What it is:** A line cut into bands and layered, to fit many series in rows.
- **What it looks like / how it works:** Each series is a short row. Its line chart is cut into horizontal bands that are folded down and layered, with darker shades for higher bands, and negative values mirrored in a second color. Many series fit stacked in little vertical space.
- **Use when:** Many time series compared in small rows.
- **In code:** d3-horizon-chart; Observable Plot horizon examples.

### Confidence band (#022)

- **Also called:** error band, ribbon
- **What it is:** A shaded range around a line shows uncertainty.
- **What it looks like / how it works:** A line for the estimate with a shaded band around it, wider where uncertainty is greater (e.g. a 95% interval).
- **Use when:** Showing uncertainty around a trend or model.
- **In code:** Vega-Lite `mark: "errorband"`; matplotlib `fill_between`.

### Forecast line (#023)

- **Also called:** projection
- **What it is:** Actuals solid, prediction dashed, with a widening band.
- **What it looks like / how it works:** Actual values drawn as a solid line up to "today"; after that a dashed line continues as the forecast, with a shaded band that widens the further it goes.
- **Use when:** Projections and plans.
- **In code:** Recharts `strokeDasharray="4 4"` on the forecast `<Line>`; an area for the band.

### Index chart (#024)

- **Also called:** rebased line
- **What it is:** Each series rebased to 100 at a start date to compare growth.
- **What it looks like / how it works:** Each series is divided by its own value at a start date and multiplied by 100, so all lines start at 100 and you read growth directly (130 = up 30%).
- **Use when:** Comparing growth rates of things with different sizes, such as stocks.
- **In code:** Compute `value / value_at_start * 100` before plotting.

### Gantt chart (#025)

- **Also called:** schedule bars
- **What it is:** Task bars on a time axis, with dependencies and a today line.
- **What it looks like / how it works:** Tasks are listed down the left; each has a horizontal bar on a time axis from start to end date. Arrows connect dependent tasks, milestones are diamonds, and a vertical line marks today.
- **Use when:** Project plans and rollouts.
- **In code:** `frappe-gantt`; Mermaid `gantt`; ECharts custom series.

### Calendar heatmap (#026)

- **Also called:** contribution graph
- **What it is:** Day cells in a week grid, each shaded by its value.
- **What it looks like / how it works:** A grid of small squares, one per day: 7 rows for weekdays and one column per week across the year. Each square's shade shows the day's value, like GitHub's contribution graph.
- **Use when:** Daily activity across a year; weekly patterns.
- **In code:** ECharts `calendar: {range: '2026'}` with a heatmap series; `react-calendar-heatmap`.

### Timeline (#027)

- **Also called:** event timeline
- **What it is:** Events placed on one time axis, labeled above and below.
- **What it looks like / how it works:** One horizontal time axis with dated events marked as dots or ticks; event labels alternate above and below the line to avoid overlap.
- **Use when:** History, release notes, project milestones.
- **In code:** vis-timeline; a point mark plus text labels.

### Candlestick (#028)

- **Also called:** OHLC chart
- **What it is:** Open, high, low, close per period; color shows up or down.
- **What it looks like / how it works:** For each period, a thin vertical line spans the low to the high price, and a thicker box spans open to close. Green (or hollow) boxes closed higher than they opened; red (or filled) closed lower.
- **Use when:** Stock and crypto prices.
- **In code:** ECharts `type: 'candlestick'`; Plotly `go.Candlestick`.

## 3. Part-to-Whole & Distribution

Shares of a whole, hierarchies, and the shape of values.

### Pie chart (#029)

- **Also called:** pie
- **What it is:** Slices of a circle show shares of one whole; keep it to five or so.
- **What it looks like / how it works:** A circle cut into wedges; each wedge's angle is its share of 100%. Usually the largest slice starts at 12 o'clock and slices go clockwise.
- **Use when:** Two to five parts of one whole.
- **In code:** Recharts `<Pie dataKey="value" />`; Chart.js `type: 'pie'`.

### Donut chart (#030)

- **Also called:** doughnut, ring chart
- **What it is:** A pie with a hole, freeing the center for a total.
- **What it looks like / how it works:** A pie with the center cut out, leaving a ring of segments; the empty center often shows the total or a key percentage.
- **Use when:** The same as a pie, with a total in the middle.
- **In code:** ECharts `radius: ['50%', '75%']`; Recharts `<Pie innerRadius={60}>`.

### Treemap (#031)

- **Also called:** nested rectangles
- **What it is:** Nested rectangles sized by value show a hierarchy.
- **What it looks like / how it works:** A rectangle divided into smaller rectangles, each sized by value. Groups are rectangles that contain their children's rectangles, so large items and large groups stand out.
- **Use when:** Hierarchies with many items, such as budgets or disk usage.
- **In code:** `d3.treemap()`; Recharts `<Treemap>`.

### Sunburst (#032)

- **Also called:** radial treemap
- **What it is:** Rings of a hierarchy, with the root at the center.
- **What it looks like / how it works:** Concentric rings: the center circle is the root, the first ring shows top-level categories as arcs sized by value, and each outer ring splits its parent arc into children.
- **Use when:** Hierarchies where depth matters; drill-down navigation.
- **In code:** `d3.partition()` in radial layout; ECharts `type: 'sunburst'`.

### Waffle chart (#033)

- **Also called:** square pie, grid plot
- **What it is:** A 10 x 10 grid where colored cells show a percentage.
- **What it looks like / how it works:** A 10 × 10 grid of 100 squares; a number of squares are colored to show a percentage (e.g. 37 colored = 37%). The PDF splits sessions into Mobile and Tablet shares in two colors.
- **Use when:** Showing one share plainly to a general audience.
- **In code:** A 100-cell grid of rects; `@nivo/waffle`.

### Marimekko (#034)

- **Also called:** mekko, mosaic plot
- **What it is:** Stacked bars whose widths vary too: shares two ways at once.
- **What it looks like / how it works:** A stacked 100% bar chart where each bar's width also varies, so a bar's width is its share of the total (e.g. market segment size) and the segments inside show the split within it. The whole chart is one filled rectangle.
- **Use when:** Market share by segment: shares two ways at once.
- **In code:** Compute x/width per category, then stacked rects.

### Icicle chart (#035)

- **Also called:** partition chart
- **What it is:** A hierarchy as rows of rectangles, root on top.
- **What it looks like / how it works:** The hierarchy as stacked rows of rectangles: the root is one full-width bar at the top, its children split the row beneath in proportion to size, and so on downward.
- **Use when:** Deep trees such as file sizes or call stacks (like a flame graph).
- **In code:** `d3.partition()` in rectangular layout.

### Histogram (#036)

- **Also called:** frequency chart
- **What it is:** Counts of values in equal bins show a distribution.
- **What it looks like / how it works:** The value range is split into equal bins along the x axis, and a bar rises over each bin showing how many values fall in it. Bars touch with no gaps.
- **Use when:** Seeing the shape of one numeric variable's distribution.
- **In code:** `d3.bin().thresholds(20)`; Vega-Lite `bin: true`; `plt.hist(x, bins=20)`.

### Box plot (#037)

- **Also called:** box-and-whisker
- **What it is:** Median, quartiles, whiskers, and outliers in one glyph.
- **What it looks like / how it works:** A box spans the middle 50% of values (25th to 75th percentile) with a line at the median. Whiskers extend to the furthest values within 1.5 × the box height (IQR), and individual dots show outliers beyond. Several boxes side by side compare groups.
- **Use when:** Comparing distributions across groups compactly.
- **In code:** Vega-Lite `mark: "boxplot"`; `plt.boxplot(data)`.

### Violin plot (#038)

- **Also called:** violin
- **What it is:** A mirrored density shape; shows two peaks a box would hide.
- **What it looks like / how it works:** A symmetrical shape, wide where many values cluster and thin where few do, mirrored left and right like a violin; often with a small box plot inside. Two bulges reveal two peaks that a box plot would hide.
- **Use when:** Distributions with multiple peaks.
- **In code:** `plt.violinplot(data)`; Seaborn `violinplot`.

### Density plot (#039)

- **Also called:** KDE, kernel density
- **What it is:** A smoothed curve of the distribution, like a soft histogram.
- **What it looks like / how it works:** A smooth curve over the value axis showing where values are concentrated, like a histogram with the bars smoothed away; the area under it is 1. Several translucent curves can overlap.
- **Use when:** Comparing distribution shapes without choosing bins.
- **In code:** Vega-Lite `{density: "value"}` transform; Seaborn `kdeplot`.

### Strip plot (#040)

- **Also called:** beeswarm, jitter plot
- **What it is:** Every point drawn; a beeswarm nudges dots so none overlap.
- **What it looks like / how it works:** Every value drawn as a dot along one axis per group. A strip plot jitters dots randomly sideways; a beeswarm nudges dots sideways just enough that none overlap, forming a swarm shape.
- **Use when:** Small-to-medium datasets where every point should show.
- **In code:** `d3.forceCollide(r)` for a beeswarm; Seaborn `swarmplot`/`stripplot`.

### Ridgeline (#041)

- **Also called:** joy plot
- **What it is:** Overlapping density curves for many groups, one per row.
- **What it looks like / how it works:** Many density curves, one per group (e.g. per month), stacked in rows down the page and overlapping slightly like a mountain range, so you see the distribution shift from row to row.
- **Use when:** Distributions for many groups or over months.
- **In code:** Seaborn FacetGrid KDE with overlap; `ggridges` in R.

### ECDF (#042)

- **Also called:** cumulative distribution
- **What it is:** The share of values at or below x, with no bins to choose.
- **What it looks like / how it works:** A line that climbs from 0 at the left to 1 (100%) at the right in small steps; at any x, its height is the share of values at or below x. You can read percentiles directly, e.g. where it crosses 0.95 is the p95.
- **Use when:** Percentiles and SLAs; comparing distributions without bins.
- **In code:** Vega-Lite window transform for cumulative count; Seaborn `ecdfplot`.

### Population pyramid (#043)

- **Also called:** age-sex pyramid
- **What it is:** Back-to-back bars by age band, one side per group.
- **What it looks like / how it works:** Two horizontal bar charts back to back around a central column of age bands (0–4 at the bottom, oldest at the top): males extend left, females right, forming a pyramid shape for young populations.
- **Use when:** Demographics and cohort comparisons.
- **In code:** Horizontal bars with one group negated; labels in the middle.

### Error bars (#044)

- **Also called:** whiskers, CI bars
- **What it is:** Lines show the range or uncertainty around each value.
- **What it looks like / how it works:** Thin vertical lines with short caps at each end drawn through each point or bar top, spanning the uncertainty range (e.g. ± standard error or a 95% interval).
- **Use when:** Showing uncertainty on individual values.
- **In code:** Recharts `<ErrorBar dataKey="err" />`; `plt.errorbar(x, y, yerr=e)`.

## 4. Relationship, Flow & Geo

Correlation, networks, flows between stages, and maps.

### Scatter plot (#045)

- **Also called:** x-y plot
- **What it is:** Points by two measures reveal correlation and outliers.
- **What it looks like / how it works:** Each record is a dot placed by two numeric values (x and y). The cloud's shape shows correlation; a fitted trend line and a correlation value (e.g. r = 0.82) may be added. Dots far from the cloud are outliers.
- **Use when:** Relationship between two numeric variables.
- **In code:** Recharts `<ScatterChart>`; Vega-Lite `mark: "point"`.

### Bubble chart (#046)

- **Also called:** bubble plot
- **What it is:** A scatter with circle area as a third measure.
- **What it looks like / how it works:** A scatter plot where each circle's area shows a third variable (the PDF: GDP per capita on x, a second measure on y, circle area = population), colored by group and semi-transparent so overlaps show.
- **Use when:** Three numeric variables at once.
- **In code:** Chart.js `type: 'bubble'`; Vega-Lite `size` channel on points.

### Connected scatter (#047)

- **Also called:** path scatter
- **What it is:** Scatter points joined in time order to trace a path.
- **What it looks like / how it works:** A scatter plot where points are joined in time order by a line with arrows, so the line traces a path through the two variables (e.g. unemployment vs inflation by year), with year labels at key points.
- **Use when:** Two measures changing together over time.
- **In code:** Vega-Lite line mark with `order: {field: "year"}`.

### Correlation heatmap (#048)

- **Also called:** correlation matrix
- **What it is:** A grid colored by the correlation between each pair.
- **What it looks like / how it works:** A square grid with the same variables on both axes; each cell is colored by the correlation between its row and column variable, usually blue for positive, red for negative, white near 0, often with the value printed.
- **Use when:** Scanning many pairwise correlations.
- **In code:** Seaborn `sns.heatmap(df.corr(), annot=True, cmap="RdBu")`.

### Parallel coordinates (#049)

- **Also called:** parallel plot
- **What it is:** Each row is a line crossing several vertical axes.
- **What it looks like / how it works:** Several vertical axes stand side by side, one per variable; each record is a line zig-zagging across them, crossing each axis at its value. One group can be highlighted while the rest are grey.
- **Use when:** Comparing records across many variables; spotting clusters.
- **In code:** ECharts `type: 'parallel'`; Plotly `parcoords`.

### Hexbin plot (#050)

- **Also called:** 2D density
- **What it is:** Hexagons count points where a scatter would overplot.
- **What it looks like / how it works:** The plot area is tiled with hexagons; each hexagon is shaded by how many points fall inside it, darker for more, like a heat map of a scatter plot.
- **Use when:** Scatter plots with too many points to see.
- **In code:** matplotlib `ax.hexbin(x, y, gridsize=30)`; d3-hexbin.

### Sankey diagram (#051)

- **Also called:** flow diagram
- **What it is:** Bands sized by volume show flows between stages.
- **What it looks like / how it works:** Stages are columns of nodes (vertical bars); bands flow from left to right between nodes, each band's thickness proportional to the volume moving between them. The PDF shows traffic sources (Ads, Search, Social) flowing into outcomes (Signup, Bounce).
- **Use when:** Flows, budgets, and conversions between stages.
- **In code:** ECharts `type: 'sankey'`; d3-sankey; Plotly `go.Sankey`.

### Chord diagram (#052)

- **Also called:** chord graph
- **What it is:** Ribbons around a circle show flows between groups.
- **What it looks like / how it works:** Groups are arcs around a circle's edge; curved ribbons cross the inside connecting pairs of groups, with ribbon width showing the flow between them in each direction.
- **Use when:** Flows or relationships among a handful of groups (e.g. migration between regions).
- **In code:** `d3.chord()`; Highcharts dependency wheel.

### Network graph (#053)

- **Also called:** force graph, node-link
- **What it is:** Nodes and links placed by a force simulation.
- **What it looks like / how it works:** Circles (nodes) connected by lines (links), with positions computed by a physics simulation that pulls linked nodes together and pushes others apart, so clusters form naturally. Node color or size can show groups or importance.
- **Use when:** Relationships and communities in networks.
- **In code:** `d3.forceSimulation(nodes)`; Cytoscape; vis-network.

### Funnel chart (#054)

- **Also called:** conversion funnel
- **What it is:** Shrinking stages show drop-off through a process.
- **What it looks like / how it works:** Stacked horizontal bars, centered, each narrower than the one above, forming a funnel; each stage shows its count and the conversion from the stage before. The PDF: Visited 10,000 → Signed up 4,200 → Activated → Subscribed → Renewed 640.
- **Use when:** Drop-off through a sequential process.
- **In code:** Recharts `<FunnelChart>`; ECharts `type: 'funnel'`.

```text
[████████ Visited 10,000 ████████]
   [█████ Signed up 4,200 █████]
      [████ Activated ████]
        [██ Subscribed ██]
         [█ Renewed 640 █]
```

### Waterfall chart (#055)

- **Also called:** bridge chart
- **What it is:** Floating bars add and subtract on the way from start to end.
- **What it looks like / how it works:** Starts with a full bar for the opening value; then floating bars step up (green, increases) or down (red, decreases), each starting where the last ended; a final full bar shows the end total. The PDF steps are Price, Volume, FX, Churn, New between a start and an end bar.
- **Use when:** Explaining how a starting value becomes an ending value: P&L bridges, variance.
- **In code:** ECharts stacked bars with an invisible base; Plotly `go.Waterfall`.

### Choropleth (#056)

- **Also called:** filled map
- **What it is:** Regions shaded by a rate or normalized value, not a raw count.
- **What it looks like / how it works:** A map with each region (e.g. US state) filled with a color from a light-to-dark scale according to a rate or normalized value (the PDF: broadband adoption, %), with a low-to-high color legend.
- **Use when:** Rates by region; never raw counts, which just mirror population.
- **In code:** Vega-Lite `mark: "geoshape"` with a color scale; d3-geo + TopoJSON.

### Symbol map (#057)

- **Also called:** proportional symbol map
- **What it is:** Circles on locations, sized by a count.
- **What it looks like / how it works:** A grey base map with circles placed on locations (cities, stores), each sized by a count (the PDF: metro population), with a size legend of nested circles.
- **Use when:** Counts at specific places.
- **In code:** Circles at projected coordinates (`d3.geoAlbersUsa()`), radius via `d3.scaleSqrt()`.

### Hex tile map (#058)

- **Also called:** hex bin map, tile grid map
- **What it is:** One equal hexagon per region, so small states still count.
- **What it looks like / how it works:** Each region (e.g. state) is one equal-sized hexagon labeled with its abbreviation, arranged roughly in its geographic position and colored by value, so small states are as visible as large ones.
- **Use when:** Equal-weight comparisons by state or country.
- **In code:** Hexagon grid layout with state codes; Datawrapper/Flourish hex maps.

### Cartogram (#059)

- **Also called:** Dorling, area cartogram
- **What it is:** Regions resized by value, such as people, not land area.
- **What it looks like / how it works:** Regions are resized by a value such as population instead of land area. In a Dorling cartogram, each region becomes a circle sized by value, placed near its real location and nudged to avoid overlap.
- **Use when:** Votes, population, and other people-based values.
- **In code:** Dorling layout with `d3.forceCollide`; `topogram` for area cartograms.

### Flow map (#060)

- **Also called:** origin–destination map
- **What it is:** Curved lines between places, weighted by volume.
- **What it looks like / how it works:** A base map with curved lines (arcs) from an origin to destinations, with thickness or opacity showing volume. The PDF shows weekly flights from Chicago (ORD) to New York, Los Angeles, Houston, Miami, Seattle, Denver, Atlanta, and Phoenix.
- **Use when:** Movement between places: trade, flights, migration.
- **In code:** ECharts `type: 'lines'`; deck.gl `ArcLayer`.

## 5. Chart Anatomy

The named parts of a chart, so you can ask for each one.

### Axis (#061)

- **Also called:** x-axis, y-axis
- **What it is:** The scale line with ticks that maps values to position.
- **What it looks like / how it works:** The ruler along the bottom (x) or left (y) edge of the plot: a line with evenly spaced tick marks and labels that tells you which value each position means.
- **Use when:** Every chart that uses position.
- **In code:** Recharts `<XAxis dataKey="date" />`, `<YAxis />`; `d3.axisBottom(x)`.

### Tick (#062)

- **Also called:** tick mark, tick label
- **What it is:** Marks and labels at round intervals along an axis.
- **What it looks like / how it works:** Short marks along an axis at round values (0, 25, 50, 75, 100), each with its label; the tick mark itself is the short line, the tick label is the number.
- **Use when:** Controlling how many and which values are labeled.
- **In code:** `d3.axisLeft(y).ticks(5)`; Vega-Lite `axis: {tickCount: 5}`.

### Gridline (#063)

- **Also called:** grid
- **What it is:** Faint lines from the ticks across the plot to aid reading.
- **What it looks like / how it works:** Faint thin lines that extend from the ticks across the whole plot area, helping the eye read values. Usually horizontal only, in light grey.
- **Use when:** Reading values off a chart; keep them light.
- **In code:** Recharts `<CartesianGrid strokeDasharray="3 3" />`.

### Legend (#064)

- **Also called:** key
- **What it is:** Maps colors or shapes to series; direct labels often beat it.
- **What it looks like / how it works:** A small box, often at the top or right, with a colored swatch or marker next to each series name, explaining the colors. Labeling lines directly at their ends often works better.
- **Use when:** Multiple series or categories that are not directly labeled.
- **In code:** Recharts `<Legend align="right" />`.

### Axis label (#065)

- **Also called:** axis title
- **What it is:** Names the measure and its unit on each axis.
- **What it looks like / how it works:** Text naming what an axis measures and its unit, e.g. "Revenue ($M)" written vertically along the y axis and "Month" under the x axis.
- **Use when:** Whenever the measure or unit isn't obvious from the title.
- **In code:** `ax.set_ylabel("Revenue")`; Vega-Lite `axis: {title: "…"}`.

### Data label (#066)

- **Also called:** value label
- **What it is:** The value printed on or beside each mark.
- **What it looks like / how it works:** The exact number printed on or just above each bar or point, e.g. "42" on top of a column.
- **Use when:** Few marks where exact values matter.
- **In code:** Recharts `<LabelList dataKey="v" position="top" />`.

### Annotation (#067)

- **Also called:** callout
- **What it is:** Text and a pointer that explain a notable point.
- **What it looks like / how it works:** A short note placed on the chart near a notable point (the PDF: "v2 launch"), with a thin line or arrow pointing to that exact point on the line.
- **Use when:** Explaining a spike, dip, or event.
- **In code:** `ax.annotate("Launch", xy=pt, xytext=…, arrowprops={})`.

### Reference line (#068)

- **Also called:** rule, threshold line
- **What it is:** A line at a fixed value: average, target, or limit.
- **What it looks like / how it works:** A straight horizontal (or vertical) line across the plot at a fixed value, often dashed and labeled. The PDF shows two: "SLA 70" and "avg 42".
- **Use when:** Showing a target, average, threshold, or limit.
- **In code:** Recharts `<ReferenceLine y={100} label="Target" />`; Vega-Lite `mark: "rule"`.

### Title & subtitle (#069)

- **Also called:** headline, dek
- **What it is:** Title states the takeaway; the subtitle gives scope and units.
- **What it looks like / how it works:** Above the chart: a bold title that states the takeaway ("Sales doubled in Q3"), then a smaller grey subtitle giving scope and units ("Monthly revenue, $K · Jan–Dec 2026").
- **Use when:** Every chart meant to communicate.
- **In code:** Chart title and subtitle options (ECharts `title.text` / `subtext`).

### Source note (#070)

- **Also called:** caption, footnote
- **What it is:** Small text that names the data source and date.
- **What it looks like / how it works:** One line of small grey text below the chart naming the data source and date, e.g. "Source: BLS, Nov 2026".
- **Use when:** Any published chart.
- **In code:** A caption element below the chart; Vega-Lite `title.subtitle` or HTML `<figcaption>`.

### Margin & plot area (#071)

- **Also called:** padding, inner area
- **What it is:** Room for axes around the region where the data draws.
- **What it looks like / how it works:** The plot area is the inner rectangle where data is drawn; the margin is the empty space around it that holds the axes, labels, and title. Too small a margin cuts off labels.
- **Use when:** Fixing clipped labels or aligning several charts.
- **In code:** Recharts `margin={{top: 8, left: 32}}`; d3 margin convention.

### Dual axis (#072)

- **Also called:** secondary axis, twin y
- **What it is:** Two y-scales on one plot; easy to mislead, so label both.
- **What it looks like / how it works:** One plot with two different y axes, one on the left and one on the right, each for a different series (the PDF: orders (K) as bars on the left scale, margin as a line on the right). Easy to mislead, so label both axes clearly.
- **Use when:** Rarely; two related measures with different units.
- **In code:** matplotlib `ax2 = ax.twinx()`; Chart.js multiple `yAxes`.

### Log scale (#073)

- **Also called:** logarithmic axis
- **What it is:** Equal steps multiply by 10; growth rates become straight lines.
- **What it looks like / how it works:** An axis where each equal step multiplies the value by 10 (1, 10, 100, 1,000), so exponential growth appears as a straight line and very small and very large values fit together.
- **Use when:** Data spanning orders of magnitude; growth rates.
- **In code:** Vega-Lite `scale: {type: "log"}`; `ax.set_yscale("log")`.

### Baseline at zero (#074)

- **Also called:** zero baseline
- **What it is:** Bars must start at zero; a cut axis exaggerates the gaps.
- **What it looks like / how it works:** Bar and area charts must start their value axis at 0. If the axis starts at, say, 90, a bar of 95 looks twice as long as a bar of 92.5, exaggerating small differences.
- **Use when:** Always for bars and areas (lines may zoom in).
- **In code:** Vega-Lite `scale: {zero: true}`; Recharts `domain={[0, 'auto']}`.

### Small multiples (#075)

- **Also called:** facets, trellis
- **What it is:** The same chart repeated per group on shared axes.
- **What it looks like / how it works:** A grid of small, identical charts, one per group (e.g. one line chart per region), all with the same axes and scales, so shapes compare at a glance.
- **Use when:** Comparing many groups without a tangle of overlapping lines.
- **In code:** Vega-Lite `facet: {field: "region"}`; Seaborn `FacetGrid`.

### Aspect ratio (#076)

- **Also called:** banking to 45°
- **What it is:** Width vs height changes how steep the slopes look.
- **What it looks like / how it works:** The chart's width-to-height shape. The same line looks steep in a tall narrow chart and flat in a wide short one. A guideline is to choose a shape where the average slope is near 45°.
- **Use when:** Sizing line charts so trends look neither exaggerated nor flattened.
- **In code:** Set width/height; "bank to 45°".

## 6. Encoding & Interaction

How data maps to visual channels, and how users explore it.

### Position & length (#077)

- **Also called:** primary encoding
- **What it is:** The most accurate channels: place on a shared axis, bar length.
- **What it looks like / how it works:** The most accurate ways to show numbers: position along a common axis (dots on one scale) and length (bars from a common baseline). People judge these far better than angles, areas, or colors.
- **Use when:** Encoding the comparison that matters most.
- **In code:** Map the key measure to `x`/`y`.

### Sequential scale (#078)

- **Also called:** single-hue ramp
- **What it is:** Light to dark for ordered values from low to high.
- **What it looks like / how it works:** A color scale from light to dark in one hue (e.g. very pale blue → dark navy) for values ordered from low to high.
- **Use when:** Ordered values that go from low to high: heatmaps, choropleths.
- **In code:** `d3.scaleSequential(d3.interpolateBlues)`.

### Diverging scale (#079)

- **Also called:** two-hue ramp
- **What it is:** Two hues run out from a meaningful midpoint like 0.
- **What it looks like / how it works:** A color scale with a neutral light color in the middle (at a meaningful midpoint like 0) and two different hues running out to each extreme, e.g. red ← white → blue.
- **Use when:** Values above vs below a midpoint: change, correlation, deviation.
- **In code:** `d3.scaleDiverging(d3.interpolateRdBu)`.

### Categorical scale (#080)

- **Also called:** qualitative palette
- **What it is:** Distinct hues for unordered groups; keep to about eight.
- **What it looks like / how it works:** A set of clearly different hues (blue, orange, green, red, purple…) with no order, one per group. Beyond about 8, colors become hard to tell apart.
- **Use when:** Unordered categories.
- **In code:** `d3.schemeTableau10`; Vega-Lite `scheme: "tableau10"`.

### Opacity (#081)

- **Also called:** alpha, transparency
- **What it is:** Translucent marks reveal overlap in dense plots.
- **What it looks like / how it works:** Marks are drawn semi-transparent (e.g. 20% opacity), so where many points overlap the color builds up darker, revealing density.
- **Use when:** Dense scatter plots with overplotting.
- **In code:** `plt.scatter(x, y, alpha=0.2)`; Vega-Lite `opacity: {value: 0.2}`.

### Size encoding (#082)

- **Also called:** area encoding
- **What it is:** Mark area maps to value; scale by area, not by radius.
- **What it looks like / how it works:** A value is shown by the area of a mark (usually a circle). Use a square-root scale on the radius so that a value twice as large gets twice the area, not four times.
- **Use when:** A third variable in bubble charts and symbol maps.
- **In code:** `d3.scaleSqrt()` for radius; Vega-Lite `size` channel (area-based).

### Shape encoding (#083)

- **Also called:** glyph, symbol
- **What it is:** Marker shapes split groups when color alone is not enough.
- **What it looks like / how it works:** Different marker shapes (circle, square, triangle, cross) distinguish groups, often together with color so the chart still works in greyscale or for color-blind readers.
- **Use when:** A few groups where color alone is not enough.
- **In code:** Vega-Lite `shape: {field: "type"}`; matplotlib `marker=`.

### Tooltip (#084)

- **Also called:** hover card
- **What it is:** Exact values on hover, so the chart itself can stay clean.
- **What it looks like / how it works:** A small floating box that appears next to the pointer when hovering a mark, showing the exact values (date, series, value).
- **Use when:** Letting the chart stay clean while exact values are available.
- **In code:** Recharts `<Tooltip />`; Vega-Lite `tooltip: true`.

### Crosshair (#085)

- **Also called:** guide lines, spike lines
- **What it is:** Lines follow the pointer so x and y read off both axes.
- **What it looks like / how it works:** A thin vertical and horizontal line that follow the pointer across the plot, with the matching x and y values highlighted on both axes.
- **Use when:** Reading exact positions on dense time series.
- **In code:** ECharts `axisPointer: {type: 'cross'}`; Plotly spike lines.

### Brush & zoom (#086)

- **Also called:** range select
- **What it is:** Drag across a range to select it and zoom the view.
- **What it looks like / how it works:** Under or on the chart, the user drags to select a range (a highlighted rectangle with handles); the main chart zooms to that range.
- **Use when:** Exploring long time series.
- **In code:** Recharts `<Brush dataKey="date" />`; ECharts `dataZoom`.

### Hover highlight (#087)

- **Also called:** focus + dim
- **What it is:** The hovered series stays bold while the rest fade back.
- **What it looks like / how it works:** When the pointer is over one series, that series stays fully colored and bold while all others fade to light grey.
- **Use when:** Many overlapping lines or categories.
- **In code:** ECharts `emphasis: {focus: 'series'}`; Vega-Lite hover param with conditional opacity.

### Legend toggle (#088)

- **Also called:** interactive legend
- **What it is:** Click legend items to show or hide their series.
- **What it looks like / how it works:** Clicking a legend entry hides that series (its legend item greys out or gets struck through); clicking again shows it.
- **Use when:** Many overlapping series.
- **In code:** Chart.js and ECharts legends toggle by default; Recharts with custom state.

### Drill-down (#089)

- **Also called:** drill-through
- **What it is:** Click a mark to open the detail beneath it.
- **What it looks like / how it works:** Clicking a mark (e.g. a region's bar) opens a more detailed chart of what's inside it (its cities), and so on down levels, with a way back up.
- **Use when:** Hierarchical data: region → city → store.
- **In code:** Click handler that swaps the dataset and pushes a breadcrumb.

### Linked views (#090)

- **Also called:** coordinated views
- **What it is:** Several charts share one selection, so one drives the rest.
- **What it looks like / how it works:** Two or more charts side by side share one selection: selecting points in one (e.g. brushing a scatter) highlights the same records in the others.
- **Use when:** Dashboards and exploratory data analysis.
- **In code:** Vega-Lite shared params; Crossfilter; Mosaic.

### Cross-filter (#091)

- **Also called:** crossfilter
- **What it is:** A selection in one chart filters the data in all the others.
- **What it looks like / how it works:** A selection in one chart actually filters the data shown in all the other charts (e.g. clicking "West" in a bar chart makes every other chart show only West data).
- **Use when:** Interactive dashboards.
- **In code:** Vega-Lite `filter: {param: "brush"}`; crossfilter.js.

### Animated transition (#092)

- **Also called:** tweening, morph
- **What it is:** Marks animate between states so the change can be followed.
- **What it looks like / how it works:** When data changes, marks move, grow, or shrink smoothly from their old values to new ones over about 500 ms instead of jumping, so viewers can follow what changed.
- **Use when:** Updating data, filtering, or sorting.
- **In code:** d3 `.transition().duration(500)`; Chart.js/ECharts animate by default.

## 7. Data & Grammar

The grammar and data shapes that every chart library speaks.

### Grammar of graphics (#093)

- **Also called:** layered grammar
- **What it is:** A chart is data plus marks, encodings, scales, and facets.
- **What it looks like / how it works:** A chart is described as parts, not as a chart type: data, plus marks (bar, line, point), plus encodings (field → x, y, color), plus scales, plus optional facets. Changing one part changes the chart.
- **Use when:** Describing any chart precisely to a grammar-based library.
- **In code:** Vega-Lite, ggplot2, Observable Plot.

### Mark (#094)

- **Also called:** geom, glyph
- **What it is:** The shape that draws each datum: bar, line, point, area.
- **What it looks like / how it works:** The basic shape drawn for each data item: a bar, line, point, area, rect, rule, or text.
- **Use when:** Choosing the visual form in a grammar-based spec.
- **In code:** Vega-Lite `mark: "area"`; ggplot `geom_area()`.

### Encoding channel (#095)

- **Also called:** aesthetic, visual variable
- **What it is:** Maps a data field to x, y, color, size, or shape.
- **What it looks like / how it works:** A link from a data field to a visual property: x position, y position, color, size, shape, or opacity, e.g. color ← region.
- **Use when:** Deciding which field drives which visual property.
- **In code:** Vega-Lite `color: {field: "region"}`; ggplot `aes(color = region)`.

### Scale (#096)

- **Also called:** domain-to-range mapping, domain and range
- **What it is:** A function from data values to pixels or colors.
- **What it looks like / how it works:** A function that converts data values (the domain, e.g. 0–100) into visual values (the range, e.g. 0–400 pixels or light-to-dark colors).
- **Use when:** Any mapping from data to position, size, or color.
- **In code:** `d3.scaleLinear().domain([0, 100]).range([0, 400])`.

### Tidy data (#097)

- **Also called:** long format
- **What it is:** One row per observation; most chart grammars want this.
- **What it looks like / how it works:** A table with one row per observation: columns like date, platform, value, so each series is many rows rather than its own column.
- **Use when:** Grammar-based libraries (Vega-Lite, ggplot2, Plot) and most transforms.
- **In code:** pandas `df.melt(id_vars="date")`.

```text
date   platform  value
Jan    iOS       120
Jan    Android   95
Feb    iOS       130
```

### Wide data (#098)

- **Also called:** pivot, one column per series
- **What it is:** One column per series; Recharts and Chart.js take this.
- **What it looks like / how it works:** A table with one row per x value and one column per series: date, iOS, Android, Web.
- **Use when:** Recharts and Chart.js datasets, spreadsheets.
- **In code:** pandas `df.pivot(index="date", columns="platform", values="value")`.

```text
date   iOS   Android   Web
Jan    120   95        60
Feb    130   101       64
```

### Aggregation (#099)

- **Also called:** group-by, rollup
- **What it is:** Sum, mean, or count per group before plotting.
- **What it looks like / how it works:** Rows are grouped by a category and collapsed to one number per group (sum, mean, count) before plotting.
- **Use when:** Charts of totals or averages per group.
- **In code:** Vega-Lite `aggregate: "mean"`; pandas `groupby().mean()`.

### Binning (#100)

- **Also called:** bucketing
- **What it is:** Groups continuous values or timestamps into ranges.
- **What it looks like / how it works:** Continuous values or timestamps are grouped into ranges (bins), e.g. ages into 10-year bands or timestamps into months.
- **Use when:** Histograms and time rollups.
- **In code:** Vega-Lite `timeUnit: "yearmonth"` or `bin: true`.

### Normalization (#101)

- **Also called:** per-capita, rate
- **What it is:** Divide by a base so groups of different size compare fairly.
- **What it looks like / how it works:** Dividing by a base so groups of different size can be compared fairly, e.g. crimes per 100,000 people instead of total crimes.
- **Use when:** Maps and comparisons across populations of different size.
- **In code:** Compute `value / population * 100000`.

### Rolling average (#102)

- **Also called:** moving average
- **What it is:** A trailing mean that smooths a noisy series.
- **What it looks like / how it works:** Each point is replaced by the average of the last N points (e.g. 7 days), drawn as a smooth line over the noisy raw series, which often stays faintly visible behind it.
- **Use when:** Smoothing noisy daily data.
- **In code:** pandas `df.rolling(7).mean()`; Vega-Lite window transform.

### Outlier (#103)

- **Also called:** anomaly
- **What it is:** A point far from the rest; label it rather than hide it.
- **What it looks like / how it works:** A point far from the rest of the data, e.g. beyond 1.5 × IQR from the box in a box plot or more than 3 standard deviations from the mean. Label it rather than delete it.
- **Use when:** Spotting and explaining unusual values.
- **In code:** Rule: > 1.5 × IQR outside the box.

### Number format (#104)

- **Also called:** tick format
- **What it is:** Units, separators, and precision: $1.2M, 34%, 1,234.
- **What it looks like / how it works:** How numbers are written on axes and labels: currency, units, separators, and precision, e.g. $1.2M, 34%, 1,234.
- **Use when:** Every axis and data label.
- **In code:** `d3.format("$.2s")` → "$1.2M"; `Intl.NumberFormat`.

### Time scale (#105)

- **Also called:** date axis
- **What it is:** A continuous axis that spaces dates by real time, gaps included.
- **What it looks like / how it works:** A continuous axis where dates are spaced by real elapsed time, so a missing week leaves a visible gap, unlike a category axis that spaces labels evenly.
- **Use when:** Time series with irregular dates.
- **In code:** `d3.scaleUtc()`; Vega-Lite `type: "temporal"`.

### SVG vs canvas (#106)

- **Also called:** renderer
- **What it is:** SVG for crisp, accessible charts; canvas for 10K+ marks.
- **What it looks like / how it works:** SVG draws each mark as a DOM element: crisp, stylable, accessible, but slow beyond a few thousand marks. Canvas paints pixels: fast for 10,000+ marks, but marks aren't individual elements.
- **Use when:** Choosing a renderer by data size and accessibility needs.
- **In code:** ECharts `renderer: 'canvas'` or `'svg'`.

### Responsive chart (#107)

- **Also called:** fluid container
- **What it is:** Redraws to fit its container as the screen changes.
- **What it looks like / how it works:** The chart measures its container and redraws to fit when the screen or panel size changes, adjusting tick counts and labels.
- **Use when:** Any chart in a responsive layout.
- **In code:** Recharts `<ResponsiveContainer width="100%" height={300}>`.

### Chart theme (#108)

- **Also called:** style tokens
- **What it is:** Shared fonts, colors, and grid style across every chart.
- **What it looks like / how it works:** One shared set of fonts, colors, gridline style, and spacing applied to every chart so they look consistent.
- **Use when:** Products and dashboards with many charts.
- **In code:** `echarts.registerTheme('brand', {...})`; Vega-Lite `config`.

## 8. Dashboards

Tiles, deltas, and the discipline that keeps a board readable.

### KPI tile (#109)

- **Also called:** big number, stat card
- **What it is:** One key number with its label, delta, and a hint of trend.
- **What it looks like / how it works:** A card with a small label ("Monthly recurring revenue"), one big number ("$4.21M"), a colored change line ("▲ x% vs Oct"), and often a tiny sparkline.
- **Use when:** The top row of a dashboard.
- **In code:** A card component with a large value and delta.

### Delta indicator (#110)

- **Also called:** change badge
- **What it is:** The change vs a prior period, colored by good or bad.
- **What it looks like / how it works:** Small badges showing change vs a prior period, e.g. "▲ +12%" in green or "▼ −3%" in red. Color follows good vs bad, not up vs down: the PDF shows Revenue, Cost per order, Churn, and Signups, where a drop in cost or churn is green.
- **Use when:** Comparing to a prior period.
- **In code:** Compute ± % and color by whether higher is better.

### Trend arrow (#111)

- **Also called:** direction icon
- **What it is:** An up, flat, or down arrow that sums up the direction.
- **What it looks like / how it works:** A small arrow icon (up, flat, or down) beside a value, summing up its direction at a glance.
- **Use when:** Tables and compact KPIs.
- **In code:** ▲ ▶ ▼ icons chosen by threshold.

### Target line (#112)

- **Also called:** goal line
- **What it is:** A line at the goal, so progress reads at a glance.
- **What it looks like / how it works:** A horizontal dashed line across a chart at the goal value, labeled "Target", so you can see whether the data is above or below it.
- **Use when:** Progress toward a goal.
- **In code:** `ax.axhline(target, ls="--")`; Recharts `<ReferenceLine>`.

### Sparkline in table (#113)

- **Also called:** inline chart
- **What it is:** A tiny trend in each row, beside the current value.
- **What it looks like / how it works:** A table where each row has a tiny line chart (sparkline) next to its current value, showing that row's recent trend.
- **Use when:** Watchlists, tickers, and lists of metrics.
- **In code:** A small chart component in a table cell.

### Heat table (#114)

- **Also called:** conditional formatting
- **What it is:** Table cells shaded by value so patterns pop out.
- **What it looks like / how it works:** A table whose cells are shaded by their value (darker for higher), so patterns jump out, e.g. a cohort retention table where each row is a sign-up month and color fades as retention drops.
- **Use when:** Cohort retention and dense numeric tables.
- **In code:** Conditional cell background from a sequential color scale.

### Gauge (#115)

- **Also called:** dial, speedometer
- **What it is:** A needle on an arc against bands; use it sparingly.
- **What it looks like / how it works:** A half-circle arc like a speedometer with colored bands and a filled value arc or needle pointing to the current value, with the number in the center (the PDF: an "uptime score").
- **Use when:** Sparingly; one value against a range. A bullet chart is usually clearer.
- **In code:** ECharts `type: 'gauge'`.

### Progress bar (#116)

- **Also called:** meter
- **What it is:** A filled track shows how much of a goal is done.
- **What it looks like / how it works:** A horizontal track with a filled part showing how much of a goal is done, with the percentage label. The PDF lists several: Q4 sales quota, Hiring plan, Storage used, Onboarding.
- **Use when:** Progress toward a single goal.
- **In code:** `<meter value={0.78} />`; a styled div.

### Top-N list (#117)

- **Also called:** leaderboard
- **What it is:** The largest few items as a ranked list with bars.
- **What it looks like / how it works:** A short ranked list of the top items (e.g. top 5 pages), each row with its name, value, and a thin bar showing its size relative to the leader.
- **Use when:** Top pages, products, or customers.
- **In code:** Sorted list with inline bars.

### Date range filter (#118)

- **Also called:** time picker
- **What it is:** Sets the period that every chart on the board shows.
- **What it looks like / how it works:** A control at the top of a dashboard, often a segmented button like 7D / 30D / 90D / YTD plus a custom date picker, that sets the time range for every chart.
- **Use when:** Any dashboard with time-based charts.
- **In code:** Shared date range state passed to all queries.

### Period comparison (#119)

- **Also called:** vs prior period
- **What it is:** This period over the last, often drawn as a ghost line.
- **What it looks like / how it works:** The current period drawn as a solid line (Dec 2026) with the previous period as a faint grey ghost line behind it (Nov 2026), day by day, plus a delta like "+8% vs last month".
- **Use when:** Week-over-week, month-over-month, year-over-year.
- **In code:** Two series, the prior one shifted forward by one period.

### Data density (#120)

- **Also called:** information density
- **What it is:** How much data each square inch shows; aim high but legible.
- **What it looks like / how it works:** How much information fits in each area of the screen. High-density boards pack many small charts and numbers; low density uses few large charts.
- **Use when:** Ops, trading, and on-call screens favor high density; executives often want lower.
- **In code:** A design choice (more small multiples, smaller type).

### Data-ink ratio (#121)

- **Also called:** Tufte
- **What it is:** The share of ink that shows data; erase the rest.
- **What it looks like / how it works:** The share of a chart's ink that actually shows data. Remove borders, heavy gridlines, backgrounds, and redundant labels until only the data and essential guides remain.
- **Use when:** Cleaning up any chart.
- **In code:** Remove borders and heavy grids; lighten axes.

### Chart junk (#122)

- **Also called:** decoration, 3D effects
- **What it is:** 3D, heavy grids, and ornaments that hide the data.
- **What it looks like / how it works:** Decoration that adds nothing and hides the data: 3D bars and pies, heavy gridlines, gradients, drop shadows, and clip-art.
- **Use when:** Recognizing what to remove.
- **Avoid:** 3D pies, gradients, shadows, ornaments.
- **In code:** Turn off 3D, shadows, and gradients in chart settings.

### Empty & loading state (#123)

- **Also called:** skeleton chart
- **What it is:** What a chart shows before data arrives or when none exists.
- **What it looks like / how it works:** Before data arrives, the chart area shows a grey skeleton shape (faint bars or a line) with a shimmer. With no data, it shows a short message like "No data for this range" and a way to change the range.
- **Use when:** Every chart that loads data.
- **In code:** Skeleton component; empty-state message.

### Accessible chart (#124)

- **Also called:** a11y chart
- **What it is:** Alt text, a data table, and patterns that do not rely on color.
- **What it looks like / how it works:** A chart that works for screen readers and color-blind users: a text alternative summarizing it, an optional data table, and patterns or labels so meaning doesn't rely on color alone.
- **Use when:** Every published chart.
- **In code:** `role="img" aria-label="…"`; a hidden data table; patterns plus color.

## Alias index

Every alias, A to Z, with the term it means. Look up the user's wording here when it is not a term heading.

- 2D density → Hexbin plot (#050)
- 3D effects → Chart junk (#122)
- a11y chart → Accessible chart (#124)
- aesthetic → Encoding channel (#095)
- age-sex pyramid → Population pyramid (#043)
- alpha → Opacity (#081)
- anomaly → Outlier (#103)
- area cartogram → Cartogram (#059)
- area encoding → Size encoding (#082)
- axis title → Axis label (#065)
- banking to 45° → Aspect ratio (#076)
- beeswarm → Strip plot (#040)
- big number → KPI tile (#109)
- box-and-whisker → Box plot (#037)
- bridge chart → Waterfall chart (#055)
- bubble plot → Bubble chart (#046)
- bucketing → Binning (#100)
- bullet graph → Bullet chart (#009)
- butterfly → Diverging bar (#006)
- callout → Annotation (#067)
- caption → Source note (#070)
- change badge → Delta indicator (#110)
- chord graph → Chord diagram (#052)
- CI bars → Error bars (#044)
- Cleveland dot plot → Dot plot (#008)
- clustered bar → Grouped bar (#003)
- conditional formatting → Heat table (#114)
- contribution graph → Calendar heatmap (#026)
- conversion funnel → Funnel chart (#054)
- coordinated views → Linked views (#090)
- correlation matrix → Correlation heatmap (#048)
- crossfilter → Cross-filter (#091)
- cumulative area → Stacked area (#015)
- cumulative distribution → ECDF (#042)
- date axis → Time scale (#105)
- decoration → Chart junk (#122)
- dek → Title & subtitle (#069)
- dial → Gauge (#115)
- direction icon → Trend arrow (#111)
- DNA chart → Dumbbell chart (#010)
- domain and range → Scale (#096)
- domain-to-range mapping → Scale (#096)
- Dorling → Cartogram (#059)
- doughnut → Donut chart (#030)
- drill-through → Drill-down (#089)
- error band → Confidence band (#022)
- event timeline → Timeline (#027)
- facets → Small multiples (#075)
- filled line → Area chart (#014)
- filled map → Choropleth (#056)
- flow diagram → Sankey diagram (#051)
- fluid container → Responsive chart (#107)
- focus + dim → Hover highlight (#087)
- footnote → Source note (#070)
- force graph → Network graph (#053)
- frequency chart → Histogram (#036)
- geom → Mark (#094)
- glyph → Shape encoding (#083)
- glyph → Mark (#094)
- goal line → Target line (#112)
- grid → Gridline (#063)
- grid plot → Waffle chart (#033)
- group-by → Aggregation (#099)
- guide lines → Crosshair (#085)
- headline → Title & subtitle (#069)
- hex bin map → Hex tile map (#058)
- horizon graph → Horizon chart (#021)
- horizontal bar → Bar chart (#001)
- hover card → Tooltip (#084)
- information density → Data density (#120)
- inline chart → Sparkline in table (#113)
- inner area → Margin & plot area (#071)
- interactive legend → Legend toggle (#088)
- isotype → Pictogram (#012)
- jitter plot → Strip plot (#040)
- joy plot → Ridgeline (#041)
- KDE → Density plot (#039)
- kernel density → Density plot (#039)
- key → Legend (#064)
- layered grammar → Grammar of graphics (#093)
- leaderboard → Top-N list (#117)
- Likert chart → Diverging bar (#006)
- logarithmic axis → Log scale (#073)
- long format → Tidy data (#097)
- mekko → Marimekko (#034)
- meter → Progress bar (#116)
- morph → Animated transition (#092)
- mosaic plot → Marimekko (#034)
- moving average → Rolling average (#102)
- nested rectangles → Treemap (#031)
- node-link → Network graph (#053)
- normalized stack → 100% stacked bar (#005)
- OHLC chart → Candlestick (#028)
- one column per series → Wide data (#098)
- origin–destination map → Flow map (#060)
- padding → Margin & plot area (#071)
- parallel plot → Parallel coordinates (#049)
- partition chart → Icicle chart (#035)
- path scatter → Connected scatter (#047)
- per-capita → Normalization (#101)
- pictorial bar → Pictogram (#012)
- pie → Pie chart (#029)
- pivot → Wide data (#098)
- primary encoding → Position & length (#077)
- projection → Forecast line (#023)
- proportional symbol map → Symbol map (#057)
- qualitative palette → Categorical scale (#080)
- radial treemap → Sunburst (#032)
- range plot → Dumbbell chart (#010)
- range select → Brush & zoom (#086)
- rank chart → Bump chart (#019)
- rate → Normalization (#101)
- rebased line → Index chart (#024)
- renderer → SVG vs canvas (#106)
- ribbon → Confidence band (#022)
- ring chart → Donut chart (#030)
- rollup → Aggregation (#099)
- rule → Reference line (#068)
- schedule bars → Gantt chart (#025)
- secondary axis → Dual axis (#072)
- single-hue ramp → Sequential scale (#078)
- skeleton chart → Empty & loading state (#123)
- slopegraph → Slope chart (#018)
- speedometer → Gauge (#115)
- spider → Radar chart (#011)
- spike lines → Crosshair (#085)
- square pie → Waffle chart (#033)
- stacked column → Stacked bar (#004)
- star chart → Radar chart (#011)
- stat card → KPI tile (#109)
- stem plot → Lollipop chart (#007)
- step chart → Step line (#016)
- style tokens → Chart theme (#108)
- symbol → Shape encoding (#083)
- ThemeRiver → Streamgraph (#020)
- threshold line → Reference line (#068)
- tick format → Number format (#104)
- tick label → Tick (#062)
- tick mark → Tick (#062)
- tile grid map → Hex tile map (#058)
- time picker → Date range filter (#118)
- time series → Line chart (#013)
- transparency → Opacity (#081)
- trellis → Small multiples (#075)
- Tufte → Data-ink ratio (#121)
- tweening → Animated transition (#092)
- twin y → Dual axis (#072)
- two-hue ramp → Diverging scale (#079)
- value label → Data label (#066)
- vertical bar → Column chart (#002)
- violin → Violin plot (#038)
- visual variable → Encoding channel (#095)
- vs prior period → Period comparison (#119)
- whiskers → Error bars (#044)
- word-sized chart → Sparkline (#017)
- x-axis → Axis (#061)
- x-y plot → Scatter plot (#045)
- y-axis → Axis (#061)
- zero baseline → Baseline at zero (#074)

---

Data Visualization Dictionary, Markdown companion to `data-visualization-dictionary.pdf`. 124 entries in 8 sections. By @tolewis (https://x.com/tolewis).
