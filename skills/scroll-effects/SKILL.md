---
name: scroll-effects
description: Pick and implement scroll effects for websites and web videos from a 20-effect reference (sticky headers, footer reveal, scale-up headline, card flip, skew scroll, expanding video, cards fan out, timeline fill, text mask, zigzag slide-in, pinned phone, 3D tilt flatten, section dots, letter spread, depth tunnel, sticky CTA, scrub sequence, scatter gallery, collapsing strips, zoom-out grid). Use when building or improving a landing page, portfolio, product page, or scroll-driven scene, or when the user references a scroll effect by name or look.
---

# Scroll Effects

A reference of 20 scroll effects with original animated clips, ready-to-use example code, and
implementation recipes. Source repo:
https://github.com/the-tawhid-bro/scroll-effects-reference

## How to use this skill

1. **Identify the job first.** What is the section for — hero impact, product
   showcase, process explanation, gallery, conversion? Pick the effect that
   serves that job, not the flashiest one.
2. **Check the reference.** `README.md` in the repo root lists all 20 effects
   with what each does, when to use it, difficulty, and how to build it.
   `clips/` holds an original ffmpeg-generated animated clip (MP4 + GIF) of each effect.
3. **Start from the example.** `examples/<slug>.html` is a single
   self-contained file per effect (vanilla CSS/JS, no build step). Open it,
   scroll it, then adapt the code into the target project instead of writing
   the effect from scratch.
4. **Match the stack.** The examples are framework-free on purpose:
   - Plain site: copy the CSS/JS as-is.
   - React / Framer: translate scroll progress to `useScroll` +
     `useTransform` (Framer Motion) — same math, declarative binding.
   - Complex pinned/sequenced work: GSAP + ScrollTrigger, using the example's
     progress mapping as the spec.
5. **Verify by scrolling.** Screenshot or record the section at 0%, 50%, and
   100% progress, on desktop and mobile widths, before calling it done.

## Choosing an effect

| Need | Reach for |
|------|-----------|
| Navigation always reachable | Sticky Headers, Section Dots |
| Memorable page ending | Footer Reveal |
| Big typographic moment | Scale-up Headline, Letter Spread, Text Mask Window |
| Feature / pricing grid entrance | Card Flip In, Zigzag Slide-in |
| Playful, award-style feel | Skew Scroll, Scatter Gallery |
| Video or film showcase | Expanding Video |
| Testimonials / variants deck | Cards Fan Out |
| Process, roadmap, history | Timeline Fill, Collapsing Strips |
| App landing page | Pinned Phone |
| SaaS dashboard showcase | 3D Tilt Flatten |
| Immersive intro | Depth Tunnel, Zoom-out Grid |
| Conversion on long pages | Sticky CTA |
| Product rotation / exploded view | Scrub Sequence |

## Rules that always apply

- **Transform and opacity only** in scrubbed animation. No animating
  width/height/top/left per scroll frame; use `scale`, `translate`, and
  `clip-path` instead.
- **One hero effect per section.** Never stack Depth Tunnel + Scrub Sequence
  + Skew Scroll on the same page region; performance and readability die.
- **`prefers-reduced-motion`:** disable scrubbed/pinned effects and render the
  final state. Every example includes the media query stub — keep it.
- **Content works without JavaScript.** Effects enhance; they must never
  leave content permanently hidden if a script fails. Reveal-on-scroll
  classes must have a no-JS fallback in production.
- **Mobile check is mandatory.** Pinned sections, `100vh`, and fixed bars
  behave differently under mobile browser chrome. Prefer `svh`/`dvh` units
  and test at ~390px width.
- **Text stays readable mid-animation.** Scaling/spreading headlines must
  never overflow the safe area or clip on small screens.
- **Velocity effects stay subtle.** Skew beyond ~6 degrees reads as broken,
  not playful.
- **Preload scrub sequences.** Frame-sequence effects need all frames loaded
  (or a poster fallback) before the pinned section is reached, drawn to
  `<canvas>` — never swap `<img src>` per frame.

## Effect index

1. Sticky Headers — `examples/sticky-headers.html`
2. Footer Reveal — `examples/footer-reveal.html`
3. Scale-up Headline — `examples/scale-up-headline.html`
4. Card Flip In — `examples/card-flip-in.html`
5. Skew Scroll — `examples/skew-scroll.html`
6. Expanding Video — `examples/expanding-video.html`
7. Cards Fan Out — `examples/cards-fan-out.html`
8. Timeline Fill — `examples/timeline-fill.html`
9. Text Mask Window — `examples/text-mask-window.html`
10. Zigzag Slide-in — `examples/zigzag-slide-in.html`
11. Pinned Phone — `examples/pinned-phone.html`
12. 3D Tilt Flatten — `examples/3d-tilt-flatten.html`
13. Section Dots — `examples/section-dots.html`
14. Letter Spread — `examples/letter-spread.html`
15. Depth Tunnel — `examples/depth-tunnel.html`
16. Sticky CTA — `examples/sticky-cta.html`
17. Scrub Sequence — `examples/scrub-sequence.html`
18. Scatter Gallery — `examples/scatter-gallery.html`
19. Collapsing Strips — `examples/collapsing-strips.html`
20. Zoom-out Grid — `examples/zoom-out-grid.html`

Animated clip for each effect: `clips/<slug>.mp4` (and `.gif` for inline
preview). All clips are original, generated by `build_clips.py` with ffmpeg —
regenerate or restyle them there, never by cutting third-party video.

## Credit

Effect showcase: "20 Scroll Effects Pt. 2" by
[@crownzdesigns](https://www.instagram.com/crownzdesigns/) —
https://www.instagram.com/reel/DhWTlKhho9L/
All clips, example code, and notes in this repo are original; the reel is
credited as the inspiration for the effect list only.
