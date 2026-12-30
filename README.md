# Scroll Effects Reference

A practical reference of **20 scroll effects** for modern websites: what each one does, when to use it, and how to build it with CSS, GSAP ScrollTrigger, or Framer Motion.

Inspired by the "20 Scroll Effects Pt. 2" showcase by [@crownzdesigns](https://www.instagram.com/crownzdesigns/) — [watch the reel](https://www.instagram.com/reel/DhWTlKhho9L/). All notes and recipes here are original summaries written for reference while building sites and videos.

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

**What it does:** Header shrinks, gains a background/shadow, or swaps content once the page scrolls past a point.

**Best for:** Any site with long pages; keeps navigation reachable.

**How to build it:** CSS `position: sticky` + a scroll listener (or IntersectionObserver sentinel) toggling a `.scrolled` class. Animate padding/background with a transition.

**Difficulty:** Easy

## 2. Footer Reveal

**What it does:** Footer sits fixed behind the page and is uncovered as the main content scrolls up past it.

**Best for:** Portfolio/brand sites wanting a memorable ending.

**How to build it:** Footer `position: fixed; bottom: 0; z-index: -1`, main wrapper has solid background and `margin-bottom` equal to footer height.

**Difficulty:** Easy

## 3. Scale-up Headline

**What it does:** A headline grows from small to huge (or zooms toward the viewer) tied to scroll progress.

**Best for:** Hero/section intros, product launches.

**How to build it:** GSAP ScrollTrigger scrub scaling `transform: scale()`; or Framer Motion `useScroll` + `useTransform`. Pin the section while scaling.

**Difficulty:** Easy

## 4. Card Flip In

**What it does:** Cards rotate on the X/Y axis into place as they enter the viewport, often staggered.

**Best for:** Feature grids, pricing, galleries.

**How to build it:** IntersectionObserver adds a class; CSS `transform: rotateX(90deg)` -> `0` with `perspective` on parent and stagger via `transition-delay`.

**Difficulty:** Easy

## 5. Skew Scroll

**What it does:** Content skews/leans based on scroll velocity, then settles back when scrolling stops.

**Best for:** Playful portfolios, award-style sites.

**How to build it:** Track scroll velocity (GSAP ScrollTrigger `getVelocity()` or Lenis) and map it to `skewY`, clamped to a few degrees, easing back to 0.

**Difficulty:** Medium

## 6. Expanding Video

**What it does:** A small video/image card expands to full-bleed width/height as you scroll.

**Best for:** Showreels, product films, case studies.

**How to build it:** Pin section; scrub `clip-path: inset()` or width/height from ~60% to 100% with GSAP/Framer Motion. Prefer clip-path for performance.

**Difficulty:** Medium

## 7. Cards Fan Out

**What it does:** A stacked deck of cards spreads into a fan/row as the section scrolls.

**Best for:** Testimonials, team, product variants.

**How to build it:** Cards absolutely stacked with slight rotation; scrub each card's `x`/`rotate` to spread positions with stagger.

**Difficulty:** Medium

## 8. Timeline Fill

**What it does:** A progress line fills down a timeline while steps light up as the fill reaches them.

**Best for:** Process/how-it-works, roadmaps, history.

**How to build it:** Vertical track with a fill bar whose `scaleY` is scrubbed to section progress; step dots activate via ScrollTrigger toggles.

**Difficulty:** Easy

## 9. Text Mask Window

**What it does:** Huge text acts as a window: an image/video shows through the letters, often zooming out to reveal the full scene.

**Best for:** Hero statements, brand moments.

**How to build it:** CSS `background-clip: text` with transparent text, or SVG mask; scrub background-size/scale, then fade text out to reveal media.

**Difficulty:** Medium

## 10. Zigzag Slide-in

**What it does:** Rows alternate sliding in from left and right as they enter.

**Best for:** Feature lists, alternating content blocks.

**How to build it:** IntersectionObserver + `translateX(-40px/40px)` -> 0 with opacity; alternate direction with `:nth-child(even)`.

**Difficulty:** Easy

## 11. Pinned Phone

**What it does:** A phone mockup stays pinned while screens/features change beside or inside it as you scroll.

**Best for:** App landing pages.

**How to build it:** Pin the phone column (sticky), scrub crossfade/slide of screen images matched to text blocks scrolling past.

**Difficulty:** Medium

## 12. 3D Tilt Flatten

**What it does:** A tilted 3D card/dashboard screenshot rotates flat to face the viewer on scroll.

**Best for:** SaaS dashboards, product UI showcases.

**How to build it:** Parent `perspective`; scrub `rotateX` from ~25deg to 0 and scale up slightly, pinned section.

**Difficulty:** Easy

## 13. Section Dots

**What it does:** Side dot navigation highlights the current section and clicking scrolls to it.

**Best for:** One-page sites, presentations, docs.

**How to build it:** IntersectionObserver on sections updates active dot; dots are anchor links with `scroll-behavior: smooth`.

**Difficulty:** Easy

## 14. Letter Spread

**What it does:** Headline letters spread apart (letter-spacing grows) or scatter as you scroll.

**Best for:** Typographic heroes, section titles.

**How to build it:** Split text into spans; scrub `letter-spacing` or per-letter `x` offsets from center outward.

**Difficulty:** Easy

## 15. Depth Tunnel

**What it does:** Layers/rings zoom past the camera creating a tunnel/fly-through effect.

**Best for:** Immersive intros, 3D-feel storytelling.

**How to build it:** Stack layers with increasing scale scrubbed in sequence, fading each as it passes; or Three.js camera dolly. Watch performance.

**Difficulty:** Hard

## 16. Sticky CTA

**What it does:** A call-to-action bar/button sticks to the bottom (or top) after the hero, sometimes morphing.

**Best for:** Landing pages, product pages, checkout funnels.

**How to build it:** `position: sticky/fixed` bar revealed after hero via IntersectionObserver; hide near footer to avoid overlap.

**Difficulty:** Easy

## 17. Scrub Sequence

**What it does:** Scroll position scrubs through an image sequence / frame-by-frame animation (like Apple product pages).

**Best for:** Product rotations, exploded views, storytelling.

**How to build it:** Preload frames, draw the frame matching scroll progress to a `<canvas>`; pin section for the sequence length.

**Difficulty:** Hard

## 18. Scatter Gallery

**What it does:** Gallery images start scattered/rotated and assemble into a neat grid (or the reverse).

**Best for:** Portfolios, lookbooks, moodboards.

**How to build it:** Each item scrubbed from random offset/rotation to its grid slot (FLIP technique or GSAP Flip plugin).

**Difficulty:** Medium

## 19. Collapsing Strips

**What it does:** Full-height strips/panels collapse into a compact list as you scroll, revealing the next section.

**Best for:** Service lists, menus, chapter indexes.

**How to build it:** Pin container; scrub each strip's height/flex-grow down in sequence while titles remain visible.

**Difficulty:** Medium

## 20. Zoom-out Grid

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
