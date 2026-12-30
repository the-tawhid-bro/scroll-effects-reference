#!/usr/bin/env python3
"""Generate ready-to-use standalone HTML examples for the 20 scroll effects."""
import pathlib

ROOT = pathlib.Path(__file__).parent
EX = ROOT / "examples"
EX.mkdir(exist_ok=True)

BASE_CSS = """
:root{--paper:#F6F5F1;--ink:#16130E;--accent:#FF3B1F;--card:#FFFFFF;--line:#E3DED2}
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;font-family:system-ui,-apple-system,'Segoe UI',sans-serif;background:var(--paper);color:var(--ink);
background-image:radial-gradient(var(--line) 1px,transparent 1px);background-size:22px 22px}
.tag{position:fixed;top:14px;left:14px;z-index:50;background:var(--ink);color:var(--paper);
padding:8px 14px;border-radius:999px;font-size:13px;font-weight:600;letter-spacing:.02em}
.tag b{color:var(--accent)}
.hint{position:fixed;bottom:16px;left:50%;transform:translateX(-50%);z-index:50;font-size:13px;
background:var(--card);border:1px solid var(--line);padding:8px 16px;border-radius:999px;box-shadow:0 4px 18px rgba(0,0,0,.08)}
section{min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:80px 24px;text-align:center}
h1{font-size:clamp(40px,8vw,96px);line-height:.95;margin:0 0 16px;letter-spacing:-.02em}
h2{font-size:clamp(28px,5vw,52px);margin:0 0 12px;letter-spacing:-.01em}
p{max-width:560px;font-size:18px;line-height:1.55;color:#4A453A}
.accent{color:var(--accent)}
.card{background:var(--card);border:1px solid var(--line);border-radius:20px;padding:28px;
box-shadow:0 10px 30px rgba(22,19,14,.07);text-align:left}
@media (prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
"""

def page(num, name, slug, css, body, js=""):
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{num}. {name} — Scroll Effects Reference</title>
<!-- Ready-to-use example: open this file in a browser and scroll.
     Part of https://github.com/the-tawhid-bro/scroll-effects-reference -->
<style>{BASE_CSS}{css}</style>
</head>
<body>
<div class="tag"><b>{num:02d}</b> {name}</div>
{body}
<div class="hint">Scroll ↓</div>
<script>{js}</script>
</body>
</html>
"""
    (EX / f"{slug}.html").write_text(html)
    return slug

# Shared JS helpers
PROGRESS_JS = """
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
function onScroll(fn){const run=()=>fn();addEventListener('scroll',run,{passive:true});addEventListener('resize',run);run();}
function sectionProgress(el){const r=el.getBoundingClientRect();const total=el.offsetHeight-innerHeight;
  return clamp(-r.top/Math.max(total,1));}
"""
REVEAL_JS = """
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}}),{threshold:.25});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
"""

effects = []

# 1 Sticky Headers
effects.append(page(1,"Sticky Headers","sticky-headers","""
header{position:sticky;top:0;z-index:40;display:flex;justify-content:space-between;align-items:center;
padding:26px 32px;transition:all .35s ease;background:transparent}
header.scrolled{padding:12px 32px;background:rgba(246,245,241,.92);backdrop-filter:blur(10px);
box-shadow:0 6px 24px rgba(22,19,14,.10);border-bottom:1px solid var(--line)}
.logo{font-weight:800;font-size:22px}nav{display:flex;gap:22px;font-size:15px}
""","""
<header id="hdr"><div class="logo">Brand<span class="accent">.</span></div>
<nav><span>Work</span><span>Studio</span><span>Contact</span></nav></header>
<section><h1>Sticky<br>Headers</h1><p>The header shrinks and gains a background once you scroll. Keep going ↓</p></section>
<section><h2>Still reachable</h2><p>Navigation stays one tap away on long pages.</p></section>
<section><h2>End</h2><p>Scroll back up — the header relaxes again.</p></section>
""","""
const hdr=document.getElementById('hdr');
addEventListener('scroll',()=>hdr.classList.toggle('scrolled',scrollY>60),{passive:true});
"""))

# 2 Footer Reveal
effects.append(page(2,"Footer Reveal","footer-reveal","""
main{position:relative;z-index:1;background:var(--paper);margin-bottom:70vh;
box-shadow:0 30px 60px rgba(22,19,14,.18);border-radius:0 0 28px 28px}
footer{position:fixed;left:0;right:0;bottom:0;height:70vh;z-index:0;background:var(--ink);color:var(--paper);
display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
footer h2{font-size:clamp(44px,9vw,110px)}footer p{color:#CFC9BA}
""","""
<main>
<section><h1>Footer<br>Reveal</h1><p>The footer hides behind the page. Scroll to uncover it.</p></section>
<section><h2>Almost there</h2><p>The main content lifts away like a curtain.</p></section>
</main>
<footer><h2>Got a project?</h2><p>Let's talk → hello@example.com</p></footer>
"""))

# 3 Scale-up Headline
effects.append(page(3,"Scale-up Headline","scale-up-headline","""
.stage{height:300vh;position:relative}
.pin{position:sticky;top:0;height:100vh;display:flex;align-items:center;justify-content:center;overflow:hidden}
.big{font-size:clamp(60px,14vw,200px);font-weight:900;letter-spacing:-.03em;will-change:transform}
""","""
<div class="stage" id="stage"><div class="pin"><div class="big" id="big">BIGGER</div></div></div>
<section><h2>That was the effect</h2><p>Headline scale is scrubbed to scroll progress while the section is pinned.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),big=document.getElementById('big');
onScroll(()=>{const p=sectionProgress(stage);big.style.transform=`scale(${.25+p*1.6})`;
big.style.opacity=.25+p*.75;});
"""))

# 4 Card Flip In
cards="".join(f'<div class="card reveal" style="transition-delay:{i*0.12}s"><h2>Card {i+1}</h2><p>Flips in on the X axis as it enters the viewport.</p></div>' for i in range(6))
effects.append(page(4,"Card Flip In","card-flip-in","""
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px;width:min(1000px,100%);perspective:900px}
.reveal{opacity:0;transform:rotateX(85deg);transform-origin:bottom;transition:all .8s cubic-bezier(.2,.7,.2,1)}
.reveal.in{opacity:1;transform:rotateX(0)}
""",f"""
<section><h1>Card Flip In</h1><p>Scroll down — cards flip up into place, staggered.</p></section>
<section><div class="grid">{cards}</div></section>
""",REVEAL_JS))

# 5 Skew Scroll
effects.append(page(5,"Skew Scroll","skew-scroll","""
.wrap{will-change:transform}
.row{width:min(760px,100%);margin:18px auto}
""","""
<div class="wrap" id="wrap">
<section><h1>Skew Scroll</h1><p>Scroll fast — the page leans with your velocity, then settles.</p></section>
<section>"""+ "".join(f'<div class="card row"><h2>Block {i+1}</h2><p>Velocity-based skew, clamped to a few degrees so text stays readable.</p></div>' for i in range(4))+"""
</section></div>
""","""
const wrap=document.getElementById('wrap');let last=scrollY,skew=0;
(function loop(){const v=scrollY-last;last=scrollY;
skew+=(Math.max(-6,Math.min(6,v*.35))-skew)*.12;
wrap.style.transform=`skewY(${skew.toFixed(2)}deg)`;requestAnimationFrame(loop);})();
"""))

# 6 Expanding Video
effects.append(page(6,"Expanding Video","expanding-video","""
.stage{height:300vh}.pin{position:sticky;top:0;height:100vh;display:flex;align-items:center;justify-content:center}
.media{width:100vw;height:100vh;border-radius:24px;overflow:hidden;position:relative;
background:linear-gradient(135deg,#FF3B1F,#FF8A3D 55%,#FFC53D);will-change:clip-path}
.media span{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;
color:#fff;font-size:clamp(28px,6vw,64px);font-weight:800}
""","""
<div class="stage" id="stage"><div class="pin"><div class="media" id="media"><span>▶ Watch the film</span></div></div></div>
<section><h2>Full-bleed</h2><p>Clip-path expands the media from a card to the whole screen. Swap the gradient for a &lt;video&gt;.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),media=document.getElementById('media');
onScroll(()=>{const p=sectionProgress(stage);const x=(1-p)*22,y=(1-p)*18;
media.style.clipPath=`inset(${y}% ${x}% ${y}% ${x}% round 24px)`;});
"""))

# 7 Cards Fan Out
fan="".join(f'<div class="fancard" style="background:hsl({14+i*36} 85% 62%)">{i+1}</div>' for i in range(5))
effects.append(page(7,"Cards Fan Out","cards-fan-out","""
.stage{height:300vh}.pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center}
.deck{position:relative;width:220px;height:300px;margin-top:30px}
.fancard{position:absolute;inset:0;border-radius:20px;display:flex;align-items:center;justify-content:center;
font-size:64px;font-weight:900;color:#fff;box-shadow:0 18px 40px rgba(22,19,14,.22);will-change:transform}
""",f"""
<div class="stage" id="stage"><div class="pin"><h2>Cards Fan Out</h2><div class="deck">{fan}</div></div></div>
<section><h2>Fanned</h2><p>A stacked deck spreads into a fan as you scroll.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),cards=[...document.querySelectorAll('.fancard')];
onScroll(()=>{const p=sectionProgress(stage);
cards.forEach((c,i)=>{const off=i-(cards.length-1)/2;
c.style.transform=`translateX(${off*p*150}px) rotate(${off*p*14}deg) translateY(${Math.abs(off)*p*26}px)`;});});
"""))

# 8 Timeline Fill
steps="".join(f'<div class="step"><div class="dot"></div><div><h2>{t}</h2><p>Step {i+1} of the process.</p></div></div>' for i,t in enumerate(["Research","Wireframes","Visual design","Handoff"]))
effects.append(page(8,"Timeline Fill","timeline-fill","""
.tl{position:relative;width:min(640px,100%);text-align:left;padding-left:56px}
.track{position:absolute;left:17px;top:0;bottom:0;width:4px;background:var(--line);border-radius:4px}
.fill{position:absolute;left:17px;top:0;width:4px;height:100%;background:var(--accent);border-radius:4px;
transform-origin:top;transform:scaleY(0)}
.step{position:relative;padding:56px 0}
.dot{position:absolute;left:-56px;top:66px;width:38px;height:38px;border-radius:50%;
background:var(--card);border:4px solid var(--line);transition:all .3s}
.step.on .dot{background:var(--accent);border-color:var(--accent)}
""",f"""
<section><h1>Timeline Fill</h1><p>The line fills and steps light up as you scroll.</p></section>
<section><div class="tl" id="tl"><div class="track"></div><div class="fill" id="fill"></div>{steps}</div></section>
""",PROGRESS_JS+"""
const tl=document.getElementById('tl'),fill=document.getElementById('fill'),steps=[...document.querySelectorAll('.step')];
onScroll(()=>{const r=tl.getBoundingClientRect();
const p=clamp((innerHeight*.7-r.top)/r.height);fill.style.transform=`scaleY(${p})`;
steps.forEach((s,i)=>s.classList.toggle('on',p>=(i+.4)/steps.length));});
"""))

# 9 Text Mask Window
effects.append(page(9,"Text Mask Window","text-mask-window","""
.stage{height:300vh}.pin{position:sticky;top:0;height:100vh;display:flex;align-items:center;justify-content:center;overflow:hidden}
.mask{font-size:clamp(80px,20vw,300px);font-weight:900;letter-spacing:-.02em;line-height:1;
background:linear-gradient(120deg,#FF3B1F,#7C3AED 55%,#0EA5E9);background-size:160% 160%;
-webkit-background-clip:text;background-clip:text;color:transparent;will-change:transform,opacity}
""","""
<div class="stage" id="stage"><div class="pin"><div class="mask" id="mask">SCROLL</div></div></div>
<section><h2>Through the letters</h2><p>Swap the gradient for an image or video background to see media through the type.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),mask=document.getElementById('mask');
onScroll(()=>{const p=sectionProgress(stage);
mask.style.transform=`scale(${1+p*2.4})`;mask.style.backgroundPosition=`${p*100}% 50%`;});
"""))

# 10 Zigzag Slide-in
rows="".join(f'<div class="card row reveal {"r" if i%2 else "l"}"><h2>Feature {i+1}</h2><p>Slides in from the {"right" if i%2 else "left"}.</p></div>' for i in range(6))
effects.append(page(10,"Zigzag Slide-in","zigzag-slide-in","""
.row{width:min(680px,100%);margin:16px auto;transition:all .8s cubic-bezier(.2,.7,.2,1)}
.reveal{opacity:0}.reveal.l{transform:translateX(-70px)}.reveal.r{transform:translateX(70px)}
.reveal.in{opacity:1;transform:none}
""",f"""
<section><h1>Zigzag Slide-in</h1><p>Rows alternate in from left and right.</p></section>
<section>{rows}</section>
""",REVEAL_JS))

# 11 Pinned Phone
screens="".join(f'<div class="screen" style="background:hsl({210+i*40} 80% 60%)">Screen {i+1}</div>' for i in range(4))
texts="".join(f'<div class="feat"><h2>Feature {i+1}</h2><p>The phone stays pinned while this text scrolls; the screen crossfades to match.</p></div>' for i in range(4))
effects.append(page(11,"Pinned Phone","pinned-phone","""
.layout{display:grid;grid-template-columns:1fr 1fr;width:min(1000px,100%);gap:40px;align-items:start}
.phonewrap{position:sticky;top:12vh;display:flex;justify-content:center}
.phone{width:250px;height:510px;border:12px solid var(--ink);border-radius:44px;overflow:hidden;position:relative;background:#000}
.screen{position:absolute;inset:0;display:flex;align-items:center;justify-content:center;color:#fff;
font-size:30px;font-weight:800;opacity:0;transition:opacity .5s}
.screen.on{opacity:1}
.feat{min-height:90vh;display:flex;flex-direction:column;justify-content:center;text-align:left}
@media(max-width:700px){.layout{grid-template-columns:1fr}.phonewrap{top:8vh}}
""",f"""
<section><h1>Pinned Phone</h1><p>Classic app landing page pattern.</p></section>
<section><div class="layout"><div class="phonewrap"><div class="phone">{screens}</div></div>
<div id="feats">{texts}</div></div></section>
""","""
const screens=[...document.querySelectorAll('.screen')],feats=[...document.querySelectorAll('.feat')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){
const i=feats.indexOf(e.target);screens.forEach((s,j)=>s.classList.toggle('on',i===j));}}),{threshold:.55});
feats.forEach(f=>io.observe(f));screens[0].classList.add('on');
"""))

# 12 3D Tilt Flatten
effects.append(page(12,"3D Tilt Flatten","3d-tilt-flatten","""
.stage{height:300vh}.pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;perspective:1100px}
.dash{width:min(820px,92vw);aspect-ratio:16/10;border-radius:22px;background:var(--card);
border:1px solid var(--line);box-shadow:0 40px 80px rgba(22,19,14,.20);padding:26px;text-align:left;will-change:transform}
.bar{height:14px;border-radius:8px;background:var(--line);margin:14px 0}
.bar.a{background:var(--accent);width:46%}.bar.b{width:72%}.bar.c{width:58%}
""","""
<div class="stage" id="stage"><div class="pin"><h2>3D Tilt Flatten</h2>
<div class="dash" id="dash"><div class="bar a"></div><div class="bar b"></div><div class="bar c"></div>
<div class="bar b"></div><div class="bar c"></div></div></div></div>
<section><h2>Flat and readable</h2><p>The tilted dashboard rotates to face you as you scroll.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),dash=document.getElementById('dash');
onScroll(()=>{const p=sectionProgress(stage);
dash.style.transform=`rotateX(${(1-p)*32}deg) scale(${.86+p*.14})`;});
"""))

# 13 Section Dots
secs="".join(f'<section id="s{i+1}"><h1>Section {i+1}</h1><p>Use the dots on the right, or just scroll.</p></section>' for i in range(5))
dots="".join(f'<a href="#s{i+1}" aria-label="Section {i+1}"></a>' for i in range(5))
effects.append(page(13,"Section Dots","section-dots","""
.dots{position:fixed;right:22px;top:50%;transform:translateY(-50%);z-index:40;
display:flex;flex-direction:column;gap:14px}
.dots a{width:12px;height:12px;border-radius:50%;background:#C9C2B2;transition:all .3s}
.dots a.on{background:var(--accent);transform:scale(1.45)}
""",f'<nav class="dots">{dots}</nav>{secs}',"""
const secs=[...document.querySelectorAll('section')],dots=[...document.querySelectorAll('.dots a')];
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){
const i=secs.indexOf(e.target);dots.forEach((d,j)=>d.classList.toggle('on',i===j));}}),{threshold:.55});
secs.forEach(s=>io.observe(s));
"""))

# 14 Letter Spread
effects.append(page(14,"Letter Spread","letter-spread","""
.stage{height:300vh}.pin{position:sticky;top:0;height:100vh;display:flex;align-items:center;justify-content:center}
.word{font-size:clamp(56px,13vw,190px);font-weight:900;white-space:nowrap}
.word span{display:inline-block;will-change:transform}
""","""
<div class="stage" id="stage"><div class="pin"><div class="word" id="word">SPREAD</div></div></div>
<section><h2>Spread out</h2><p>Each letter moves away from the center with scroll progress.</p></section>
""",PROGRESS_JS+"""
const word=document.getElementById('word');
word.innerHTML=[...word.textContent].map(c=>`<span>${c}</span>`).join('');
const letters=[...word.children],stage=document.getElementById('stage');
onScroll(()=>{const p=sectionProgress(stage),mid=(letters.length-1)/2;
letters.forEach((l,i)=>l.style.transform=`translateX(${(i-mid)*p*46}px) rotate(${(i-mid)*p*5}deg)`);});
"""))

# 15 Depth Tunnel
rings="".join(f'<div class="ring" style="border-color:hsl({10+i*38} 85% 58%)"></div>' for i in range(7))
effects.append(page(15,"Depth Tunnel","depth-tunnel","""
.stage{height:400vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;
display:flex;align-items:center;justify-content:center;background:#14110C}
.ring{position:absolute;width:46vmin;height:46vmin;border:6px solid;border-radius:50%;will-change:transform,opacity}
.pin h2{position:relative;z-index:2;color:var(--paper)}
""",f"""
<div class="stage" id="stage"><div class="pin">{rings}<h2>Depth Tunnel</h2></div></div>
<section><h2>Through the tunnel</h2><p>Layers zoom past the camera. Keep layer count low for performance.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),rings=[...document.querySelectorAll('.ring')];
onScroll(()=>{const p=sectionProgress(stage);
rings.forEach((r,i)=>{const t=(p*1.4+i/rings.length)%1;
r.style.transform=`scale(${.25+t*3.4}) rotate(${t*40}deg)`;r.style.opacity=1-t;});});
"""))

# 16 Sticky CTA
effects.append(page(16,"Sticky CTA","sticky-cta","""
.cta{position:fixed;left:50%;bottom:22px;transform:translate(-50%,120px);z-index:40;
display:flex;gap:16px;align-items:center;background:var(--ink);color:var(--paper);
padding:14px 14px 14px 24px;border-radius:999px;box-shadow:0 18px 44px rgba(22,19,14,.30);
transition:transform .45s cubic-bezier(.2,.8,.2,1)}
.cta.show{transform:translate(-50%,0)}
.cta button{background:var(--accent);color:#fff;border:0;font:inherit;font-weight:700;
padding:12px 24px;border-radius:999px;cursor:pointer}
""","""
<section id="hero"><h1>Sticky CTA</h1><p>Scroll past the hero — the call-to-action bar slides in and sticks.</p></section>
<section><h2>Details</h2><p>The CTA stays reachable while you read.</p></section>
<section id="end"><h2>Footer zone</h2><p>Near the end it hides again so it never covers footer links.</p></section>
<div class="cta" id="cta"><span>Ready to launch?</span><button>Get started</button></div>
""","""
const cta=document.getElementById('cta');
addEventListener('scroll',()=>{const past=scrollY>innerHeight*.75;
const nearEnd=scrollY+innerHeight>document.body.scrollHeight-innerHeight*.6;
cta.classList.toggle('show',past&&!nearEnd);},{passive:true});
"""))

# 17 Scrub Sequence
effects.append(page(17,"Scrub Sequence","scrub-sequence","""
.stage{height:400vh}.pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:18px}
canvas{width:min(560px,90vw);aspect-ratio:1;background:var(--card);border:1px solid var(--line);border-radius:24px}
.count{font-variant-numeric:tabular-nums;font-weight:700}
""","""
<div class="stage" id="stage"><div class="pin"><h2>Scrub Sequence</h2>
<canvas id="cv" width="640" height="640"></canvas><div class="count" id="count">frame 001 / 120</div></div></div>
<section><h2>Frame by frame</h2><p>Here frames are drawn procedurally; in production, preload image frames and draw the matching one to canvas.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),cv=document.getElementById('cv'),ctx=cv.getContext('2d'),
count=document.getElementById('count'),FRAMES=120;
function draw(f){const t=f/(FRAMES-1);ctx.clearRect(0,0,640,640);
ctx.save();ctx.translate(320,320);ctx.rotate(t*Math.PI*2);
const s=.55+t*.6;ctx.scale(s,s);
ctx.fillStyle='#FF3B1F';ctx.beginPath();ctx.roundRect(-130,-130,260,260,36);ctx.fill();
ctx.fillStyle='#F6F5F1';ctx.beginPath();ctx.arc(0,0,58,0,7);ctx.fill();ctx.restore();
count.textContent=`frame ${String(f+1).padStart(3,'0')} / ${FRAMES}`;}
onScroll(()=>draw(Math.round(sectionProgress(stage)*(FRAMES-1))));
"""))

# 18 Scatter Gallery
tiles="".join(f'<div class="tile" style="background:hsl({i*40} 80% 62%)">{i+1}</div>' for i in range(9))
effects.append(page(18,"Scatter Gallery","scatter-gallery","""
.stage{height:320vh}.pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center}
.grid{display:grid;grid-template-columns:repeat(3,150px);gap:14px;margin-top:26px}
.tile{height:150px;border-radius:18px;display:flex;align-items:center;justify-content:center;
color:#fff;font-size:34px;font-weight:900;will-change:transform}
@media(max-width:560px){.grid{grid-template-columns:repeat(3,96px)}.tile{height:96px}}
""",f"""
<div class="stage" id="stage"><div class="pin"><h2>Scatter Gallery</h2><div class="grid">{tiles}</div></div></div>
<section><h2>Assembled</h2><p>Scattered tiles settle into a neat grid.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),tiles=[...document.querySelectorAll('.tile')];
const seeds=tiles.map((_,i)=>({x:Math.sin(i*7.3)*260,y:Math.cos(i*5.1)*200,r:Math.sin(i*3.7)*38}));
onScroll(()=>{const p=sectionProgress(stage),q=1-p;
tiles.forEach((t,i)=>t.style.transform=
`translate(${seeds[i].x*q}px,${seeds[i].y*q}px) rotate(${seeds[i].r*q}deg)`);});
"""))

# 19 Collapsing Strips
strips="".join(f'<div class="strip" style="background:hsl({16+i*34} 82% 58%)"><span>0{i+1} {t}</span></div>' for i,t in enumerate(["Discover","Design","Build","Launch","Grow"]))
effects.append(page(19,"Collapsing Strips","collapsing-strips","""
.stage{height:340vh}.pin{position:sticky;top:0;height:100vh;display:flex;flex-direction:column;justify-content:center;padding:70px 24px 24px}
.strips{display:flex;flex-direction:column;gap:10px;width:min(900px,100%);margin:20px auto 0}
.strip{border-radius:18px;color:#fff;display:flex;align-items:center;padding:0 28px;
font-size:clamp(22px,4vw,40px);font-weight:800;overflow:hidden;will-change:height}
""",f"""
<div class="stage" id="stage"><div class="pin"><h2 style="text-align:center">Collapsing Strips</h2>
<div class="strips">{strips}</div></div></div>
<section><h2>Compact index</h2><p>Tall panels collapse into a list, one after another.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),strips=[...document.querySelectorAll('.strip')];
onScroll(()=>{const p=sectionProgress(stage);
strips.forEach((s,i)=>{const local=clamp(p*strips.length-i);
s.style.height=`${150-local*86}px`;});});
"""))

# 20 Zoom-out Grid
cells="".join(f'<div class="cell" style="background:hsl({i*24} 80% 60%)"></div>' for i in range(16))
effects.append(page(20,"Zoom-out Grid","zoom-out-grid","""
.stage{height:320vh}.pin{position:sticky;top:0;height:100vh;overflow:hidden;
display:flex;align-items:center;justify-content:center}
.grid{display:grid;grid-template-columns:repeat(4,180px);gap:12px;will-change:transform}
.cell{height:180px;border-radius:18px}
@media(max-width:820px){.grid{grid-template-columns:repeat(4,22vw)}.cell{height:22vw}}
""",f"""
<div class="stage" id="stage"><div class="pin"><div class="grid" id="grid">{cells}</div></div></div>
<section><h2>The whole mosaic</h2><p>Starts zoomed into one tile, ends on the full grid.</p></section>
""",PROGRESS_JS+"""
const stage=document.getElementById('stage'),grid=document.getElementById('grid');
onScroll(()=>{const p=sectionProgress(stage);
grid.style.transform=`scale(${3.2-p*2.2})`;});
"""))

# index
names = ["Sticky Headers","Footer Reveal","Scale-up Headline","Card Flip In","Skew Scroll",
"Expanding Video","Cards Fan Out","Timeline Fill","Text Mask Window","Zigzag Slide-in",
"Pinned Phone","3D Tilt Flatten","Section Dots","Letter Spread","Depth Tunnel",
"Sticky CTA","Scrub Sequence","Scatter Gallery","Collapsing Strips","Zoom-out Grid"]
items = "".join(
    f'<a class="card item" href="{slug}.html"><span class="num">{i:02d}</span>{names[i-1]}</a>'
    for i, slug in enumerate(effects, 1))
index = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Examples — Scroll Effects Reference</title>
<style>{BASE_CSS}
.list{{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;width:min(1000px,100%)}}
.item{{display:flex;gap:14px;align-items:center;text-decoration:none;color:var(--ink);font-weight:700;font-size:18px}}
.item:hover{{border-color:var(--accent)}}
.num{{color:var(--accent);font-variant-numeric:tabular-nums}}
</style></head><body>
<section><h1>20 Scroll Effects</h1>
<p>Every example is a single self-contained HTML file. Open one and scroll — then copy the code into your project.</p>
<div class="list">{items}</div></section>
</body></html>
"""
(EX / "index.html").write_text(index)
print(f"wrote {len(effects)} examples + index")
