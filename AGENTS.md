# AGENTS.md — Scroll Effects Reference

Instructions for AI agents working with this repository.

## What this repo is

A reference of 20 website scroll effects: original animated clips (`clips/`),
ready-to-use standalone examples (`examples/`), written recipes (`README.md`),
and an agent skill (`skills/scroll-effects/SKILL.md`).

## If you are asked to add a scroll effect to a project

1. Read `skills/scroll-effects/SKILL.md` first — it has the selection table
   and the rules that always apply.
2. Pick the effect by the section's job, then start from
   `examples/<slug>.html` and adapt it to the project's stack (vanilla,
   Framer Motion, or GSAP ScrollTrigger).
3. Keep the reduced-motion handling and the transform/opacity-only rule.
4. Verify by scrolling the result at desktop and mobile widths.

## If you are asked to extend this repo

- New effect = one row in the README table, one README section (what / best
  for / how / difficulty), one self-contained `examples/<slug>.html`, one
  original clip in `clips/` (MP4 + GIF via `build_clips.py`), a cell in the
  README clips grid, and one line in the SKILL.md index.
- Examples must stay single-file and dependency-free: inline CSS/JS, no CDN,
  no build step. Regenerate them with `python3 build_examples.py` after
  editing that script — do not hand-edit generated example files.
- Clips must stay original: generate them with `build_clips.py` (Pillow +
  ffmpeg). Never cut frames or clips from third-party videos into this repo.
- Keep the house style: paper `#F6F5F1`, ink `#16130E`, one accent `#FF3B1F`,
  dot-grid texture. No neon.

## Credit

Showcase reel: "20 Scroll Effects Pt. 2" by @crownzdesigns —
https://www.instagram.com/reel/DhWTlKhho9L/
