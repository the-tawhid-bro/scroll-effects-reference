# Scroll Effects Reference

A practical reference of **20 scroll effects** for modern websites: what each one does, when to use it, and how to build it with CSS, GSAP ScrollTrigger, or Framer Motion.

Inspired by the "20 Scroll Effects Pt. 2" showcase by [@crownzdesigns](https://www.instagram.com/crownzdesigns/) — [watch the reel](https://www.instagram.com/reel/DhWTlKhho9L/). All clips in `clips/` are original animations generated with ffmpeg (`build_clips.py`) — no frames from the reel are used — and all notes, recipes, and example code here are original.

## Install the agent skill

One command installs the `scroll-effects` skill into your coding agent
(Claude Code, Codex, Cursor, and 75+ others) using the
[skills CLI](https://skills.sh):

```bash
npx skills add the-tawhid-bro/scroll-effects-reference
```

Add `-g` to install it for every project instead of just the current one:

```bash
npx skills add the-tawhid-bro/scroll-effects-reference -g
```

Prefer manual? Download just the skill file:

```bash
mkdir -p ~/.claude/skills/scroll-effects
curl -o ~/.claude/skills/scroll-effects/SKILL.md \
  https://raw.githubusercontent.com/the-tawhid-bro/scroll-effects-reference/main/skills/scroll-effects/SKILL.md
```

Or grab the full pack (clips + examples + skill) from the
[latest release](https://github.com/the-tawhid-bro/scroll-effects-reference/releases/latest),
or clone everything:

```bash
git clone https://github.com/the-tawhid-bro/scroll-effects-reference.git
```

## All 20 clips

Click a clip for the MP4. Every clip is an original ffmpeg animation.

<table>
<tr><td align="center"><a href="clips/sticky-headers.mp4"><img src="clips/sticky-headers.gif" width="210" alt="Sticky Headers clip"></a><br><b>1. Sticky Headers</b></td><td align="center"><a href="clips/footer-reveal.mp4"><img src="clips/footer-reveal.gif" width="210" alt="Footer Reveal clip"></a><br><b>2. Footer Reveal</b></td><td align="center"><a href="clips/scale-up-headline.mp4"><img src="clips/scale-up-headline.gif" width="210" alt="Scale-up Headline clip"></a><br><b>3. Scale-up Headline</b></td><td align="center"><a href="clips/card-flip-in.mp4"><img src="clips/card-flip-in.gif" width="210" alt="Card Flip In clip"></a><br><b>4. Card Flip In</b></td></tr>
<tr><td align="center"><a href="clips/skew-scroll.mp4"><img src="clips/skew-scroll.gif" width="210" alt="Skew Scroll clip"></a><br><b>5. Skew Scroll</b></td><td align="center"><a href="clips/expanding-video.mp4"><img src="clips/expanding-video.gif" width="210" alt="Expanding Video clip"></a><br><b>6. Expanding Video</b></td><td align="center"><a href="clips/cards-fan-out.mp4"><img src="clips/cards-fan-out.gif" width="210" alt="Cards Fan Out clip"></a><br><b>7. Cards Fan Out</b></td><td align="center"><a href="clips/timeline-fill.mp4"><img src="clips/timeline-fill.gif" width="210" alt="Timeline Fill clip"></a><br><b>8. Timeline Fill</b></td></tr>
<tr><td align="center"><a href="clips/text-mask-window.mp4"><img src="clips/text-mask-window.gif" width="210" alt="Text Mask Window clip"></a><br><b>9. Text Mask Window</b></td><td align="center"><a href="clips/zigzag-slide-in.mp4"><img src="clips/zigzag-slide-in.gif" width="210" alt="Zigzag Slide-in clip"></a><br><b>10. Zigzag Slide-in</b></td><td align="center"><a href="clips/pinned-phone.mp4"><img src="clips/pinned-phone.gif" width="210" alt="Pinned Phone clip"></a><br><b>11. Pinned Phone</b></td><td align="center"><a href="clips/3d-tilt-flatten.mp4"><img src="clips/3d-tilt-flatten.gif" width="210" alt="3D Tilt Flatten clip"></a><br><b>12. 3D Tilt Flatten</b></td></tr>
<tr><td align="center"><a href="clips/section-dots.mp4"><img src="clips/section-dots.gif" width="210" alt="Section Dots clip"></a><br><b>13. Section Dots</b></td><td align="center"><a href="clips/letter-spread.mp4"><img src="clips/letter-spread.gif" width="210" alt="Letter Spread clip"></a><br><b>14. Letter Spread</b></td><td align="center"><a href="clips/depth-tunnel.mp4"><img src="clips/depth-tunnel.gif" width="210" alt="Depth Tunnel clip"></a><br><b>15. Depth Tunnel</b></td><td align="center"><a href="clips/sticky-cta.mp4"><img src="clips/sticky-cta.gif" width="210" alt="Sticky CTA clip"></a><br><b>16. Sticky CTA</b></td></tr>
<tr><td align="center"><a href="clips/scrub-sequence.mp4"><img src="clips/scrub-sequence.gif" width="210" alt="Scrub Sequence clip"></a><br><b>17. Scrub Sequence</b></td><td align="center"><a href="clips/scatter-gallery.mp4"><img src="clips/scatter-gallery.gif" width="210" alt="Scatter Gallery clip"></a><br><b>18. Scatter Gallery</b></td><td align="center"><a href="clips/collapsing-strips.mp4"><img src="clips/collapsing-strips.gif" width="210" alt="Collapsing Strips clip"></a><br><b>19. Collapsing Strips</b></td><td align="center"><a href="clips/zoom-out-grid.mp4"><img src="clips/zoom-out-grid.gif" width="210" alt="Zoom-out Grid clip"></a><br><b>20. Zoom-out Grid</b></td></tr>
</table>

## What's in this repo

- **`clips/`** — one original animated clip per effect, generated with
  ffmpeg (`build_clips.py`): MP4 for direct use, GIF so it plays inline in
  this README. No third-party footage, so no copyright issues.
- **`examples/`** — ready-to-use code: one self-contained HTML file per
  effect (vanilla CSS/JS, no build step). Open
  [`examples/index.html`](examples/index.html) and scroll, or copy an example
  straight into your project.
- **`skills/scroll-effects/SKILL.md`** — an AI agent skill: how to choose an
  effect for a job, adapt the example to vanilla / Framer Motion / GSAP, and
  the rules that always apply. `AGENTS.md` points agents at it.

## The 20 effects

| # | Effect | Slug | Difficulty |
|---|--------|------|------------|
| 1 | [Sticky Headers](#1-sticky-headers) | `scroll/sticky-headers` | Easy |
| 2 | [Footer Reveal](#2-footer-reveal) | `scroll/footer-reveal` | Easy |
| 3 | [Scale-up Headline](#3-scale-up-headline) | `scroll/scale-up-headline` | Easy |
| 4 | [Card Flip In](#4-card-flip-in) | `scroll/card-flip-in` | Easy |
| 5 | [Skew Scroll](#5-skew-scroll) | `scroll/skew-scroll` | Medium |
| 6 | [Expanding Video](#6-expanding-video) | `scroll/expanding-video` | Medium |
| 7 | [Cards Fan Out](#7-cards-fan-out) | `scroll/cards-fan-out` | Medium |
| 8 | [Timeline Fill](#8-timeline-fill) | `scroll/timeline-fill` | Easy |
| 9 | [Text Mask Window](#9-text-mask-window) | `scroll/text-mask-window` | Medium |
| 10 | [Zigzag Slide-in](#10-zigzag-slide-in) | `scroll/zigzag-slide-in` | Easy |
| 11 | [Pinned Phone](#11-pinned-phone) | `scroll/pinned-phone` | Medium |
| 12 | [3D Tilt Flatten](#12-3d-tilt-flatten) | `scroll/3d-tilt-flatten` | Easy |
| 13 | [Section Dots](#13-section-dots) | `scroll/section-dots` | Easy |
| 14 | [Letter Spread](#14-letter-spread) | `scroll/letter-spread` | Easy |
| 15 | [Depth Tunnel](#15-depth-tunnel) | `scroll/depth-tunnel` | Hard |
| 16 | [Sticky CTA](#16-sticky-cta) | `scroll/sticky-cta` | Easy |
| 17 | [Scrub Sequence](#17-scrub-sequence) | `scroll/scrub-sequence` | Hard |
| 18 | [Scatter Gallery](#18-scatter-gallery) | `scroll/scatter-gallery` | Medium |
| 19 | [Collapsing Strips](#19-collapsing-strips) | `scroll/collapsing-strips` | Medium |
| 20 | [Zoom-out Grid](#20-zoom-out-grid) | `scroll/zoom-out-grid` | Medium |

## 1. Sticky Headers

![Sticky Headers clip](clips/sticky-headers.gif)

**Clip:** [`clips/sticky-headers.mp4`](clips/sticky-headers.mp4)

**Ready-to-use example:** [`examples/sticky-headers.html`](examples/sticky-headers.html) — open it and scroll.

**What it does:** Header shrinks, gains a background/shadow, or swaps content once the page scrolls past a point.

**Best for:** Any site with long pages; keeps navigation reachable.

**How to build it:** CSS `position: sticky` + a scroll listener (or IntersectionObserver sentinel) toggling a `.scrolled` class. Animate padding/background with a transition.

**Difficulty:** Easy

## 2. Footer Reveal

![Footer Reveal clip](clips/footer-reveal.gif)

**Clip:** [`clips/footer-reveal.mp4`](clips/footer-reveal.mp4)

**Ready-to-use example:** [`examples/footer-reveal.html`](examples/footer-reveal.html) — open it and scroll.

**What it does:** Footer sits fixed behind the page and is uncovered as the main content scrolls up past it.

**Best for:** Portfolio/brand sites wanting a memorable ending.

**How to build it:** Footer `position: fixed; bottom: 0; z-index: -1`, main wrapper has solid background and `margin-bottom` equal to footer height.

**Difficulty:** Easy

## 3. Scale-up Headline

![Scale-up Headline clip](clips/scale-up-headline.gif)

**Clip:** [`clips/scale-up-headline.mp4`](clips/scale-up-headline.mp4)

**Ready-to-use example:** [`examples/scale-up-headline.html`](examples/scale-up-headline.html) — open it and scroll.

**What it does:** A headline grows from small to huge (or zooms toward the viewer) tied to scroll progress.

**Best for:** Hero/section intros, product launches.

**How to build it:** GSAP ScrollTrigger scrub scaling `transform: scale()`; or Framer Motion `useScroll` + `useTransform`. Pin the section while scaling.

**Difficulty:** Easy

## 4. Card Flip In

![Card Flip In clip](clips/card-flip-in.gif)

**Clip:** [`clips/card-flip-in.mp4`](clips/card-flip-in.mp4)

**Ready-to-use example:** [`examples/card-flip-in.html`](examples/card-flip-in.html) — open it and scroll.

**What it does:** Cards rotate on the X/Y axis into place as they enter the viewport, often staggered.

**Best for:** Feature grids, pricing, galleries.

**How to build it:** IntersectionObserver adds a class; CSS `transform: rotateX(90deg)` -> `0` with `perspective` on parent and stagger via `transition-delay`.

**Difficulty:** Easy

## 5. Skew Scroll

![Skew Scroll clip](clips/skew-scroll.gif)

**Clip:** [`clips/skew-scroll.mp4`](clips/skew-scroll.mp4)

**Ready-to-use example:** [`examples/skew-scroll.html`](examples/skew-scroll.html) — open it and scroll.

**What it does:** Content skews/leans based on scroll velocity, then settles back when scrolling stops.

**Best for:** Playful portfolios, award-style sites.

**How to build it:** Track scroll velocity (GSAP ScrollTrigger `getVelocity()` or Lenis) and map it to `skewY`, clamped to a few degrees, easing back to 0.

**Difficulty:** Medium

## 6. Expanding Video

![Expanding Video clip](clips/expanding-video.gif)

**Clip:** [`clips/expanding-video.mp4`](clips/expanding-video.mp4)

**Ready-to-use example:** [`examples/expanding-video.html`](examples/expanding-video.html) — open it and scroll.

**What it does:** A small video/image card expands to full-bleed width/height as you scroll.

**Best for:** Showreels, product films, case studies.

**How to build it:** Pin section; scrub `clip-path: inset()` or width/height from ~60% to 100% with GSAP/Framer Motion. Prefer clip-path for performance.

**Difficulty:** Medium

## 7. Cards Fan Out

![Cards Fan Out clip](clips/cards-fan-out.gif)

**Clip:** [`clips/cards-fan-out.mp4`](clips/cards-fan-out.mp4)

**Ready-to-use example:** [`examples/cards-fan-out.html`](examples/cards-fan-out.html) — open it and scroll.

**What it does:** A stacked deck of cards spreads into a fan/row as the section scrolls.

**Best for:** Testimonials, team, product variants.

**How to build it:** Cards absolutely stacked with slight rotation; scrub each card's `x`/`rotate` to spread positions with stagger.

**Difficulty:** Medium

## 8. Timeline Fill

![Timeline Fill clip](clips/timeline-fill.gif)

**Clip:** [`clips/timeline-fill.mp4`](clips/timeline-fill.mp4)

**Ready-to-use example:** [`examples/timeline-fill.html`](examples/timeline-fill.html) — open it and scroll.

**What it does:** A progress line fills down a timeline while steps light up as the fill reaches them.

**Best for:** Process/how-it-works, roadmaps, history.

**How to build it:** Vertical track with a fill bar whose `scaleY` is scrubbed to section progress; step dots activate via ScrollTrigger toggles.

**Difficulty:** Easy

## 9. Text Mask Window

![Text Mask Window clip](clips/text-mask-window.gif)

**Clip:** [`clips/text-mask-window.mp4`](clips/text-mask-window.mp4)

**Ready-to-use example:** [`examples/text-mask-window.html`](examples/text-mask-window.html) — open it and scroll.

**What it does:** Huge text acts as a window: an image/video shows through the letters, often zooming out to reveal the full scene.

**Best for:** Hero statements, brand moments.

**How to build it:** CSS `background-clip: text` with transparent text, or SVG mask; scrub background-size/scale, then fade text out to reveal media.

**Difficulty:** Medium

## 10. Zigzag Slide-in

![Zigzag Slide-in clip](clips/zigzag-slide-in.gif)

**Clip:** [`clips/zigzag-slide-in.mp4`](clips/zigzag-slide-in.mp4)

**Ready-to-use example:** [`examples/zigzag-slide-in.html`](examples/zigzag-slide-in.html) — open it and scroll.

**What it does:** Rows alternate sliding in from left and right as they enter.

**Best for:** Feature lists, alternating content blocks.

**How to build it:** IntersectionObserver + `translateX(-40px/40px)` -> 0 with opacity; alternate direction with `:nth-child(even)`.

**Difficulty:** Easy

## 11. Pinned Phone

![Pinned Phone clip](clips/pinned-phone.gif)

**Clip:** [`clips/pinned-phone.mp4`](clips/pinned-phone.mp4)

**Ready-to-use example:** [`examples/pinned-phone.html`](examples/pinned-phone.html) — open it and scroll.

**What it does:** A phone mockup stays pinned while screens/features change beside or inside it as you scroll.

**Best for:** App landing pages.

**How to build it:** Pin the phone column (sticky), scrub crossfade/slide of screen images matched to text blocks scrolling past.

**Difficulty:** Medium

## 12. 3D Tilt Flatten

![3D Tilt Flatten clip](clips/3d-tilt-flatten.gif)

**Clip:** [`clips/3d-tilt-flatten.mp4`](clips/3d-tilt-flatten.mp4)

**Ready-to-use example:** [`examples/3d-tilt-flatten.html`](examples/3d-tilt-flatten.html) — open it and scroll.

**What it does:** A tilted 3D card/dashboard screenshot rotates flat to face the viewer on scroll.

**Best for:** SaaS dashboards, product UI showcases.

**How to build it:** Parent `perspective`; scrub `rotateX` from ~25deg to 0 and scale up slightly, pinned section.

**Difficulty:** Easy

## 13. Section Dots

![Section Dots clip](clips/section-dots.gif)

**Clip:** [`clips/section-dots.mp4`](clips/section-dots.mp4)

**Ready-to-use example:** [`examples/section-dots.html`](examples/section-dots.html) — open it and scroll.

**What it does:** Side dot navigation highlights the current section and clicking scrolls to it.

**Best for:** One-page sites, presentations, docs.

**How to build it:** IntersectionObserver on sections updates active dot; dots are anchor links with `scroll-behavior: smooth`.

**Difficulty:** Easy

## 14. Letter Spread

![Letter Spread clip](clips/letter-spread.gif)

**Clip:** [`clips/letter-spread.mp4`](clips/letter-spread.mp4)

**Ready-to-use example:** [`examples/letter-spread.html`](examples/letter-spread.html) — open it and scroll.

**What it does:** Headline letters spread apart (letter-spacing grows) or scatter as you scroll.

**Best for:** Typographic heroes, section titles.

**How to build it:** Split text into spans; scrub `letter-spacing` or per-letter `x` offsets from center outward.

**Difficulty:** Easy

## 15. Depth Tunnel

![Depth Tunnel clip](clips/depth-tunnel.gif)

**Clip:** [`clips/depth-tunnel.mp4`](clips/depth-tunnel.mp4)

**Ready-to-use example:** [`examples/depth-tunnel.html`](examples/depth-tunnel.html) — open it and scroll.

**What it does:** Layers/rings zoom past the camera creating a tunnel/fly-through effect.

**Best for:** Immersive intros, 3D-feel storytelling.

**How to build it:** Stack layers with increasing scale scrubbed in sequence, fading each as it passes; or Three.js camera dolly. Watch performance.

**Difficulty:** Hard

## 16. Sticky CTA

![Sticky CTA clip](clips/sticky-cta.gif)

**Clip:** [`clips/sticky-cta.mp4`](clips/sticky-cta.mp4)

**Ready-to-use example:** [`examples/sticky-cta.html`](examples/sticky-cta.html) — open it and scroll.

**What it does:** A call-to-action bar/button sticks to the bottom (or top) after the hero, sometimes morphing.

**Best for:** Landing pages, product pages, checkout funnels.

**How to build it:** `position: sticky/fixed` bar revealed after hero via IntersectionObserver; hide near footer to avoid overlap.

**Difficulty:** Easy

## 17. Scrub Sequence

![Scrub Sequence clip](clips/scrub-sequence.gif)

**Clip:** [`clips/scrub-sequence.mp4`](clips/scrub-sequence.mp4)

**Ready-to-use example:** [`examples/scrub-sequence.html`](examples/scrub-sequence.html) — open it and scroll.

**What it does:** Scroll position scrubs through an image sequence / frame-by-frame animation (like Apple product pages).

**Best for:** Product rotations, exploded views, storytelling.

**How to build it:** Preload frames, draw the frame matching scroll progress to a `<canvas>`; pin section for the sequence length.

**Difficulty:** Hard

## 18. Scatter Gallery

![Scatter Gallery clip](clips/scatter-gallery.gif)

**Clip:** [`clips/scatter-gallery.mp4`](clips/scatter-gallery.mp4)

**Ready-to-use example:** [`examples/scatter-gallery.html`](examples/scatter-gallery.html) — open it and scroll.

**What it does:** Gallery images start scattered/rotated and assemble into a neat grid (or the reverse).

**Best for:** Portfolios, lookbooks, moodboards.

**How to build it:** Each item scrubbed from random offset/rotation to its grid slot (FLIP technique or GSAP Flip plugin).

**Difficulty:** Medium

## 19. Collapsing Strips

![Collapsing Strips clip](clips/collapsing-strips.gif)

**Clip:** [`clips/collapsing-strips.mp4`](clips/collapsing-strips.mp4)

**Ready-to-use example:** [`examples/collapsing-strips.html`](examples/collapsing-strips.html) — open it and scroll.

**What it does:** Full-height strips/panels collapse into a compact list as you scroll, revealing the next section.

**Best for:** Service lists, menus, chapter indexes.

**How to build it:** Pin container; scrub each strip's height/flex-grow down in sequence while titles remain visible.

**Difficulty:** Medium

## 20. Zoom-out Grid

![Zoom-out Grid clip](clips/zoom-out-grid.gif)

**Clip:** [`clips/zoom-out-grid.mp4`](clips/zoom-out-grid.mp4)

**Ready-to-use example:** [`examples/zoom-out-grid.html`](examples/zoom-out-grid.html) — open it and scroll.

**What it does:** Starts zoomed into one tile, then zooms out to reveal the whole grid/mosaic.

**Best for:** Galleries, brand walls, finale sections.

**How to build it:** Grid wrapper scrubbed from `scale(3)` (transform-origin on hero tile) to `scale(1)`, pinned.

**Difficulty:** Medium

## Ground rules for scroll effects

- **Animate transform and opacity only** where possible; they stay on the compositor and keep scrolling smooth. Avoid animating width/height/top/left in scrubbed effects — use `clip-path`, `scale`, and `translate` instead.
- **Respect `prefers-reduced-motion`:** disable scrubbed/pinned effects and show content in its final state.
- **Mobile first check:** pinned sections and 100vh tricks behave differently with mobile browser chrome; test with `svh`/`dvh` units.
- **One hero effect per page section.** Stacking several heavy effects (tunnel + scrub sequence + skew) hurts performance and readability.
- **Content must work without JavaScript:** effects enhance, they should never hide content permanently if a script fails.
- **Keep text readable mid-animation:** if a headline scales or spreads, make sure it never overflows the safe area on small screens.

## Toolbox

- **CSS scroll-driven animations** (`animation-timeline: scroll()/view()`) — no JS for simple reveals and progress bars in Chromium browsers.
- **GSAP + ScrollTrigger** — the standard for pinned, scrubbed, sequenced effects.
- **Framer Motion** (`useScroll`, `useTransform`, `useSpring`) — the React/Framer way to map scroll progress to styles.
- **Lenis** — smooth-scroll layer that pairs well with velocity-based effects like Skew Scroll.

## License

MIT — see [LICENSE](LICENSE). Effect names and the showcase concept belong to their original creator; this repo is an original reference summary.

---

Maintained by **The Tawhid Bro** · [NEXTFORUM](https://nextforum.vercel.app) · [YouTube](https://www.youtube.com/@TheTawhidBroext)
