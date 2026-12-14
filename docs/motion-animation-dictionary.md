---
title: "Motion & Animation Dictionary"
author: "@tolewis"
author_url: "https://x.com/tolewis"
companion_to: "motion-animation-dictionary.pdf"
entries: 140
sections: 9
---

# Motion & Animation Dictionary

By @tolewis (https://x.com/tolewis)

This file lists 140 terms for motion on screens: easing curves, springs, timing, keyframes, transforms, enter and exit animations, layout and page transitions, scroll effects, micro-interactions, loading motion, gestures, and performance.

The PDF shows motion as curves and frame strips. This file gives the numbers instead (cubic-bezier points, spring settings, durations, delays) and says in words what moves, where, and how it feels. When a user says "make it springy" or "stagger the list in," look it up here.

## How to use this file

- Match the user's words to a term heading or to an entry's **Also called** line. Treat every alias as the same thing as the term.
- If the wording is not a heading, look it up in the **Alias index** at the end.
- **What it looks like / how it works** replaces the PDF picture. You do not need the PDF.
- **In code** gives a typical way to build the item. It is a starting point, not the only way.
- Entry numbers (#001…) match the tile numbers in the PDF.

## Contents

1. [Easing Curves](#1-easing-curves) (#001–#012, 12 entries)
2. [Springs & Timing](#2-springs--timing) (#013–#028, 16 entries)
3. [Keyframes & Transforms](#3-keyframes--transforms) (#029–#044, 16 entries)
4. [Enter, Exit & Layout](#4-enter-exit--layout) (#045–#060, 16 entries)
5. [Page & Scroll](#5-page--scroll) (#061–#076, 16 entries)
6. [Interaction & Feedback](#6-interaction--feedback) (#077–#092, 16 entries)
7. [Loading & Progress](#7-loading--progress) (#093–#108, 16 entries)
8. [Gesture Motion](#8-gesture-motion) (#109–#124, 16 entries)
9. [Loops, Performance & Tokens](#9-loops-performance--tokens) (#125–#140, 16 entries)
10. [Alias index](#alias-index)

## 1. Easing Curves

How speed changes over an animation, drawn from real control points.

### Linear (#001)

- **Also called:** —
- **What it is:** Constant speed start to finish; mechanical, best for loops and progress.
- **What it looks like / how it works:** Speed is the same from start to finish. On a progress-over-time graph it is a straight diagonal line. It feels mechanical because real objects speed up and slow down.
- **Use when:** Loops, spinners, marquees, progress bars, and color or opacity cycles.
- **In code:** `transition-timing-function: linear`; GSAP `ease: "none"`; Framer Motion `ease: "linear"`.

### Ease (#002)

- **Also called:** CSS default
- **What it is:** The browser default: quick start, long gentle slow-down.
- **What it looks like / how it works:** The browser's default curve, cubic-bezier(0.25, 0.1, 0.25, 1): it speeds up quickly, then spends most of its time gently slowing down.
- **Use when:** Quick general transitions when no curve has been chosen.
- **In code:** `transition: all 200ms ease` = `cubic-bezier(.25,.1,.25,1)`.

### Ease-in (#003)

- **Also called:** accelerate
- **What it is:** Starts slow and ends fast; for elements leaving the screen.
- **What it looks like / how it works:** Starts slowly and keeps speeding up until it stops abruptly at the end, cubic-bezier(0.42, 0, 1, 1). The graph is flat at first, then curves steeply upward.
- **Use when:** Elements leaving the screen, which should accelerate away.
- **In code:** `ease-in` = `cubic-bezier(.42,0,1,1)`.

### Ease-out (#004)

- **Also called:** decelerate
- **What it is:** Starts fast and settles gently; the default for entering elements.
- **What it looks like / how it works:** Starts fast and slows to a gentle stop, cubic-bezier(0, 0, 0.58, 1). The graph rises steeply, then flattens as it reaches the end.
- **Use when:** Elements entering or appearing (the default for most UI motion).
- **In code:** `ease-out` = `cubic-bezier(0,0,.58,1)`.

### Ease-in-out (#005)

- **Also called:** standard
- **What it is:** Slow at both ends; for elements moving from place to place.
- **What it looks like / how it works:** Slow start, fast middle, slow end, cubic-bezier(0.42, 0, 0.58, 1). The graph is a symmetrical S-curve.
- **Use when:** Elements moving from one place on screen to another.
- **In code:** `ease-in-out` = `cubic-bezier(.42,0,.58,1)`.

### Cubic-bezier (#006)

- **Also called:** custom curve
- **What it is:** Any curve set by two control points, P1 and P2.
- **What it looks like / how it works:** A curve defined by four numbers: two control points P1 (x1, y1) and P2 (x2, y2); the curve always runs from (0,0) to (1,1). x is time, y is progress. Example: cubic-bezier(0.2, 0.8, 0.2, 1) rises fast, then eases out. A y value outside 0–1 makes the motion overshoot or pull back.
- **Use when:** You need a precise feel that the named keywords don't give.
- **In code:** `cubic-bezier(.2,.8,.2,1)`; Framer Motion `ease: [0.2, 0.8, 0.2, 1]`.

### Expo out (#007)

- **Also called:** emphasized decelerate
- **What it is:** Very fast start, long soft landing; snappy and premium.
- **What it looks like / how it works:** Extremely fast at the start, then a long, soft deceleration into place, cubic-bezier(0.16, 1, 0.3, 1). Most of the distance is covered in the first quarter of the time.
- **Use when:** Premium-feeling entrances, menus, and drawers.
- **In code:** `cubic-bezier(.16,1,.3,1)` (often called easeOutExpo).

### Overshoot (#008)

- **Also called:** back out
- **What it is:** Shoots past the target, then settles back into place.
- **What it looks like / how it works:** Moves past the target by about 10% and then settles back, cubic-bezier(0.34, 1.56, 0.64, 1). The y value 1.56 above 1 creates the overshoot.
- **Use when:** Playful pops, badges, and small elements that should feel springy.
- **In code:** `cubic-bezier(.34,1.56,.64,1)` (easeOutBack); GSAP `back.out(1.7)`.

### Anticipation (#009)

- **Also called:** back in, wind-up
- **What it is:** Pulls back slightly before moving, like winding up a throw.
- **What it looks like / how it works:** First moves slightly backward (the opposite way), then shoots forward to the end, cubic-bezier(0.36, 0, 0.66, -0.56). The negative y value creates the wind-up.
- **Use when:** Exits and actions that need a cartoon-like wind-up; use lightly.
- **In code:** `cubic-bezier(.36,0,.66,-.56)` (easeInBack); GSAP `back.in(1.7)`.

### Bounce (#010)

- **Also called:** —
- **What it is:** Hits the end and bounces like a dropped ball; use sparingly.
- **What it looks like / how it works:** Reaches the end, then bounces back up a few times with smaller and smaller hops, like a dropped ball.
- **Use when:** Rare playful moments; avoid for routine UI.
- **In code:** GSAP `ease: "bounce.out"`; CSS `linear()` with many points.

### Elastic (#011)

- **Also called:** —
- **What it is:** Snaps past the target and wobbles like a rubber band.
- **What it looks like / how it works:** Overshoots the target and wobbles back and forth around it several times before settling, like a plucked rubber band.
- **Use when:** Very playful emphasis; avoid in productivity UI.
- **In code:** GSAP `ease: "elastic.out(1, 0.3)"`.

### Steps (#012)

- **Also called:** stepped easing
- **What it is:** Jumps in discrete steps instead of gliding; sprites, typewriters.
- **What it looks like / how it works:** Instead of gliding, the value jumps in a set number of equal steps, like a staircase on the graph. With steps(5), it holds still, jumps, holds, and so on five times.
- **Use when:** Sprite-sheet animations, typewriter text, clock ticks.
- **In code:** `animation-timing-function: steps(5, end)`.

## 2. Springs & Timing

Physics-based motion, and when each piece starts and stops.

### Spring (#013)

- **Also called:** spring physics
- **What it is:** Motion driven by stiffness, damping, and mass instead of a fixed curve.
- **What it looks like / how it works:** Motion is calculated like a weight on a spring instead of a fixed curve: it accelerates toward the target, may overshoot, and settles. Duration comes from the physics, not a set time. The PDF example uses stiffness 170, damping 14, mass 1, which overshoots slightly and settles.
- **Use when:** Natural-feeling UI motion that can be interrupted and redirected.
- **In code:** Framer Motion `transition: { type: "spring", stiffness: 170, damping: 14 }`; React Spring; SwiftUI `.spring()`.

### Stiffness (#014)

- **Also called:** tension
- **What it is:** How hard the spring pulls toward its target; higher feels snappier.
- **What it looks like / how it works:** How strongly the spring pulls toward its target. The PDF compares stiffness 60 (slow, lazy), 180, and 500 (fast, snappy) with the same damping and mass.
- **Use when:** Making spring motion quicker (higher) or more relaxed (lower).
- **In code:** `stiffness: 300` (Framer Motion default is 100).

### Damping (#015)

- **Also called:** friction
- **What it is:** Resistance that calms the spring; low bounces, high settles slowly.
- **What it looks like / how it works:** Friction that calms the spring. The PDF compares damping 4 (bounces back and forth many times), 14 (one small overshoot), and 40 (no bounce, creeps slowly into place).
- **Use when:** Controlling how much a spring bounces.
- **In code:** `damping: 20` (Framer Motion default is 10).

### Mass (#016)

- **Also called:** —
- **What it is:** Weight of the moving object; heavier feels slower and more lazy.
- **What it looks like / how it works:** How heavy the moving object is. The PDF compares mass 0.4 (light, quick), 1, and 3 (heavy, slow to start and stop, bigger swings).
- **Use when:** Making motion feel light or weighty.
- **In code:** `mass: 1` (default).

### Bouncy spring (#017)

- **Also called:** underdamped
- **What it is:** Low damping lets it oscillate past the target a few times.
- **What it looks like / how it works:** A spring with low damping that swings past the target and oscillates a few times, each swing smaller, before stopping. The PDF uses stiffness 200, damping 6.
- **Use when:** Playful, energetic motion.
- **In code:** Framer Motion `bounce: 0.5` (with `duration`), or low `damping`.

### Critically damped (#018)

- **Also called:** no-bounce spring
- **What it is:** Fastest settle with zero overshoot; a calm, natural default.
- **What it looks like / how it works:** A spring with exactly enough damping to reach the target as fast as possible without any overshoot. The rule: damping ≈ 2 × √(stiffness × mass); for stiffness 200, mass 1, damping ≈ 28.
- **Use when:** Calm, natural default motion with no bounce.
- **In code:** Framer Motion `bounce: 0`; `damping: 2 * Math.sqrt(stiffness * mass)`.

### Velocity (#019)

- **Also called:** initial velocity
- **What it is:** Speed handed in at the start, e.g. from a flick, so motion continues.
- **What it looks like / how it works:** The speed the object already has when the spring starts, for example from a finger flick. With the same spring, starting at rest gives a smooth rise; starting with high velocity makes it shoot further first and overshoot more.
- **Use when:** Carrying gesture speed into the animation after a drag or swipe.
- **In code:** `velocity: 800` (px/s); Framer Motion passes drag velocity automatically.

### Rest threshold (#020)

- **Also called:** settle
- **What it is:** Distance and speed below which a spring counts as finished.
- **What it looks like / how it works:** The cut-off for "done": once the spring is within a small distance of the target (rest delta, e.g. 0.01) and moving slower than a small speed (rest speed), it snaps to the end and stops. The PDF shows this as a thin band around the target line.
- **Use when:** Stopping springs from running invisibly for a long time.
- **In code:** Framer Motion `restDelta: 0.01, restSpeed: 0.01`.

### Duration (#021)

- **Also called:** —
- **What it is:** How long an animation runs; most UI motion is 150–400ms.
- **What it looks like / how it works:** How long the animation runs. The PDF scale: 100 ms for micro changes like toggles, 200 ms for small hover and fade effects, 300 ms for medium changes like opening a modal, 500 ms for large page-level moves.
- **Use when:** Most UI motion should be 150–400 ms; larger distances get longer times.
- **In code:** Tailwind `duration-300`; CSS `transition-duration: 0.3s`.

### Delay (#022)

- **Also called:** transition-delay
- **What it is:** Wait time before an animation begins.
- **What it looks like / how it works:** A wait before the animation starts. The PDF shows a bar that starts at 150 ms and then runs 300 ms.
- **Use when:** Sequencing elements or avoiding flicker on quick hovers.
- **In code:** Tailwind `delay-150`; Framer Motion `delay: 0.15`.

### Stagger (#023)

- **Also called:** —
- **What it is:** The same animation started on each item a fixed offset apart.
- **What it looks like / how it works:** The same animation applied to a list of items, each starting a fixed offset after the previous one, e.g. +50 ms each. On a timeline the bars form a diagonal staircase.
- **Use when:** Lists, grids, and menus appearing as a cascade.
- **In code:** Framer Motion `staggerChildren: 0.05`; GSAP `stagger: 0.05`.

```text
item 1  [=====]
item 2    [=====]
item 3      [=====]
item 4        [=====]
        +50ms each
```

### Choreography (#024)

- **Also called:** orchestration
- **What it is:** Planned order and timing of many elements, read as one move.
- **What it looks like / how it works:** A planned order for many elements so they read as one movement. The PDF timeline: header first, then image, then title, then body text, then button, each slightly later.
- **Use when:** Page entrances and complex transitions with many parts.
- **In code:** Framer Motion `delayChildren` and variants; GSAP `timeline()`.

### Overlap (#025)

- **Also called:** offset, position parameter
- **What it is:** Starting the next step before the last ends so motion flows.
- **What it looks like / how it works:** The next step starts before the previous one ends. In a plain sequence, bar B starts after bar A finishes; with overlap, B starts 0.2 s before A ends, so the motions blend.
- **Use when:** Making sequences feel fluid instead of robotic.
- **In code:** GSAP `tl.to(b, {…}, "-=0.2")` (position parameter).

### Squash & stretch (#026)

- **Also called:** —
- **What it is:** Deforming on speed and impact to show weight and flexibility.
- **What it looks like / how it works:** A shape deforms with motion: a ball stretches tall and thin while falling fast, squashes flat and wide when it hits the ground (e.g. scaleY 0.7, scaleX 1.3), then returns to round.
- **Use when:** Giving playful objects weight and elasticity.
- **In code:** Keyframes on `scaleX`/`scaleY` at the moment of impact.

### Follow-through (#027)

- **Also called:** overlapping action
- **What it is:** Loose parts keep moving briefly after the main body stops.
- **What it looks like / how it works:** When the main body stops, loose parts (hair, a tail, a child element) keep moving a little and settle slightly later, because they were dragged along.
- **Use when:** Making motion feel organic, e.g. a card's contents settling just after the card.
- **In code:** Give children a slightly later transition (e.g. `delay: 0.05`) or a softer spring.

### Arcs (#028)

- **Also called:** —
- **What it is:** Natural movement travels along curves, not straight lines.
- **What it looks like / how it works:** Natural movement follows a curved path rather than a straight line, like a thrown ball tracing an arch from start to end.
- **Use when:** Moving objects across the screen in a lively, natural way.
- **In code:** CSS `offset-path`; GSAP MotionPathPlugin.

## 3. Keyframes & Transforms

Key states, in-betweens, and the transform properties that move things.

### Keyframes (#029)

- **Also called:** —
- **What it is:** Named states at points in time; the engine fills in the rest.
- **What it looks like / how it works:** Named states at points in time, e.g. at 0% scale 1, at 50% scale 1.2, at 100% scale 1. The engine fills in every frame between them.
- **Use when:** Multi-step animations such as pulses, pops, and shakes.
- **In code:** `@keyframes pop { 50% { transform: scale(1.2) } }`; Framer Motion `scale: [1, 1.2, 1]`.

### Tweening (#030)

- **Also called:** interpolation, in-betweening
- **What it is:** Computing every frame between a start value and an end value.
- **What it looks like / how it works:** Given a start value (x = 0) and an end value (x = 100), the engine computes every in-between frame using the easing curve, so the element glides between them.
- **Use when:** Any animation between two values.
- **In code:** GSAP `gsap.to(el, { x: 100 })`; Framer Motion `animate(x, 100)`.

### Keyframe offsets (#031)

- **Also called:** times
- **What it is:** Where each keyframe sits on the timeline, as a percent or fraction.
- **What it looks like / how it works:** Where each keyframe sits on the timeline, as fractions from 0 to 1. With times [0, 0.3, 1], the second keyframe is reached at 30% of the duration, so the first move is quick and the second slower.
- **Use when:** Uneven pacing between keyframes.
- **In code:** Framer Motion `times: [0, 0.3, 1]`; CSS percentages in `@keyframes`.

### Translate (#032)

- **Also called:** move
- **What it is:** Moves an element along x, y, or z without affecting layout.
- **What it looks like / how it works:** Moves an element left/right (x), up/down (y), or toward/away (z) without changing the layout around it; neighbors don't move.
- **Use when:** Sliding, nudging, and moving elements cheaply.
- **In code:** Tailwind `translate-x-8`; Framer Motion `x: 100`; `transform: translateX(100px)`.

### Scale (#033)

- **Also called:** —
- **What it is:** Grows or shrinks an element from its transform origin.
- **What it looks like / how it works:** Makes an element bigger or smaller from its transform origin (the center by default). scale 1 is normal, 0.95 is 5% smaller, 1.2 is 20% bigger.
- **Use when:** Pops, press feedback, zoom-in entrances.
- **In code:** Tailwind `scale-95`; Framer Motion `scale: 1.2`.

### Rotate (#034)

- **Also called:** —
- **What it is:** Spins an element around its origin, in degrees or turns.
- **What it looks like / how it works:** Spins an element around its origin by an angle, e.g. 45° or a quarter turn (90°); 360° is a full turn.
- **Use when:** Chevrons flipping, spinners, playful tilts.
- **In code:** Tailwind `rotate-45`; Framer Motion `rotate: 90`.

### Skew (#035)

- **Also called:** shear
- **What it is:** Slants an element along x or y; good for speed and italic energy.
- **What it looks like / how it works:** Slants an element sideways so a rectangle becomes a parallelogram, e.g. skewX(−12°), like italic text.
- **Use when:** Conveying speed or dynamic energy.
- **In code:** Tailwind `skew-x-12`; Framer Motion `skewX: -12`.

### Transform origin (#036)

- **Also called:** pivot
- **What it is:** The anchor point that scale and rotate happen around.
- **What it looks like / how it works:** The fixed pivot point for scale and rotate. With origin at the center, a box grows evenly in all directions; with origin top-left, it grows out to the right and down from that corner.
- **Use when:** Menus that should grow out of their trigger, or hinges.
- **In code:** Tailwind `origin-top-left`; CSS `transform-origin: top left`.

### 3D flip (#037)

- **Also called:** perspective, rotateY
- **What it is:** Rotating in 3D with perspective, like turning a card over.
- **What it looks like / how it works:** A card rotates around its vertical axis with perspective, so one edge seems to come toward you and the other away, until the back face shows, like turning over a playing card.
- **Use when:** Card flips, reveals, and flip-to-see-details.
- **In code:** Parent `perspective: 800px`; child `rotateY(180deg)` with `backface-visibility: hidden`.

### Transform order (#038)

- **Also called:** —
- **What it is:** Transforms apply right to left, so swapping their order changes the result.
- **What it looks like / how it works:** Transforms are applied right to left. rotate(45deg) translateX(50px) first moves the box right, then rotates it around its origin; swapping the order puts it in a different final spot.
- **Use when:** Debugging why a combined transform lands in the wrong place.
- **In code:** `transform: rotate(45deg) translateX(50px)`.

### Motion path (#039)

- **Also called:** offset-path
- **What it is:** Moves an element along a drawn curve instead of a straight line.
- **What it looks like / how it works:** The element travels along a drawn curve, such as an S-shaped path, and can turn to face the direction of travel.
- **Use when:** Paper planes, guided tours, decorative paths.
- **In code:** `offset-path: path("M0,0 C…"); offset-distance: 0% → 100%`.

### Timeline (#040)

- **Also called:** sequence
- **What it is:** A container that orders many tweens on one shared clock.
- **What it looks like / how it works:** A container with one shared clock that holds many tweens laid out in order, like tracks in a video editor. Controlling the timeline (play, pause, reverse) controls all of them together.
- **Use when:** Complex sequences that must stay in sync.
- **In code:** `const tl = gsap.timeline(); tl.to(a, {…}).to(b, {…})`.

### Iteration count (#041)

- **Also called:** repeat, loop
- **What it is:** How many times an animation plays; infinite loops forever.
- **What it looks like / how it works:** How many times an animation plays: once, a set number (3), or forever (infinite).
- **Use when:** Loops for loaders; a few repeats for attention.
- **In code:** CSS `animation-iteration-count: infinite`; Framer Motion `repeat: Infinity`.

### Alternate (#042)

- **Also called:** yoyo, ping-pong
- **What it is:** Each repeat plays in reverse, so motion swings back and forth.
- **What it looks like / how it works:** Every other repeat plays backward, so motion swings forth and back (A→B, B→A) instead of jumping back to the start.
- **Use when:** Breathing, floating, and pulsing loops.
- **In code:** CSS `animation-direction: alternate`; GSAP `yoyo: true`; Framer Motion `repeatType: "reverse"`.

### Fill mode (#043)

- **Also called:** animation-fill-mode
- **What it is:** Whether start or end styles apply before and after it runs.
- **What it looks like / how it works:** Decides whether the animation's styles stick outside its run. With "forwards", the element keeps the last keyframe after it ends; with "backwards", it shows the first keyframe during the delay; "both" does both.
- **Use when:** Stopping elements from snapping back after a CSS animation ends.
- **In code:** `animation-fill-mode: forwards`.

### Reverse (#044)

- **Also called:** timeScale
- **What it is:** Plays a timeline backward, or faster or slower, from the playhead.
- **What it looks like / how it works:** Plays a timeline backward from where the playhead is, or changes its speed (timeScale 2 is double speed, 0.5 half speed).
- **Use when:** Closing a menu with the same animation that opened it; slow motion debugging.
- **In code:** GSAP `tl.reverse()`, `tl.timeScale(2)`.

## 4. Enter, Exit & Layout

How elements appear, leave, resize, and move between layouts.

### Fade (#045)

- **Also called:** opacity transition
- **What it is:** Animating opacity in or out; the safest, quietest transition.
- **What it looks like / how it works:** The element smoothly goes from invisible (opacity 0) to visible (1) or back, without moving.
- **Use when:** The safest default enter/exit; also the reduced-motion fallback.
- **In code:** Tailwind `transition-opacity`; Framer Motion `opacity: 0 → 1`.

### Enter & exit (#046)

- **Also called:** mount, unmount
- **What it is:** Separate motions for appearing and leaving; exits run faster.
- **What it looks like / how it works:** Separate animations for appearing (mount) and leaving (unmount). Entering is usually a little slower with ease-out; exiting is faster with ease-in, e.g. 250 ms in and 150 ms out.
- **Use when:** Any element that is added to or removed from the page.
- **In code:** Framer Motion `initial`, `animate`, `exit` inside `<AnimatePresence>`.

### Slide in (#047)

- **Also called:** drawer, sheet
- **What it is:** Moves in from an edge, usually the edge it belongs to.
- **What it looks like / how it works:** The element enters from outside a screen edge and moves into place, e.g. a drawer slides in from the right, from fully off-screen (translate 100%) to 0.
- **Use when:** Drawers, sheets, side panels, and toasts.
- **In code:** Tailwind `translate-x-full` → `translate-x-0`.

### Scale in (#048)

- **Also called:** zoom in
- **What it is:** Grows slightly from 95% while fading in; ideal for dialogs and menus.
- **What it looks like / how it works:** The element starts slightly small (95%) and transparent, then grows to full size while fading in, appearing to come toward you.
- **Use when:** Dialogs, popovers, and menus.
- **In code:** Tailwind `scale-95 opacity-0` → `scale-100 opacity-100`.

### Pop in (#049)

- **Also called:** spring scale
- **What it is:** Scales up past full size and springs back; playful emphasis.
- **What it looks like / how it works:** The element grows from 0 past full size (to about 115%) and springs back to 100%, a bouncy appearance.
- **Use when:** Badges, stickers, and playful confirmations.
- **In code:** Framer Motion `scale: [0, 1.15, 1]` or a spring.

### Blur in (#050)

- **Also called:** focus in
- **What it is:** Starts blurred and sharpens while fading in; soft and cinematic.
- **What it looks like / how it works:** The element starts blurry and transparent, then sharpens into focus as it fades in.
- **Use when:** Soft, cinematic entrances for headlines or images.
- **In code:** Tailwind `blur-sm opacity-0` → `blur-none opacity-100`; `filter: blur(8px)`.

### Clip reveal (#051)

- **Also called:** wipe
- **What it is:** Uncovers content by animating a clip-path mask across it.
- **What it looks like / how it works:** Content is uncovered by an expanding mask, e.g. a wipe from left to right where the visible part grows like a curtain opening.
- **Use when:** Image and headline reveals.
- **In code:** `clip-path: inset(0 100% 0 0)` → `inset(0 0 0 0)`.

### Collapse & expand (#052)

- **Also called:** accordion
- **What it is:** Animates a section open or shut so content below slides with it.
- **What it looks like / how it works:** A section smoothly grows from zero height to its full height (or shrinks back), and content below it slides down or up with it.
- **Use when:** Accordions, collapsible panels, "show more".
- **In code:** CSS grid trick `grid-rows-[0fr]` → `grid-rows-[1fr]`; Radix `Collapsible` with height animation.

### Height auto (#053)

- **Also called:** interpolate-size
- **What it is:** Animating to a height the browser must measure.
- **What it looks like / how it works:** Animating to a height the browser has to measure (height: auto) normally jumps instead of animating. Newer CSS allows animating to auto directly.
- **Use when:** Expand/collapse with unknown content height.
- **In code:** `interpolate-size: allow-keywords`; or measure and animate the pixel height.

### Morph (#054)

- **Also called:** shape morph
- **What it is:** One shape smoothly becomes another, like a button becoming a panel.
- **What it looks like / how it works:** One shape smoothly turns into another, e.g. a round "+" button stretching and changing its corners into a wide panel.
- **Use when:** Buttons that expand into menus, icons that change shape.
- **In code:** Framer Motion `layoutId` with animated `borderRadius`; SVG path morphing (Flubber).

### Shared element (#055)

- **Also called:** container transform, hero
- **What it is:** One element travels between views, keeping context.
- **What it looks like / how it works:** One element visually travels from its spot on the first view to its spot on the next, e.g. a thumbnail growing into the large header image of the detail page.
- **Use when:** Opening an item into its detail view while keeping context.
- **In code:** Framer Motion `layoutId`; View Transitions `view-transition-name`.

### Layout animation (#056)

- **Also called:** auto layout
- **What it is:** Neighbors glide to new positions when layout changes.
- **What it looks like / how it works:** When an element is added, removed, or resized, its neighbors glide to their new positions instead of jumping.
- **Use when:** Lists, grids, and layouts that change shape.
- **In code:** Framer Motion `<motion.div layout>`; `auto-animate`.

### FLIP (#057)

- **Also called:** First-Last-Invert-Play
- **What it is:** Measure, invert with a transform, then play it back.
- **What it looks like / how it works:** A technique for animating layout changes cheaply: measure the element's First position, apply the change and measure the Last position, Invert by applying a transform that puts it back at the first position, then Play by animating the transform to zero.
- **Use when:** Implementing smooth layout animations by hand.
- **In code:** `getBoundingClientRect()` before/after plus a `transform` transition.

### Crossfade (#058)

- **Also called:** dissolve
- **What it is:** Old content fades out while new content fades in at the same spot.
- **What it looks like / how it works:** Old content fades out while new content fades in at the same spot, so for a moment both are partly visible.
- **Use when:** Swapping images, text, or views in place.
- **In code:** View Transitions `::view-transition-old` / `::view-transition-new` (default animation is a crossfade).

### List reorder (#059)

- **Also called:** sortable
- **What it is:** Items animate to their new slots when the order changes.
- **What it looks like / how it works:** When the list order changes (sorted, or an item moved), every item slides smoothly to its new slot.
- **Use when:** Sortable lists, leaderboards, reordering.
- **In code:** Framer Motion `<Reorder.Group>` or `layout`; FLIP.

### Exit before unmount (#060)

- **Also called:** AnimatePresence
- **What it is:** Keeps an element in the DOM until its exit animation finishes.
- **What it looks like / how it works:** A removed element stays on the page until its exit animation finishes; only then is it actually removed from the DOM.
- **Use when:** Any exit animation in React, which otherwise removes elements instantly.
- **In code:** Framer Motion `<AnimatePresence>` wrapping the conditional element.

## 5. Page & Scroll

Transitions between pages, and motion linked to scrolling.

### View Transitions API (#061)

- **Also called:** —
- **What it is:** Browser snapshots old and new states and animates between them.
- **What it looks like / how it works:** The browser takes a snapshot of the page before and after a change, then animates between the two images (crossfade by default; customizable per element).
- **Use when:** Page and state transitions with very little code.
- **In code:** `document.startViewTransition(() => updateDOM())`.

### Page transition (#062)

- **Also called:** route transition
- **What it is:** Animates between whole pages or routes instead of a hard cut.
- **What it looks like / how it works:** Instead of a hard cut when navigating, the old page animates out and the new page animates in (fade, slide, or shared elements).
- **Use when:** Multi-page sites and apps that should feel continuous.
- **In code:** CSS `@view-transition { navigation: auto }`; framework router transitions.

### Push & pop (#063)

- **Also called:** directional nav
- **What it is:** Forward screens slide in from the right; back slides them away.
- **What it looks like / how it works:** Going forward, the new screen slides in from the right over the old one (which shifts slightly left). Going back, the current screen slides away to the right, revealing the previous one.
- **Use when:** Hierarchical mobile navigation.
- **In code:** Direction-aware slide animations; iOS `UINavigationController` style.

### Fade-through (#064)

- **Also called:** —
- **What it is:** Old content fades out fully, then new content fades in; for unrelated views.
- **What it looks like / how it works:** The old content fades out completely first (about 90 ms), then the new content fades in (about 210 ms), often with a slight scale-up. They are never visible together.
- **Use when:** Switching between unrelated views, such as bottom-nav tabs.
- **In code:** Material fade-through: out 90 ms, in 210 ms.

### Scroll-driven animation (#065)

- **Also called:** scroll timeline
- **What it is:** Animation progress follows scroll position instead of a clock.
- **What it looks like / how it works:** Animation progress is driven by scroll position instead of time: 0% at the top of the scroll range, 100% at the bottom. Scrolling back reverses it.
- **Use when:** Progress bars, scroll effects, parallax without JavaScript.
- **In code:** `animation-timeline: scroll()`.

### View timeline (#066)

- **Also called:** view()
- **What it is:** Progress tracks an element as it crosses the viewport.
- **What it looks like / how it works:** Progress tracks one element as it moves through the viewport: starting as it enters at the bottom and finishing as it leaves at the top (or a chosen range).
- **Use when:** Reveal effects tied to an element's visibility.
- **In code:** `animation-timeline: view(); animation-range: entry 0% cover 50%`.

### Scrub (#067)

- **Also called:** —
- **What it is:** The animation playhead is tied directly to the scrollbar, both ways.
- **What it looks like / how it works:** The animation's playhead is locked to the scrollbar: scroll down a bit, it moves forward a bit; scroll back, it rewinds. Nothing plays on its own.
- **Use when:** Storytelling sections and product explainers.
- **In code:** GSAP `scrollTrigger: { scrub: true }`.

### Pin (#068)

- **Also called:** pinning
- **What it is:** Holds a section fixed while the user keeps scrolling through it.
- **What it looks like / how it works:** A section stays fixed in view while the user keeps scrolling, and the scrolling drives animations inside it; once done, the section releases and the page continues.
- **Use when:** Step-by-step product reveals and horizontal-scroll sections.
- **In code:** GSAP `scrollTrigger: { pin: true }`; CSS `position: sticky`.

### Parallax (#069)

- **Also called:** —
- **What it is:** Layers move at different speeds on scroll to fake depth.
- **What it looks like / how it works:** Background layers move slower than the foreground while scrolling, creating an illusion of depth.
- **Use when:** Hero sections and storytelling pages; use subtly.
- **In code:** Framer Motion `useTransform(scrollY, [0, 500], [0, -100])`.

### Scroll reveal (#070)

- **Also called:** reveal on scroll
- **What it is:** Elements fade and rise into place as they enter the viewport.
- **What it looks like / how it works:** As each element scrolls into view, it fades in and rises a short distance (about 16–24 px) into place, once.
- **Use when:** Marketing pages and long content.
- **In code:** Framer Motion `whileInView`; IntersectionObserver adding a class.

### Sticky scrollytelling (#071)

- **Also called:** scrollytelling
- **What it is:** Text steps scroll past a sticky graphic that updates.
- **What it looks like / how it works:** A graphic (chart or map) stays fixed on one side while blocks of text scroll past on the other; as each text step reaches the middle, the graphic updates to match.
- **Use when:** Data stories and explainers.
- **In code:** `position: sticky` graphic plus step triggers (Scrollama, IntersectionObserver).

### Scroll progress (#072)

- **Also called:** reading progress
- **What it is:** A bar that fills as the reader moves through the page.
- **What it looks like / how it works:** A thin bar along the top edge of the page fills from left to right as the reader scrolls from top to bottom.
- **Use when:** Long articles and docs.
- **In code:** Framer Motion `scaleX: scrollYProgress` with `transform-origin: left`.

### Split text reveal (#073)

- **Also called:** text animation
- **What it is:** Words or letters animate in one by one with a stagger.
- **What it looks like / how it works:** A headline appears word by word or letter by letter, each piece fading and rising in slightly after the previous one.
- **Use when:** Hero headlines and key statements.
- **In code:** GSAP `SplitText` with `stagger: 0.03`; split into spans and stagger.

### Count-up (#074)

- **Also called:** number ticker
- **What it is:** Numbers roll up to their final value to draw the eye.
- **What it looks like / how it works:** A number counts up quickly from 0 to its final value (e.g. 1,250), slowing as it arrives, with fixed-width digits so it doesn't jitter.
- **Use when:** Stats and KPIs that should draw attention.
- **In code:** Framer Motion `animate(0, 1250, { onUpdate })`; `tabular-nums`.

### Scroll snap (#075)

- **Also called:** snap points
- **What it is:** Scrolling settles exactly on items instead of stopping anywhere.
- **What it looks like / how it works:** After a scroll or swipe stops, the container settles exactly on the nearest item edge or center, never halfway between items.
- **Use when:** Carousels, galleries, full-page sections.
- **In code:** Tailwind `snap-x snap-mandatory` with `snap-center` on items.

### Smooth scroll (#076)

- **Also called:** eased scroll
- **What it is:** Anchor jumps glide with easing instead of snapping.
- **What it looks like / how it works:** Clicking an in-page link glides the page to the target with easing, instead of jumping instantly.
- **Use when:** Anchor links and "back to top".
- **In code:** `scroll-behavior: smooth`; `element.scrollIntoView({ behavior: "smooth" })`.

## 6. Interaction & Feedback

Small motions that answer a hover, tap, or change of state.

### Hover lift (#077)

- **Also called:** raise on hover
- **What it is:** Card rises a few pixels and its shadow grows under the pointer.
- **What it looks like / how it works:** When the pointer is over a card, it rises a few pixels (about 4 px) and its shadow grows larger and softer, as if lifted.
- **Use when:** Clickable cards and tiles.
- **In code:** Tailwind `transition hover:-translate-y-1 hover:shadow-lg`.

### Press feedback (#078)

- **Also called:** tap, active state
- **What it is:** Control shrinks slightly while pressed so taps feel physical.
- **What it looks like / how it works:** While a button is held down, it shrinks slightly (to about 95%) and springs back on release.
- **Use when:** Making taps and clicks feel physical.
- **In code:** Tailwind `active:scale-95`; Framer Motion `whileTap={{ scale: 0.95 }}`.

### Ripple (#079)

- **Also called:** ink ripple
- **What it is:** A circle spreads from the touch point across the control.
- **What it looks like / how it works:** A circle of slightly darker color spreads out from the exact tap point across the button and fades.
- **Use when:** Material-style touch feedback.
- **In code:** MUI `TouchRipple`; Material ripple.

### Magnetic button (#080)

- **Also called:** —
- **What it is:** Button leans toward the nearby cursor, then snaps back on leave.
- **What it looks like / how it works:** When the cursor gets near, the button shifts toward it by a fraction of the distance (e.g. 30% of the pointer offset); when the cursor leaves, it springs back to center.
- **Use when:** Playful hero buttons on marketing sites; not for dense UI.
- **In code:** Set `x`/`y` = pointer offset × 0.3 with a spring.

### Cursor follower (#081)

- **Also called:** custom cursor
- **What it is:** A custom dot or shape trails the pointer with a springy lag.
- **What it looks like / how it works:** A custom dot or shape follows the mouse with a springy delay, trailing behind fast movements and catching up when the mouse stops.
- **Use when:** Creative portfolio and brand sites.
- **In code:** Framer Motion `useSpring(mouseX)`, `useSpring(mouseY)`.

### Micro-interaction (#082)

- **Also called:** —
- **What it is:** A tiny trigger-to-feedback moment, like copy turning into copied.
- **What it looks like / how it works:** One small trigger and its feedback: e.g. clicking a "Copy" button turns its icon into a check and its label into "Copied", then it resets after about 2 seconds.
- **Use when:** Confirming small actions in place.
- **In code:** Trigger → feedback → reset, with short state animations.

### Toggle slide (#083)

- **Also called:** switch
- **What it is:** Knob slides across while the track color cross-fades.
- **What it looks like / how it works:** In a switch, the round knob slides from left to right while the track's color crossfades from grey to the accent color.
- **Use when:** Every toggle switch.
- **In code:** Tailwind `translate-x-5 transition-transform` on the knob plus `transition-colors` on the track.

### Checkmark draw (#084)

- **Also called:** path drawing
- **What it is:** A stroke draws itself along its path, like a check being written.
- **What it looks like / how it works:** A check mark (or any line icon) appears as if being drawn: the stroke grows along its path from start to end.
- **Use when:** Success confirmations and signatures.
- **In code:** Framer Motion `pathLength: 0 → 1`; `stroke-dashoffset` animation.

### Icon morph (#085)

- **Also called:** menu to close
- **What it is:** One icon transforms into another, like a hamburger turning into an X.
- **What it looks like / how it works:** One icon smoothly becomes another. Hamburger to X: the top and bottom lines rotate +45° and −45° to cross, while the middle line fades out.
- **Use when:** Menu toggles, play/pause, expand/collapse.
- **In code:** Animate each line's `rotate` and `opacity`; or an SVG/Lottie morph.

### Like burst (#086)

- **Also called:** celebration
- **What it is:** Heart pops with a ring of particles when liked.
- **What it looks like / how it works:** When liked, the heart scales up with a pop, fills with red, and a ring of small dots or particles bursts outward from it and fades.
- **Use when:** Likes, favorites, and celebrations.
- **In code:** Scale pop keyframes plus a particle burst (e.g. `canvas-confetti`, `mo.js`).

### Error shake (#087)

- **Also called:** wiggle
- **What it is:** Field shakes side to side to say the input was rejected.
- **What it looks like / how it works:** A rejected input quickly shakes left and right a few times with decreasing distance, e.g. x: 0, −8, 8, −6, 6, 0 px, about 400 ms total.
- **Use when:** Wrong password or invalid input.
- **In code:** Framer Motion `animate={{ x: [0, -8, 8, -6, 6, 0] }}`.

### Attention pulse (#088)

- **Also called:** ping
- **What it is:** Rings expand and fade from a dot to call attention to it.
- **What it looks like / how it works:** Rings expand outward from a dot and fade, over and over, like a radar ping.
- **Use when:** Calling attention to a live status or a new feature hotspot.
- **In code:** Tailwind `animate-ping` (rings) or `animate-pulse` (fading).

### Badge bump (#089)

- **Also called:** count change
- **What it is:** Count badge pops briefly when its number changes.
- **What it looks like / how it works:** When a count badge's number changes, the badge briefly scales up (to about 130%) and back down.
- **Use when:** Notification and cart counts.
- **In code:** Framer Motion `key={count}` with `scale: [1, 1.3, 1]`.

### Hover tilt (#090)

- **Also called:** 3D tilt
- **What it is:** Card tilts in 3D toward the pointer, often with a glare.
- **What it looks like / how it works:** A card tilts in 3D toward the pointer: rotateX and rotateY follow the pointer position, often with a light glare that moves across it.
- **Use when:** Showcase cards, product images, collectibles.
- **In code:** Map pointer offset to `rotateX`/`rotateY` with `perspective`; `react-parallax-tilt`.

### Tooltip delay (#091)

- **Also called:** hover intent
- **What it is:** Waits briefly before showing, so passing hovers don’t flash.
- **What it looks like / how it works:** The tooltip waits a short time (e.g. 300 ms) after the pointer arrives before showing, so moving the mouse across the page doesn't flash tooltips everywhere.
- **Use when:** All hover tooltips.
- **In code:** Radix `delayDuration: 300`.

### Focus transition (#092)

- **Also called:** focus ring animation
- **What it is:** The focus ring grows in smoothly when a control gains focus.
- **What it looks like / how it works:** When a control receives keyboard focus, its focus ring grows in smoothly (e.g. from 0 to 2 px) instead of appearing instantly.
- **Use when:** Polished focus states.
- **In code:** Tailwind `focus-visible:ring-2 transition-shadow`.

## 7. Loading & Progress

Motion that fills waiting time and shows that work is happening.

### Skeleton shimmer (#093)

- **Also called:** shimmer
- **What it is:** Grey placeholder shapes with a light sheen sweeping across.
- **What it looks like / how it works:** Grey placeholder shapes with a lighter diagonal band sweeping from left to right across them, over and over, while content loads.
- **Use when:** Loading screens with a known layout.
- **In code:** Gradient background animated with `translateX(-100%)` → `translateX(100%)`.

### Pulse placeholder (#094)

- **Also called:** skeleton pulse
- **What it is:** Placeholder blocks gently fade in and out while loading.
- **What it looks like / how it works:** Grey placeholder blocks that slowly fade between lighter and darker, breathing, while content loads.
- **Use when:** A simpler alternative to shimmer.
- **In code:** Tailwind `animate-pulse`.

### Spinner (#095)

- **Also called:** loader
- **What it is:** Rotating ring for short, unknown waits; avoid for long loads.
- **What it looks like / how it works:** A ring with a colored arc that rotates continuously.
- **Use when:** Short waits of unknown length; avoid for long loads.
- **In code:** Tailwind `animate-spin`.

### Progress bar (#096)

- **Also called:** determinate
- **What it is:** Fills to show how much of a known task is done.
- **What it looks like / how it works:** A horizontal bar whose fill grows from left to right to show exact progress, e.g. 64%.
- **Use when:** Uploads, downloads, and tasks with known size.
- **In code:** `<progress value={64} max={100}>`; animate `width` or `scaleX`.

### Indeterminate progress (#097)

- **Also called:** —
- **What it is:** A segment slides back and forth when the length is unknown.
- **What it looks like / how it works:** A short colored segment slides repeatedly along the track from left to right, because the total length is unknown.
- **Use when:** Waiting without a known percentage.
- **In code:** MUI `LinearProgress variant="indeterminate"`; looping `translateX`.

### Progress ring (#098)

- **Also called:** circular progress
- **What it is:** A circular track whose stroke fills around to show completion.
- **What it looks like / how it works:** A circle with a grey track; a colored stroke fills around it clockwise from the top to show the percentage, often with the number in the center.
- **Use when:** Compact progress, timers, quotas.
- **In code:** SVG circle with animated `stroke-dashoffset`.

### Step progress (#099)

- **Also called:** stepper
- **What it is:** Connected steps whose line fills as each one completes.
- **What it looks like / how it works:** Numbered circles connected by a line; as each step finishes, the line between steps fills with color and the next circle lights up.
- **Use when:** Multi-step flows like checkout.
- **In code:** Transition the connector's `width` (or `scaleX`) between steps.

### Skeleton to content (#100)

- **Also called:** content swap
- **What it is:** Placeholders crossfade into real content with no layout shift.
- **What it looks like / how it works:** When data arrives, the grey placeholders crossfade into real content in the same boxes, so nothing jumps or shifts.
- **Use when:** Any skeleton-loaded screen.
- **In code:** Crossfade with identical box sizes (no layout shift).

### Typing indicator (#101)

- **Also called:** typing dots
- **What it is:** Three dots bounce in sequence to show someone is typing.
- **What it looks like / how it works:** Three small dots in a chat bubble that bounce up and down one after another (each about 0.15 s apart), in a wave.
- **Use when:** Showing that someone or an AI is typing.
- **In code:** Framer Motion `y: [0, -4, 0]` with `staggerChildren: 0.15`.

### Shimmer text (#102)

- **Also called:** thinking text
- **What it is:** A highlight glides across a status label while work is pending.
- **What it looks like / how it works:** A light highlight glides across a status label such as "Thinking…" or "Generating…", left to right, again and again.
- **Use when:** AI and long-running status messages.
- **In code:** `bg-clip-text` with an animated gradient `background-position`.

### Loading button (#103)

- **Also called:** pending state
- **What it is:** Button swaps its label for a spinner but keeps its exact width.
- **What it looks like / how it works:** After clicking, the button's label is replaced by a spinner, the button is disabled, and it keeps exactly the same width so nothing shifts.
- **Use when:** Form submits and async actions.
- **In code:** `disabled` + spinner + fixed width (or keep the label invisible to hold width).

### Success transition (#104)

- **Also called:** spinner to check
- **What it is:** The loading spinner resolves into a checkmark when work finishes.
- **What it looks like / how it works:** When the work finishes, the spinning ring stops and turns into a check mark that draws itself, often turning green.
- **Use when:** Confirming that a save or payment succeeded.
- **In code:** Swap spinner for an SVG check animated with `pathLength`.

### Blur-up image (#105)

- **Also called:** progressive image
- **What it is:** A tiny blurred preview sharpens as the full image loads in.
- **What it looks like / how it works:** A tiny, very blurry version of the image appears instantly; when the full image loads, it fades in sharp on top.
- **Use when:** Large images and galleries.
- **In code:** Next.js `<Image placeholder="blur" blurDataURL=…>`; BlurHash.

### Pull to refresh (#106)

- **Also called:** —
- **What it is:** Dragging a list down past the top reveals a spinner that reloads.
- **What it looks like / how it works:** Dragging down at the top of a list pulls it down with resistance, revealing a spinner above; releasing past a threshold reloads and the list springs back.
- **Use when:** Mobile feeds.
- **In code:** Overscroll pull detection → refresh; React Native `RefreshControl`.

### Staggered list load (#107)

- **Also called:** cascade in
- **What it is:** List items fade up one after another instead of all at once.
- **What it looks like / how it works:** List items appear one after another, each fading in and moving up slightly, about 40 ms apart.
- **Use when:** Lists and grids loading in.
- **In code:** Framer Motion `staggerChildren: 0.04`.

### Optimistic update (#108)

- **Also called:** —
- **What it is:** UI shows the result instantly, then confirms or rolls back.
- **What it looks like / how it works:** The UI shows the result of an action instantly (e.g. the new comment appears) and quietly confirms with the server; if the server fails, it rolls back and shows an error.
- **Use when:** Fast-feeling actions that rarely fail.
- **In code:** React `useOptimistic`; TanStack Query `onMutate`.

## 8. Gesture Motion

Direct manipulation: dragging, swiping, flinging, and pinching.

### Drag (#109)

- **Also called:** pan
- **What it is:** An element follows the pointer or finger while held.
- **What it looks like / how it works:** While held, the element follows the finger or pointer wherever it moves.
- **Use when:** Sliders, sheets, cards, and any movable object.
- **In code:** Framer Motion `drag`; `@use-gesture` `useDrag`.

### Drag constraints (#110)

- **Also called:** bounds
- **What it is:** Limits where a draggable element can go, like inside its parent.
- **What it looks like / how it works:** The draggable element can only move within set bounds, such as inside its parent box; dragged past, it stops or resists.
- **Use when:** Keeping draggable items in a container.
- **In code:** Framer Motion `dragConstraints={ref}`.

### Drag to reorder (#111)

- **Also called:** sortable list
- **What it is:** Lift an item, drag it, and the others make room.
- **What it looks like / how it works:** An item is lifted (slightly bigger, with a shadow) and dragged; other items slide aside to open a gap where it will drop.
- **Use when:** Reorderable lists and boards.
- **In code:** Framer Motion `Reorder.Item`; `dnd-kit` sortable.

### Swipe (#112)

- **Also called:** —
- **What it is:** A quick directional stroke that triggers an action past a threshold.
- **What it looks like / how it works:** A quick flick in one direction; if it goes far enough or fast enough (e.g. speed over 500 px/s), it triggers an action.
- **Use when:** Dismissing, navigating, or revealing with a gesture.
- **In code:** `onSwipe`; check `Math.abs(velocity) > 500`.

### Swipe to dismiss (#113)

- **Also called:** —
- **What it is:** A card dragged far or fast enough flies off and is removed.
- **What it looks like / how it works:** A card or notification is dragged sideways; past a threshold it flies off the screen and is removed, otherwise it springs back.
- **Use when:** Notifications, cards, and stacked decks.
- **In code:** Framer Motion `drag="x"` with `exit: { x: 400 }` when past the threshold.

### Swipe actions (#114)

- **Also called:** swipe to reveal
- **What it is:** Sliding a row sideways reveals actions like archive or delete.
- **What it looks like / how it works:** Sliding a list row sideways reveals colored action buttons (Archive, Delete) underneath at the edge.
- **Use when:** Quick actions on list rows on mobile.
- **In code:** Framer Motion `drag="x"` with actions behind the row.

### Fling (#115)

- **Also called:** throw
- **What it is:** Releasing with speed throws the element onward with momentum.
- **What it looks like / how it works:** Letting go of a dragged element while moving fast throws it onward in that direction with momentum.
- **Use when:** Flicking cards, carousels, or canvases.
- **In code:** Framer Motion `dragTransition: { power: 0.3 }`.

### Inertia (#116)

- **Also called:** momentum, decay
- **What it is:** Motion keeps going after release and slows gradually to a stop.
- **What it looks like / how it works:** After release, motion keeps going and slows down gradually to a stop, like a puck sliding on ice.
- **Use when:** Scrolling lists and flung objects.
- **In code:** Framer Motion `type: "inertia"` with `timeConstant`.

### Rubber-banding (#117)

- **Also called:** overscroll, elastic edge
- **What it is:** Pulling past an edge meets resistance, then springs back.
- **What it looks like / how it works:** Pulling past the edge of a list or bound still moves the content, but only a fraction of the finger's distance, as if stretching rubber; on release it snaps back.
- **Use when:** Scroll edges and drag bounds, to show the limit.
- **In code:** Framer Motion `dragElastic: 0.2`.

### Snap points (#118)

- **Also called:** snap to grid
- **What it is:** Released elements settle onto the nearest predefined position.
- **What it looks like / how it works:** After release, the element settles onto the nearest predefined position, such as a grid line or a slot.
- **Use when:** Grids, sliders with set values, sheets with set heights.
- **In code:** GSAP Draggable snap; Framer Motion `modifyTarget` rounding to a grid.

### Carousel paging (#119)

- **Also called:** slider
- **What it is:** Swiping moves one whole slide, with dots tracking the page.
- **What it looks like / how it works:** Swiping moves exactly one whole slide at a time; a row of dots below updates to show the current page.
- **Use when:** Image carousels and onboarding slides.
- **In code:** Embla Carousel; CSS scroll snap with pagination dots.

### Bottom sheet detents (#120)

- **Also called:** snap heights
- **What it is:** A draggable sheet that rests at fixed heights like peek, half, full.
- **What it looks like / how it works:** A bottom sheet that can be dragged and rests only at set heights: peek (about 25% of the screen), half (50%), and full (100%).
- **Use when:** Map apps and mobile detail panels.
- **In code:** `snapPoints: [0.25, 0.5, 1]` (vaul `snapPoints`).

### Pinch zoom (#121)

- **Also called:** pinch
- **What it is:** Two fingers spread or close to scale content around their midpoint.
- **What it looks like / how it works:** Two fingers spreading apart zoom the content in, centered on the point between the fingers; pinching together zooms out.
- **Use when:** Maps, photos, and canvases.
- **In code:** `@use-gesture` `usePinch`; scale around the gesture origin.

### Long press (#122)

- **Also called:** press and hold
- **What it is:** Holding past a short delay fills a ring and opens extra options.
- **What it looks like / how it works:** Holding a finger down for about 500 ms fills a small ring around the touch point; when full, an options menu (Copy, Share, Delete) opens.
- **Use when:** Secondary actions on touch screens.
- **In code:** `onLongPress` with a 500 ms timer.

### Double-tap (#123)

- **Also called:** —
- **What it is:** Two quick taps trigger a shortcut, like zoom or like.
- **What it looks like / how it works:** Two taps within about 300 ms trigger a shortcut, such as zooming in on a photo or liking a post.
- **Use when:** Quick shortcuts on media.
- **In code:** `onDoubleClick`; detect two taps within 300 ms.

### Edge swipe back (#124)

- **Also called:** back gesture
- **What it is:** Swiping from the left edge drags back to the last screen.
- **What it looks like / how it works:** Starting a swipe at the left edge of the screen drags the current screen to the right, revealing the previous screen beneath; releasing past halfway completes the "back".
- **Use when:** Mobile navigation stacks.
- **In code:** iOS interactive pop gesture; React Navigation `gestureEnabled`.

## 9. Loops, Performance & Tokens

Endless motion, 60fps rules, reduced motion, and shared tokens.

### Infinite loop (#125)

- **Also called:** loop
- **What it is:** Animation that repeats forever; keep it subtle and pausable.
- **What it looks like / how it works:** An animation that repeats forever, such as a slow rotation or a gentle float.
- **Use when:** Loaders and subtle ambient motion; make it pausable and quiet.
- **In code:** Framer Motion `repeat: Infinity`; Tailwind `animate-spin`.

### Marquee (#126)

- **Also called:** ticker, logo strip
- **What it is:** Content scrolls sideways in a seamless endless loop.
- **What it looks like / how it works:** A row of content (logos or text) slides sideways continuously. The row is duplicated, so when the first copy scrolls out, the second has taken its place and the loop is seamless.
- **Use when:** Logo strips, tickers, announcement banners.
- **In code:** Animate `translateX(0)` → `translateX(-50%)` with `linear infinite` on a doubled row.

### Lottie (#127)

- **Also called:** dotLottie
- **What it is:** Designer-made vector animation exported as JSON and played in code.
- **What it looks like / how it works:** A vector animation made by a designer (in After Effects or Lottie tools), exported as a JSON or .lottie file, and played back in code at any size.
- **Use when:** Illustrated animations, rich icons, onboarding art.
- **In code:** `<DotLottieReact src="x.lottie" autoplay loop />`; `lottie-web`.

### Frame rate (#128)

- **Also called:** 60fps
- **What it is:** How many frames are drawn per second; 60fps or more looks smooth.
- **What it looks like / how it works:** How many images are drawn each second. The PDF compares 60 fps (smooth, closely spaced positions) with 24 fps (fewer, more widely spaced positions, choppier). Many modern screens run at 120 Hz.
- **Use when:** Judging smoothness; aim for at least 60 fps.
- **In code:** 60 fps; 120 Hz (ProMotion).

### Frame budget (#129)

- **Also called:** 16.7ms
- **What it is:** Each frame must finish script, style, layout, and paint in about 16ms.
- **What it looks like / how it works:** At 60 fps, each frame has 1000 ms ÷ 60 ≈ 16.7 ms to run scripts, compute styles, lay out, and paint. Work longer than that causes a dropped frame.
- **Use when:** Keeping animation work small.
- **In code:** 16.7 ms at 60 fps; 8.3 ms at 120 fps.

### Compositor-only properties (#130)

- **Also called:** GPU-friendly
- **What it is:** Animate transform and opacity; they skip layout and paint.
- **What it looks like / how it works:** transform and opacity (and often filter) can be animated by the GPU compositor without recalculating layout or repainting, so they stay smooth. Animating width, height, top, or left forces layout every frame.
- **Use when:** Choosing which properties to animate.
- **In code:** Animate `transform`, `opacity`, `filter`.

### will-change (#131)

- **Also called:** layer hint
- **What it is:** Hints that an element will animate so it gets its own GPU layer.
- **What it looks like / how it works:** A hint to the browser that an element is about to animate, so it gets promoted to its own GPU layer in advance.
- **Use when:** Sparingly, on elements that animate often; remove it after.
- **In code:** `will-change: transform`.

### Jank (#132)

- **Also called:** dropped frames
- **What it is:** Visible stutter when frames miss their deadline and get skipped.
- **What it looks like / how it works:** Visible stutter: an animation that should glide jumps, because some frames took too long and were skipped.
- **Use when:** Diagnosing choppy motion (look for long tasks in the profiler).
- **In code:** DevTools Performance panel; long tasks; dropped frames.

### Layout thrash (#133)

- **Also called:** forced reflow
- **What it is:** Interleaved reads and writes force repeated layouts.
- **What it looks like / how it works:** Code that alternates reading layout (like offsetHeight) and writing styles in a loop forces the browser to recalculate layout again and again within one frame.
- **Use when:** Fixing slow animations and scroll handlers.
- **In code:** Batch all reads first, then all writes (fastdom).

### requestAnimationFrame (#134)

- **Also called:** rAF
- **What it is:** Runs your update just before the next repaint.
- **What it looks like / how it works:** A browser function that runs your update right before the next repaint, about 60 times per second, in sync with the screen.
- **Use when:** JavaScript-driven animation loops.
- **In code:** `function tick(){ …; requestAnimationFrame(tick) } requestAnimationFrame(tick)`.

### Rendering pipeline (#135)

- **Also called:** reflow vs repaint
- **What it is:** Style, layout, paint, composite; cheap motion skips most.
- **What it looks like / how it works:** The browser's steps each frame: Style → Layout (reflow) → Paint (repaint) → Composite. Changing width triggers all four; changing color skips layout; changing transform or opacity only composites.
- **Use when:** Choosing cheap properties to animate.
- **In code:** Avoid layout-triggering properties; prefer composite-only.

```text
width/height/top  → Style → Layout → Paint → Composite
color/background  → Style →          Paint → Composite
transform/opacity → Style →                  Composite
```

### prefers-reduced-motion (#136)

- **Also called:** reduced motion
- **What it is:** OS setting asking apps to cut large or vestibular motion.
- **What it looks like / how it works:** An operating-system accessibility setting where the user asks for less motion, because large movement can cause dizziness or nausea.
- **Use when:** Always check it before playing large or vestibular motion.
- **In code:** `@media (prefers-reduced-motion: reduce)`; Tailwind `motion-reduce:`.

### Reduced-motion fallback (#137)

- **Also called:** —
- **What it is:** Replace slides, zooms, and parallax with a simple fade.
- **What it looks like / how it works:** When reduced motion is on, large slides, zooms, parallax, and auto-playing loops are replaced with a simple quick fade (or no animation at all).
- **Use when:** Every animated component.
- **In code:** Framer Motion `useReducedMotion()` → use opacity only.

### Duration tokens (#138)

- **Also called:** motion tokens
- **What it is:** Named durations shared by design and code.
- **What it looks like / how it works:** Named durations shared everywhere, e.g. --duration-instant 75 ms, --duration-fast 150 ms, --duration-base 250 ms, --duration-slow 400 ms.
- **Use when:** Keeping timing consistent across a product.
- **In code:** `--duration-fast: 150ms`; `transition-duration: var(--duration-fast)`.

### Easing tokens (#139)

- **Also called:** —
- **What it is:** Named curves reused everywhere instead of ad-hoc bezier values.
- **What it looks like / how it works:** Named easing curves reused everywhere: standard cubic-bezier(0.42, 0, 0.58, 1), decelerate (0, 0, 0.58, 1), accelerate (0.42, 0, 1, 1), emphasized (0.16, 1, 0.3, 1).
- **Use when:** Keeping motion feel consistent.
- **In code:** `--ease-out: cubic-bezier(0,0,.58,1)`.

### Interruptible animation (#140)

- **Also called:** retargeting
- **What it is:** A new target mid-flight redirects smoothly, keeping velocity.
- **What it looks like / how it works:** If the target changes while an animation is running (e.g. the user clicks again), the motion bends smoothly toward the new target from where it is, keeping its current speed, instead of jumping back or restarting.
- **Use when:** Interactive UI where users act mid-animation.
- **In code:** Springs retarget naturally (Framer Motion, React Spring); avoid restarting keyframes.

## Alias index

Every alias, A to Z, with the term it means. Look up the user's wording here when it is not a term heading.

- 16.7ms → Frame budget (#129)
- 3D tilt → Hover tilt (#090)
- 60fps → Frame rate (#128)
- accelerate → Ease-in (#003)
- accordion → Collapse & expand (#052)
- active state → Press feedback (#078)
- AnimatePresence → Exit before unmount (#060)
- animation-fill-mode → Fill mode (#043)
- auto layout → Layout animation (#056)
- back gesture → Edge swipe back (#124)
- back in → Anticipation (#009)
- back out → Overshoot (#008)
- bounds → Drag constraints (#110)
- cascade in → Staggered list load (#107)
- celebration → Like burst (#086)
- circular progress → Progress ring (#098)
- container transform → Shared element (#055)
- content swap → Skeleton to content (#100)
- count change → Badge bump (#089)
- CSS default → Ease (#002)
- custom cursor → Cursor follower (#081)
- custom curve → Cubic-bezier (#006)
- decay → Inertia (#116)
- decelerate → Ease-out (#004)
- determinate → Progress bar (#096)
- directional nav → Push & pop (#063)
- dissolve → Crossfade (#058)
- dotLottie → Lottie (#127)
- drawer → Slide in (#047)
- dropped frames → Jank (#132)
- eased scroll → Smooth scroll (#076)
- elastic edge → Rubber-banding (#117)
- emphasized decelerate → Expo out (#007)
- First-Last-Invert-Play → FLIP (#057)
- focus in → Blur in (#050)
- focus ring animation → Focus transition (#092)
- forced reflow → Layout thrash (#133)
- friction → Damping (#015)
- GPU-friendly → Compositor-only properties (#130)
- hero → Shared element (#055)
- hover intent → Tooltip delay (#091)
- in-betweening → Tweening (#030)
- initial velocity → Velocity (#019)
- ink ripple → Ripple (#079)
- interpolate-size → Height auto (#053)
- interpolation → Tweening (#030)
- layer hint → will-change (#131)
- loader → Spinner (#095)
- logo strip → Marquee (#126)
- loop → Iteration count (#041)
- loop → Infinite loop (#125)
- menu to close → Icon morph (#085)
- momentum → Inertia (#116)
- motion tokens → Duration tokens (#138)
- mount → Enter & exit (#046)
- move → Translate (#032)
- no-bounce spring → Critically damped (#018)
- number ticker → Count-up (#074)
- offset → Overlap (#025)
- offset-path → Motion path (#039)
- opacity transition → Fade (#045)
- orchestration → Choreography (#024)
- overlapping action → Follow-through (#027)
- overscroll → Rubber-banding (#117)
- pan → Drag (#109)
- path drawing → Checkmark draw (#084)
- pending state → Loading button (#103)
- perspective → 3D flip (#037)
- pinch → Pinch zoom (#121)
- ping → Attention pulse (#088)
- ping-pong → Alternate (#042)
- pinning → Pin (#068)
- pivot → Transform origin (#036)
- position parameter → Overlap (#025)
- press and hold → Long press (#122)
- progressive image → Blur-up image (#105)
- rAF → requestAnimationFrame (#134)
- raise on hover → Hover lift (#077)
- reading progress → Scroll progress (#072)
- reduced motion → prefers-reduced-motion (#136)
- reflow vs repaint → Rendering pipeline (#135)
- repeat → Iteration count (#041)
- retargeting → Interruptible animation (#140)
- reveal on scroll → Scroll reveal (#070)
- rotateY → 3D flip (#037)
- route transition → Page transition (#062)
- scroll timeline → Scroll-driven animation (#065)
- scrollytelling → Sticky scrollytelling (#071)
- sequence → Timeline (#040)
- settle → Rest threshold (#020)
- shape morph → Morph (#054)
- shear → Skew (#035)
- sheet → Slide in (#047)
- shimmer → Skeleton shimmer (#093)
- skeleton pulse → Pulse placeholder (#094)
- slider → Carousel paging (#119)
- snap heights → Bottom sheet detents (#120)
- snap points → Scroll snap (#075)
- snap to grid → Snap points (#118)
- sortable → List reorder (#059)
- sortable list → Drag to reorder (#111)
- spinner to check → Success transition (#104)
- spring physics → Spring (#013)
- spring scale → Pop in (#049)
- standard → Ease-in-out (#005)
- stepped easing → Steps (#012)
- stepper → Step progress (#099)
- swipe to reveal → Swipe actions (#114)
- switch → Toggle slide (#083)
- tap → Press feedback (#078)
- tension → Stiffness (#014)
- text animation → Split text reveal (#073)
- thinking text → Shimmer text (#102)
- throw → Fling (#115)
- ticker → Marquee (#126)
- times → Keyframe offsets (#031)
- timeScale → Reverse (#044)
- transition-delay → Delay (#022)
- typing dots → Typing indicator (#101)
- underdamped → Bouncy spring (#017)
- unmount → Enter & exit (#046)
- view() → View timeline (#066)
- wiggle → Error shake (#087)
- wind-up → Anticipation (#009)
- wipe → Clip reveal (#051)
- yoyo → Alternate (#042)
- zoom in → Scale in (#048)

---

Motion & Animation Dictionary, Markdown companion to `motion-animation-dictionary.pdf`. 140 entries in 9 sections. By @tolewis (https://x.com/tolewis).
