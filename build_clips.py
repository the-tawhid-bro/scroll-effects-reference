#!/usr/bin/env python3
"""Generate ORIGINAL animated clips (MP4 + GIF) for the 20 scroll effects.

Frames are drawn from scratch with Pillow and encoded with ffmpeg — no
third-party video or screenshots are used, so the clips are copyright-free.
Run: python3 build_clips.py   (needs Pillow + ffmpeg)
"""
import math, pathlib, subprocess, tempfile

from PIL import Image, ImageDraw, ImageFont

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "clips"
OUT.mkdir(exist_ok=True)

W, H, FPS, DUR = 640, 400, 20, 2.4
PAPER, INK, ACCENT, LINE, WHITE = (246,245,241), (22,19,14), (255,59,31), (227,222,210), (255,255,255)
HUES = [(255,59,31),(255,138,61),(255,197,61),(52,199,123),(14,165,233),(124,58,237),(236,72,153)]
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(size, bold=True):
    return ImageFont.truetype(FONT if bold else FONT_R, size)

def clamp(v, a=0.0, b=1.0): return min(b, max(a, v))
def ease(p): return p*p*(3-2*p)
def lerp(a, b, p): return a + (b-a)*p

def base(slug, label):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    for x in range(11, W, 22):
        for y in range(11, H, 22):
            d.ellipse([x-1, y-1, x+1, y+1], fill=LINE)
    # browser chrome
    d.rounded_rectangle([18, 14, W-18, H-14], 18, fill=WHITE, outline=LINE, width=2)
    d.rounded_rectangle([18, 14, W-18, 52], 18, fill=(238,234,224))
    d.rectangle([18, 38, W-18, 52], fill=(238,234,224))
    for i, c in enumerate([(255,95,86), (255,189,46), (39,201,63)]):
        d.ellipse([34+i*22, 27, 46+i*22, 39], fill=c)
    d.rounded_rectangle([210, 24, 430, 44], 10, fill=WHITE)
    t = f"scroll/{slug}"
    d.text((320, 34), t, font=font(13, False), fill=(90,84,70), anchor="mm")
    d.rounded_rectangle([30, H-52, 30+18+len(label)*9, H-24], 14, fill=INK)
    d.text((44, H-38), label, font=font(15), fill=PAPER, anchor="lm")
    return img, d

def card(d, box, fill=WHITE, radius=16, outline=LINE):
    d.rounded_rectangle(box, radius, fill=fill, outline=outline, width=2)

def lines(d, x, y, widths, gap=26, h=12, color=LINE):
    for i, w in enumerate(widths):
        d.rounded_rectangle([x, y+i*gap, x+w, y+i*gap+h], h//2, fill=color)

# ---- per-effect painters: fn(d, img, p) with p = eased progress 0..1 ----
def fx_sticky(d, img, p):
    hh = lerp(74, 40, p)
    d.rounded_rectangle([18, 52, W-18, 52+hh], 0, fill=PAPER if p < .1 else WHITE)
    if p >= .1: d.line([18, 52+hh, W-18, 52+hh], fill=LINE, width=2)
    d.text((44, 52+hh/2), "Brand.", font=font(24), fill=INK, anchor="lm")
    d.text((W-44, 52+hh/2), "Work   Studio   Contact", font=font(15, False), fill=INK, anchor="rm")
    off = p*190
    for i in range(3):
        y = 170+i*120-off
        card(d, [70, y, W-70, y+88]); lines(d, 100, y+22, [300, 220])

def fx_footer(d, img, p):
    d.rectangle([18, 52, W-18, H-14], fill=INK)
    d.text((W/2, H-120), "Got a project?", font=font(44), fill=PAPER, anchor="mm")
    d.text((W/2, H-72), "Let's talk ->", font=font(20, False), fill=ACCENT, anchor="mm")
    lift = p*250
    d.rounded_rectangle([18, 52-lift, W-18, H-14-lift], 18, fill=PAPER)
    d.text((W/2, 190-lift), "Footer Reveal", font=font(46), fill=INK, anchor="mm")
    lines(d, 190, 240-lift, [260, 200])

def fx_scale(d, img, p):
    size = int(lerp(34, 150, p))
    d.text((W/2, 215), "BIGGER", font=font(size), fill=ACCENT if p > .5 else INK, anchor="mm")

def fx_flip(d, img, p):
    for i in range(6):
        col, row = i % 3, i // 3
        x, y = 66+col*178, 96+row*128
        lp = ease(clamp(p*1.5 - i*0.09))
        h = 104*max(lp, 0.02)
        card(d, [x, y+104-h, x+158, y+104], fill=WHITE)
        if lp > .55:
            d.text((x+22, y+26), f"Card {i+1}", font=font(21), fill=INK)
            lines(d, x+22, y+62, [110, 84])

def fx_skew(d, img, p):
    skew = math.sin(p*math.pi*2)*26
    for i in range(3):
        y = 92+i*104 - (p*60 % 104)
        pts = [(90+skew, y), (W-90+skew, y), (W-90-skew, y+80), (90-skew, y+80)]
        d.polygon(pts, fill=WHITE, outline=LINE)
        d.text((130, y+40), f"Block {i+1}", font=font(22), fill=INK, anchor="lm")

def fx_expand(d, img, p):
    x = lerp(150, 18, p); y = lerp(130, 52, p)
    x2, y2 = W-x, H-14-(y-52)
    for i in range(24):
        c = tuple(int(lerp(HUES[0][j], HUES[2][j], i/23)) for j in range(3))
        d.rectangle([x+(x2-x)*i/24, y, x+(x2-x)*(i+1)/24, y2], fill=c)
    d.ellipse([W/2-30, 215-30, W/2+30, 215+30], fill=WHITE)
    d.polygon([(W/2-10, 200), (W/2-10, 230), (W/2+16, 215)], fill=ACCENT)

def fx_fan(d, img, p):
    for i in range(5):
        off = i-2
        cx, cy = W/2 + off*p*104, 222 + abs(off)*p*20
        layer = Image.new("RGBA", (150, 200), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([4, 4, 146, 196], 18, fill=HUES[i]+(255,))
        ld.text((75, 100), str(i+1), font=font(52), fill=WHITE, anchor="mm")
        layer = layer.rotate(-off*p*15, resample=Image.BICUBIC, expand=True)
        img.paste(layer, (int(cx-layer.width/2), int(cy-layer.height/2)), layer)

def fx_timeline(d, img, p):
    x, top, bot = 150, 92, 348
    d.rounded_rectangle([x-3, top, x+3, bot], 3, fill=LINE)
    if p > 0.01:
        d.rectangle([x-3, top, x+3, top+(bot-top)*p], fill=ACCENT)
    for i, t in enumerate(["Research", "Wireframes", "Visual design", "Handoff"]):
        y = top + i*(bot-top)/3
        on = p >= i/3 - .02
        d.ellipse([x-15, y-15, x+15, y+15], fill=ACCENT if on else WHITE, outline=LINE, width=3)
        d.text((x+44, y), t, font=font(25), fill=INK if on else (170,163,148), anchor="lm")

def fx_mask(d, img, p):
    size = int(lerp(86, 210, p))
    mask = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(mask)
    md.text((W/2, 222), "SCROLL", font=font(size), fill=255, anchor="mm")
    grad = Image.new("RGB", (W, H))
    gd = ImageDraw.Draw(grad)
    for x in range(W):
        t = x/W
        c = tuple(int(lerp(HUES[0][j], HUES[5][j], t)) for j in range(3)) if t < .6 else \
            tuple(int(lerp(HUES[5][j], HUES[4][j], (t-.6)/.4)) for j in range(3))
        gd.line([x, 0, x, H], fill=c)
    img.paste(grad, (0, 0), mask)

def fx_zigzag(d, img, p):
    for i in range(4):
        lp = ease(clamp(p*1.6 - i*0.16))
        start = -340 if i % 2 == 0 else 340
        x = 110 + start*(1-lp); y = 84+i*76
        card(d, [x, y, x+420, y+58])
        d.text((x+26, y+29), f"Feature {i+1}", font=font(21), fill=INK, anchor="lm")

def fx_phone(d, img, p):
    idx = min(3, int(p*4))
    for i in range(4):
        y = 215 + (i-p*3)*150
        if 60 < y < 370:
            d.text((120, y), f"Feature {i+1}", font=font(28), fill=INK if i == idx else (180,173,158), anchor="lm")
            lines(d, 120, y+26, [190, 150])
    px, py = 440, 84
    d.rounded_rectangle([px, py, px+140, py+264], 30, fill=INK)
    d.rounded_rectangle([px+9, py+9, px+131, py+255], 24, fill=HUES[idx+1])
    d.text((px+70, py+132), str(idx+1), font=font(64), fill=WHITE, anchor="mm")

def fx_tilt(d, img, p):
    w = lerp(430, 520, p); h = lerp(150, 250, p); skew = (1-p)*46
    cx, cy = W/2, 222
    pts = [(cx-w/2+skew, cy-h/2), (cx+w/2+skew, cy-h/2), (cx+w/2-skew, cy+h/2), (cx-w/2-skew, cy+h/2)]
    d.polygon(pts, fill=WHITE, outline=LINE)
    for i, (bw, c) in enumerate([(190, ACCENT), (300, LINE), (240, LINE), (300, LINE)]):
        yy = cy-h/2+34+i*(h-50)/4
        d.rounded_rectangle([cx-w/2+36+skew*(1-i/3), yy, cx-w/2+36+bw*(w/520), yy+15], 7, fill=c)

def fx_dots(d, img, p):
    idx = min(4, int(p*5))
    off = p*4*260
    for i in range(5):
        y = 222 + i*260 - off
        if 40 < y < 390:
            d.text((W/2-30, y), f"Section {i+1}", font=font(52), fill=INK, anchor="mm")
    for i in range(5):
        y = 140+i*36
        r = 10 if i == idx else 6
        d.ellipse([W-58-r, y-r, W-58+r, y+r], fill=ACCENT if i == idx else (201,194,178))

def fx_spread(d, img, p):
    word = "SPREAD"; size = 92
    total = sum(d.textlength(c, font=font(size)) for c in word) + p*46*5
    x = W/2 - total/2
    for i, c in enumerate(word):
        d.text((x, 222), c, font=font(size), fill=INK, anchor="lm")
        x += d.textlength(c, font=font(size)) + p*46

def fx_tunnel(d, img, p):
    d.rectangle([18, 52, W-18, H-14], fill=(20,17,12))
    for i in range(7):
        t = (p*1.3 + i/7) % 1
        r = lerp(24, 330, t)
        alpha = int(255*(1-t))
        layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.ellipse([W/2-r, 222-r*.62, W/2+r, 222+r*.62], outline=HUES[i]+(alpha,), width=7)
        img.paste(layer, (0, 0), layer)
    d.text((W/2, 222), "Depth Tunnel", font=font(34), fill=PAPER, anchor="mm")

def fx_cta(d, img, p):
    off = p*170
    for i in range(3):
        y = 120+i*130-off
        card(d, [80, y, W-80, y+96]); lines(d, 112, y+26, [280, 210])
    show = ease(clamp((p-.25)/.3)) * (1-ease(clamp((p-.88)/.12)))
    y = H-14 - show*76
    d.rounded_rectangle([150, y, W-150, y+58], 29, fill=INK)
    d.text((186, y+29), "Ready to launch?", font=font(19), fill=PAPER, anchor="lm")
    d.rounded_rectangle([W-300, y+9, W-168, y+49], 20, fill=ACCENT)
    d.text((W-234, y+29), "Get started", font=font(17), fill=WHITE, anchor="mm")

def fx_scrub(d, img, p):
    frame = int(p*119)
    layer = Image.new("RGBA", (300, 300), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    s = lerp(90, 135, p)
    ld.rounded_rectangle([150-s, 150-s, 150+s, 150+s], 34, fill=ACCENT+(255,))
    ld.ellipse([150-46, 150-46, 150+46, 150+46], fill=PAPER+(255,))
    layer = layer.rotate(-p*360, resample=Image.BICUBIC)
    img.paste(layer, (W//2-150, 66), layer)
    d.text((W/2, 372), f"frame {frame+1:03d} / 120", font=font(19), fill=INK, anchor="mm")

def fx_scatter(d, img, p):
    q = 1-p
    for i in range(9):
        col, row = i % 3, i // 3
        gx, gy = 176+col*104, 84+row*104
        x = gx + math.sin(i*7.3)*190*q
        y = gy + math.cos(i*5.1)*120*q
        layer = Image.new("RGBA", (96, 96), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.rounded_rectangle([3, 3, 93, 93], 16, fill=HUES[i % len(HUES)]+(255,))
        ld.text((48, 48), str(i+1), font=font(34), fill=WHITE, anchor="mm")
        layer = layer.rotate(math.sin(i*3.7)*34*q, resample=Image.BICUBIC, expand=True)
        img.paste(layer, (int(x+48-layer.width/2), int(y+48-layer.height/2)), layer)

def fx_strips(d, img, p):
    labels = ["Discover", "Design", "Build", "Launch", "Grow"]
    y = 76
    for i, t in enumerate(labels):
        lp = ease(clamp(p*5-i))
        h = lerp(96, 44, lp)
        if y+h > H-60: h = max(30, H-60-y)
        d.rounded_rectangle([70, y, W-70, y+h], 16, fill=HUES[i])
        d.text((100, y+h/2), f"0{i+1}  {t}", font=font(26), fill=WHITE, anchor="lm")
        y += h+10
        if y > H-50: break

def fx_zoomgrid(d, img, p):
    scale = lerp(3.1, 1.0, p)
    cell = 86*scale; gap = 10*scale
    total = cell*4+gap*3
    x0, y0 = W/2-total/2, 222-total/2
    for i in range(16):
        col, row = i % 4, i // 4
        x, y = x0+col*(cell+gap), y0+row*(cell+gap)
        if x+cell < 18 or x > W-18 or y+cell < 52 or y > H-14: continue
        bx0, by0 = max(x,18), max(y,52)
        bx1, by1 = min(x+cell,W-18), min(y+cell,H-14)
        if bx1-bx0 < 8 or by1-by0 < 8: continue
        d.rounded_rectangle([bx0, by0, bx1, by1],
                            int(min(14*scale, (bx1-bx0)/2-1, (by1-by0)/2-1)), fill=HUES[i % len(HUES)])

EFFECTS = [
    ("sticky-headers", "1. Sticky Headers", fx_sticky),
    ("footer-reveal", "2. Footer Reveal", fx_footer),
    ("scale-up-headline", "3. Scale-up Headline", fx_scale),
    ("card-flip-in", "4. Card Flip In", fx_flip),
    ("skew-scroll", "5. Skew Scroll", fx_skew),
    ("expanding-video", "6. Expanding Video", fx_expand),
    ("cards-fan-out", "7. Cards Fan Out", fx_fan),
    ("timeline-fill", "8. Timeline Fill", fx_timeline),
    ("text-mask-window", "9. Text Mask Window", fx_mask),
    ("zigzag-slide-in", "10. Zigzag Slide-in", fx_zigzag),
    ("pinned-phone", "11. Pinned Phone", fx_phone),
    ("3d-tilt-flatten", "12. 3D Tilt Flatten", fx_tilt),
    ("section-dots", "13. Section Dots", fx_dots),
    ("letter-spread", "14. Letter Spread", fx_spread),
    ("depth-tunnel", "15. Depth Tunnel", fx_tunnel),
    ("sticky-cta", "16. Sticky CTA", fx_cta),
    ("scrub-sequence", "17. Scrub Sequence", fx_scrub),
    ("scatter-gallery", "18. Scatter Gallery", fx_scatter),
    ("collapsing-strips", "19. Collapsing Strips", fx_strips),
    ("zoom-out-grid", "20. Zoom-out Grid", fx_zoomgrid),
]

def render(slug, label, fn, tmp):
    frames = int(FPS*DUR)
    for f in range(frames):
        t = f/(frames-1)
        p = ease(clamp(t/0.85))          # animate, then hold the end state
        img, d = base(slug, label)
        fn(d, img, p)
        img.save(tmp/f"{f:03d}.png")
    mp4 = OUT/f"{slug}.mp4"
    gif = OUT/f"{slug}.gif"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS),
                    "-i", str(tmp/"%03d.png"), "-c:v", "libx264", "-pix_fmt", "yuv420p",
                    "-crf", "23", "-movflags", "+faststart", str(mp4)], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", "12",
                    "-i", str(tmp/"%03d.png"), "-vf",
                    "fps=10,scale=420:-1:flags=lanczos,split[a][b];"
                    "[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer",
                    "-loop", "0", str(gif)], check=True)
    return mp4, gif

if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        for slug, label, fn in EFFECTS:
            for old in tmp.glob("*.png"): old.unlink()
            mp4, gif = render(slug, label, fn, tmp)
            print(slug, mp4.stat().st_size//1024, "KB mp4,", gif.stat().st_size//1024, "KB gif")
