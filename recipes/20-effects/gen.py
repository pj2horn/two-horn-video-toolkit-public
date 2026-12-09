import json, random, math
random.seed(7)
DUR = 25.24
head = json.load(open('head.json'))
HEAD = [h for h in head if h]

FX = [  # name, start, end, fullscreen?
 ("Live cursor", 0.15, 1.35, 0), ("Clone row", 1.35, 2.55, 0), ("Day dial", 2.55, 3.75, 0),
 ("Predict keys", 3.75, 4.85, 0), ("Orbit ring", 4.85, 5.95, 0), ("Post wall", 6.0, 7.1, 0),
 ("Letter dive", 7.1, 7.95, 1), ("Comment drop", 7.95, 10.85, 0), ("Layer explode", 10.95, 12.05, 0),
 ("Sketch words", 12.05, 12.95, 0), ("Blade slice", 12.95, 13.75, 0), ("Head stack", 13.75, 14.85, 0),
 ("Rack focus", 14.85, 15.95, 0), ("Banknote", 16.0, 17.05, 1), ("Voice note", 17.05, 18.2, 0),
 ("Impact frame", 18.2, 19.15, 1), ("Press front", 19.2, 20.5, 1), ("Paper tear", 20.5, 20.95, 1),
 ("Code body", 21.0, 21.95, 1)]
N = len(FX)

def clip(id_, s, d, track, cls="", extra="", inner="", tag="div"):
    return f'<{tag} id="{id_}" class="clip {cls}" data-start="{s:.2f}" data-duration="{d:.2f}" data-track-index="{track}" {extra}>{inner}</{tag}>'

def vid(id_, src, s, d, track, mstart=None, extra=""):
    ms = f' data-media-start="{mstart:.2f}"' if mstart is not None else ""
    return f'<video id="{id_}" class="clip" src="{src}" data-start="{s:.2f}" data-duration="{d:.2f}" data-track-index="{track}"{ms} muted playsinline {extra}></video>'

H = []  # html pieces
# ---------- behind layer (between plate and cutout)
# clone row
clones = ""
for i in range(6):
    side = -1 if i % 2 == 0 else 1; k = i // 2 + 1
    clones += f'<div class="cl" id="cl{i}" data-side="{side}" data-k="{k}">{vid(f"clv{i}", "assets/cutout.webm", 1.35, 1.2, 20+i, 1.35, "data-layout-allow-occlusion")}</div>'
H_behind = f'<div id="fxClone" class="full fxw">{clones}</div>'
# day dial
ticks = ""
for i in range(60):
    a = i * 6; L = 46 if i % 5 == 0 else 22; w = 5 if i % 5 == 0 else 2
    ticks += f'<line x1="0" y1="-640" x2="0" y2="{-640+L}" stroke="#2a2a26" stroke-width="{w}" transform="rotate({a})"/>'
nums = ""
for i in range(1, 13):
    a = math.radians(i * 30); r = 530
    nums += f'<text x="{r*math.sin(a):.0f}" y="{-r*math.cos(a)+30:.0f}" font-family="Playfair Display" font-size="96" text-anchor="middle" fill="#2a2a26">{i}</text>'
words = ""
for i in range(8):
    a = i * 45 + 15
    words += f'<text transform="rotate({a}) translate(0,-380)" font-family="Playfair Display" font-style="italic" font-size="64" text-anchor="middle" fill="#2a2a26">{"dial" if i%3==0 else "day"}</text>'
dial = f'''<svg viewBox="-700 -700 1400 1400" width="1400" height="1400" id="dialsvg"><defs><mask id="dialmask"><path id="dialwedge" d="M0 0Z" fill="#fff"/></mask></defs>
<g mask="url(#dialmask)"><circle r="690" fill="#efe9db"/><circle r="650" fill="none" stroke="#2a2a26" stroke-width="3"/><circle r="300" fill="none" stroke="#2a2a26" stroke-width="2"/>
<g id="dialface">{ticks}{nums}{words}</g><line id="dialhand" x1="0" y1="0" x2="0" y2="-690" stroke="#2a2a26" stroke-width="4"/></g></svg>'''
H_behind += clip("fxDial", 2.55, 1.2, 11, "full", "", f'<div id="dialwrap">{dial}</div>')
# post wall
tiles = ""
pal = ["#2d3b33", "#4a5a50", "#6f7f72", "#9aa79b", "#c9d1c4", "#e8ebe2", "#1d2621", "#b8a77a", "#7c8f6a"]
cols, rows, ts = 19, 24, 52
order = []
for r in range(rows):
    for c in range(cols):
        tiles += f'<div class="tile" style="left:{c*(ts+4)+12}px;top:{r*(ts+4)+190}px;background:{random.choice(pal)}"></div>'
H_behind += clip("fxWall", 6.0, 1.1, 12, "full", "", f'<div id="wall">{tiles}</div><div id="wallday" class="mono">DAY <span id="wd">327</span></div><div id="wallcnt"><span id="wc">823</span> <small>POSTS</small></div>')
# sketch paper
sk = '''<svg viewBox="0 0 1080 1920" width="1080" height="1920"><defs><pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><line x1="0" y1="0" x2="0" y2="10" stroke="#b3263a" stroke-width="4"/></pattern></defs>
<text id="skA" x="90" y="250" font-family="Instrument Serif" font-style="italic" font-size="120" fill="none" stroke="#3a3a3a" stroke-width="2.5">sketch</text>
<text id="skB" x="60" y="560" font-family="Playfair Display" font-weight="700" font-size="330" fill="url(#hatch)" fill-opacity="0" stroke="#3a3a3a" stroke-width="3">words</text>
<path id="skU" d="M70 620 C 300 600, 600 640, 960 605" fill="none" stroke="#c9a227" stroke-width="10" stroke-linecap="round"/></svg>'''
H_behind += clip("fxSketch", 12.05, 0.9, 13, "full", "", f'<div id="paper"></div>{sk}')
# orbit back half
ring_letters = list("ORBIT RING · ")
def ring(idp, back):
    s = ""
    n = len(ring_letters)
    for i, ch in enumerate(ring_letters):
        a = i * 360 / n + (180 if back else 0)
        z = -1 if back else 1
        s += f'<span class="rl" style="transform:rotateY({a:.1f}deg) translateZ(calc(var(--R)*{z}))">{ch}</span>'
    return f'<div class="ringpos" id="{idp}pos"><div class="ringtilt"><div class="ringspin" id="{idp}spin">{s}</div></div></div>'
H_behind += clip("fxOrbitB", 4.85, 1.1, 14, "full", "", ring("rb", True))

# ---------- front layer (above cutout)
F = []
# title pills
F.append(clip("title", 0.0, 2.6, 30, "", "", '<div id="t1" class="pill big">19 video effects in 25 seconds</div><div id="t2" class="pill big">built by <b style="color:#d97757">Claude</b></div>'))
# live cursor svg
hd = 8
handles = "".join(f'<rect class="hdl" id="h{i}" width="{hd*2}" height="{hd*2}" fill="#fff" stroke="#c9a227" stroke-width="3"/>' for i in range(8))
F.append(clip("fxCursor", 0.15, 1.2, 31, "full", "", f'''<svg width="1080" height="1920" viewBox="0 0 1080 1920"><rect id="selbox" fill="rgba(201,162,39,.08)" stroke="#c9a227" stroke-width="3"/>{handles}
<g id="dim"><rect id="dimbg" rx="8" height="40" width="170" fill="#c9a227"/><text id="dimt" font-family="JetBrains Mono" font-size="24" fill="#111" text-anchor="middle">0 × 0</text></g>
<g id="cur"><path d="M0 0 L0 44 L12 33 L21 52 L29 48 L20 30 L36 30 Z" fill="#fff" stroke="#111" stroke-width="3"/><rect x="26" y="44" rx="12" width="104" height="36" fill="#d97757"/><text x="78" y="70" font-family="Inter" font-weight="700" font-size="22" fill="#fff" text-anchor="middle">Claude</text></g></svg>'''))
# keyboard
keys = ""
for row, off in (("qwertyuiop", 0), ("asdfghjkl", 27), ("zxcvbnm", 81)):
    for j, ch in enumerate(row):
        keys += f'<div class="key" id="k_{ch}" style="left:{14+off+j*53}px;top:{ {"q":0,"a":1,"z":2}[row[0]]*78+20}px">{ch}</div>'
typed = ["Predict ", "Predict k", "Predict ke", "Predict key", "Predict keys"]
ty = "".join(f'<span class="ty" id="ty{i}">{t}<i class="caret"></i></span>' for i, t in enumerate(typed))
chips = '<div class="chips" id="ch0"><span>k</span><span>keys</span><span>keep</span></div><div class="chips" id="ch1"><span>key</span><span>keys</span><span>keyboard</span></div>'
F.append(clip("fxKeys", 3.75, 1.1, 32, "full", "", f'<div id="kb"><div id="kbfield">{ty}<div id="kbsend">↑</div></div>{chips}<div id="keys">{keys}<div id="kpop">k</div><div class="key wide" style="left:150px;top:254px;width:250px">space</div></div></div>'))
# orbit front
F.append(clip("fxOrbitF", 4.85, 1.1, 33, "full", "", ring("rf", False)))
# letter dive
F.append('<div id="fxDive" class="full fxw"><div id="cream"></div><div id="divewrap">' + vid("divev", "assets/plate.mp4", 7.1, 0.85, 26, 7.1) + '</div></div>')
# comment drop
F.append(clip("fxComment", 7.95, 2.9, 35, "full", "", '''
<div id="cbox"><div class="av" style="background:#6b8f71"></div><div id="cin">Add a comment…</div><div id="cedit">EDIT</div><div id="cpost">Post</div></div>
<div id="cdrop">EDIT</div>
<div id="cthread"><div class="cm" id="cm1"><div class="av" style="background:#d97757"></div><div><b>twohorn</b> <small>pinned</small><br>Comment EDIT to get access to these + 40 more</div><span class="heart">♥</span></div>
<div class="cm" id="cm2"><div class="av" style="background:#6b8f71"></div><div><b>you</b> <small>now</small><br>EDIT</div><span class="heart">♡</span></div></div>
<div id="cta"><div class="pill cta" id="cta1">Comment <b>EDIT</b></div><div class="pill cta" id="cta2">to get access to these</div><div class="pill cta" id="cta3">+ 40 more effects</div></div>'''))
# layer explode labels / title / wave
bars = "".join(f'<i style="height:{random.randint(14,90)}px"></i>' for _ in range(48))
F.append(clip("fxLayersUI", 10.95, 1.1, 36, "full", "", '<div id="lxlabels" class="mono">ROOM&nbsp;&nbsp;&nbsp;TYPE&nbsp;&nbsp;&nbsp;ME&nbsp;&nbsp;&nbsp;LIST&nbsp;&nbsp;&nbsp;SOUND</div>'))
# blade
F.append('<div id="fxBlade" class="full fxw"><div id="bladecopy">' + vid("bladev", "assets/plate.mp4", 12.95, 0.8, 27, 12.95) + '</div><div id="bladeline"></div></div>')
# head stack
tags = ["Live cursor", "Banknote", "Orbit ring", "Blade slice", "Press front", "Dolly zoom", "Voice note", "Day dial"]
tg = "".join(f'<div class="tag" id="tag{i}">{t.split(' ',1)[0]} <small>{(t.split(' ',1)+[''])[1]}</small></div>' for i, t in enumerate(tags))
F.append(clip("fxStack", 13.75, 1.1, 38, "full", "", f'<div id="stackpos">{tg}</div>'))
# voice note
vbars = "".join(f'<i style="height:{random.randint(10,64)}px"></i>' for _ in range(34))
F.append(clip("fxVoice", 17.05, 1.15, 39, "full", "", f'<div id="vn"><div id="vplay">▶</div><div id="vbars">{vbars}<div id="vfill">{vbars}</div></div><div id="vtime" class="mono">0:0<span id="vt">0</span></div><div id="vup">↑</div></div><div class="av big" id="vav"></div><div id="vdel">Delivered ✓</div><div id="vtag" class="pill">Voice note</div>'))
# banknote
F.append(clip("fxNote", 16.0, 1.05, 40, "full", "", '''<div id="note"><div id="nborder"></div><div id="ninner">
<div class="ncorner" style="left:30px;top:24px">1</div><div class="ncorner" style="right:30px;top:24px">1</div>
<div id="nserial">TH 17495335 VE</div><div id="noval"><img src="assets/note.png" id="nimg"></div>
<div id="nnum"><span id="nn">1</span></div><div id="ntitle">AI VIDEO EDITING MASTERCLASS</div>
<div id="nsmall">THIS NOTE IS NOT MONEY · THE NUMBER IS REAL</div></div></div>'''))
# impact
spokes = ""
for i in range(150):
    a = random.uniform(0, 360); w = random.uniform(0.4, 1.6); r0 = random.uniform(330, 600)
    a1, a2 = math.radians(a - w / 2), math.radians(a + w / 2)
    R = 2200
    spokes += f'<path d="M{540+r0*math.cos(math.radians(a)):.0f} {820+r0*math.sin(math.radians(a)):.0f} L{540+R*math.cos(a1):.0f} {820+R*math.sin(a1):.0f} L{540+R*math.cos(a2):.0f} {820+R*math.sin(a2):.0f}Z" fill="#111"/>'
F.append(clip("fxImpact", 18.2, 0.95, 41, "full", "", f'<div id="impwrap"><div id="impbg"></div><svg width="1080" height="1920" id="spokes">{spokes}</svg><img src="assets/impact.png" id="impimg"><div id="imptxt">IMPACT</div></div><div id="impflash"></div>'))
# press front (two torn halves)
fxlist = "".join(f"<p><i>{n}.</i> {d}</p>" for n, d in [("Live cursor", "A cursor named Claude draws the frame."), ("Clone row", "Six more of him, all talking."), ("Day dial", "The clock sweeps the room."), ("Predict keys", "A keyboard types the name."), ("Orbit ring", "Type goes round the head."), ("Post wall", "1,711 posts and counting.")])
fxlist2 = "".join(f"<p><i>{n}.</i> {d}</p>" for n, d in [("Letter dive", "The camera falls into a letter."), ("Comment drop", "The call to action, as a comment."), ("Layer explode", "The frame comes apart in 3D."), ("Head stack", "The list piles on his cap."), ("Banknote", "His face, in engraving."), ("Impact frame", "Manga ink and speed lines.")])
page = f'''<div class="page"><div id="mast"><div class="ed">Final Edition<br><small>This page is on screen for 1.3 seconds</small></div><h1>The Daily Reel</h1><div class="ed r">Late News<br><small>Effects inside</small></div></div>
<div class="dl mono"><span>TWOHORN.COM</span><span>THURSDAY, DECEMBER 3, 2026</span><span>VOL. 01</span></div>
<h2>19 VIDEO EFFECTS</h2><h3>in 25 seconds, built by Claude.</h3>
<div class="cols"><div class="col"><h4>The List</h4>{fxlist}</div><div class="photo">{{V}}<div class="cap">Reading the list, at the office.</div></div><div class="col">{fxlist2}</div></div></div>'''
tearL = "0 0, 560 0, 530 120, 575 260, 520 420, 565 590, 515 760, 570 930, 525 1100, 580 1280, 530 1450, 572 1620, 540 1780, 560 1920, 0 1920"
tearR = "560 0, 1080 0, 1080 1920, 560 1920, 540 1780, 572 1620, 530 1450, 580 1280, 525 1100, 570 930, 515 760, 565 590, 520 420, 575 260, 530 120"
tearL = ", ".join(f"{p.split()[0]}px {p.split()[1]}px" for p in tearL.split(", "))
tearR = ", ".join(f"{p.split()[0]}px {p.split()[1]}px" for p in tearR.split(", "))
pL = page.replace("{V}", vid("htL", "assets/halftone.mp4", 19.2, 1.75, 28, 0.0)).replace('id="mast"','')
pR = page.replace("{V}", vid("htR", "assets/halftone.mp4", 19.2, 1.75, 29, 0.0)).replace('id="mast"','')
F.append(f'<div id="fxPress" class="full fxw"><div id="press"><div class="half" id="hL" style="clip-path:polygon({tearL})">{pL}</div><div class="half" id="hR" style="clip-path:polygon({tearR})">{pR}</div></div></div>')
# code body
F.append('<div id="fxCode" class="full fxw">' + vid("codev", "assets/codebody.mp4", 21.0, 0.95, 46, 0.1, 'style="width:100%;height:100%;object-fit:cover"') + '</div>')
# closing CTA
F.append(clip("fxEnd", 22.3, 2.94, 44, "full", "", '<div id="endcta"><div class="pill cta" id="e1">Comment <b>EDIT</b></div><div class="pill cta" id="e2">for all 19 + 40 more</div></div>'))

# ---------- checklist panel
items = "".join(f'<div class="it" id="it{i}"><span class="n">{i+1:02d}</span>{n}</div>' for i, (n, *_r) in enumerate(FX))
panel = f'<div id="panel"><div id="phead" class="mono"><span>IN THIS VIDEO</span><span><span id="pc">01</span> / {N}</span></div><div id="plist"><div id="phl"></div>{items}</div><div id="pbtn">+ 40 more effects</div></div>'

# ---------- audio
SFX = []
def sfx(name, t, vol=0.5):
    SFX.append(f'<audio id="sfx{len(SFX)}" class="clip" src="assets/sfx/{name}.mp3" data-start="{t:.2f}" data-duration="0.6" data-track-index="{60+len(SFX)%8}" data-volume="{vol}"></audio>')
for i, (n, s, e, fs) in enumerate(FX):
    sfx("swosh-06" if i % 2 else "swosh-13", max(0, s - 0.05), 0.35)
for t in (3.95, 4.15, 4.35, 4.55):
    sfx("keypress-004", t, 0.6)
sfx("impactPlate_heavy_003", 18.22, 0.8); sfx("photo", 16.0, 0.5); sfx("click2", 9.0, 0.6); sfx("select_001", 9.3, 0.6)
sfx("highUp", 10.95, 0.5); sfx("phaseJump5", 21.0, 0.6); sfx("swosh-31", 20.5, 0.6); sfx("impactMetal_heavy_000", 12.97, 0.5)

css = open('style.css').read()
js = open('anim.js').read().replace('__HEAD__', json.dumps(HEAD)).replace('__FX__', json.dumps(FX))
plate = vid("plate","assets/plate.mp4",0,DUR,0,None,'data-has-audio="true"').replace(" muted","")
html = f'''<!doctype html><html lang="en"><head><meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script><style>{css}</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
<div id="world">
 <div id="lyPlate" class="ly">{plate}<div id="pblur">{vid("pblurv","assets/plate_blur.mp4",0,DUR,1)}</div></div>
 <div id="lyBehind" class="ly">{H_behind}</div>
 <div id="lyCut" class="ly">{vid("cut","assets/cutout.webm",0,DUR,3,None,"data-layout-allow-occlusion")}</div>
 <div id="lyFront" class="ly">{''.join(F)}</div>
 <div id="lyPanel" class="ly">{panel}</div>
 <div id="lyWave" class="ly"><div id="lxtitle">layer<br>explode</div><div id="lxwave">{bars}</div></div>
</div>
<div id="flash"></div>
<audio id="music" class="clip" src="assets/music.mp3" data-start="0" data-duration="{DUR}" data-track-index="5" data-volume="0.18"></audio>
{''.join(SFX)}
</div>
<script>{js}</script></body></html>'''
open('index.html', 'w').write(html)
print(len(html))
