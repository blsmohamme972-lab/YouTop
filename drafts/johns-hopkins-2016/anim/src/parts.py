"""Drawing parts shared by several storyboards of the plate look."""
import math, random

def myocardium(x0=22, y0=120, cols=5, rows=5, w=140, h=72, gap=16):
    """A field of heart muscle cells (brick pattern). Returns (svg, centre(r, c))."""
    def centre(r, c):
        return (x0 + c * (w + gap) + (r % 2) * (w + gap) / 2 + w / 2, y0 + r * (h + gap) + h / 2)
    out = ""
    for r in range(rows):
        for c in range(cols):
            cx, cy = centre(r, c)
            out += (f'<g id="m{r}{c}" class="myo"><rect class="muscle" x="{cx - w / 2:.0f}" y="{cy - h / 2:.0f}" width="{w}" height="{h}" rx="{h / 2:.0f}"/>'
                    f'<ellipse cx="{cx:.0f}" cy="{cy:.0f}" rx="17" ry="10" fill="#A9574A"/></g>')
    return out, centre

def cells(cx, cy, n, cls, rx=110, ry=62, r=12, seed=1, kind="sysC"):
    """n small round cells (lymphocytes) scattered on an ellipse round (cx, cy)."""
    rnd = random.Random(seed)
    out = ""
    for i in range(n):
        a = 2 * math.pi * i / n + rnd.uniform(-0.2, 0.2); k = rnd.uniform(0.86, 1.12)
        out += f'<circle class="{kind} {cls}" style="stroke-width:2" cx="{cx + rx * k * math.cos(a):.0f}" cy="{cy + ry * k * math.sin(a):.0f}" r="{r}"/>'
    return out

def antibody(x, y, cls="", rot=0, kind="ln-sysC", s=1.0, ident="", down=False):
    """A Y-shaped antibody whose stem ends at (x, y); down=True draws it with its arms downwards.
    (Move it with absolute x and y; do not give it a rotation and then move it.)"""
    k = -1 if down else 1
    i = f' id="{ident}"' if ident else ""
    return (f'<g{i} class="{cls}" transform="translate({x} {y})"><path class="{kind}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" '
            f'd="M0 0 L0 {-34 * k} M0 {-34 * k} L-20 {-62 * k} M0 {-34 * k} L20 {-62 * k}"/></g>')

def heart4(lvad=False):
    """A frontal section of the heart, as on a plate: right heart on the left of the picture, apex down
    and to the right. Ids: #ra #la #rv #lv (cavities), #lvot, #ao (ascending aorta), #av (aortic valve),
    #mv, #tv; with lvad=True also #inflow, #pump, #graft (apex to ascending aorta) and #lvadpath for flow."""
    s = """
  <path id="ao" class="artery" style="stroke-width:50" d="M456 214 C452 150 440 110 400 70"/>
  <path class="vein" style="stroke-width:44" d="M520 210 C540 150 600 110 660 100"/>
  <path id="hbody" class="muscle" d="M450 170 C330 150 190 200 180 350 C170 520 300 700 520 800 C640 720 760 560 750 380 C745 230 600 150 450 170 Z"/>
  <path id="ra" class="cavity" style="fill:#DCE4F4" d="M212 340 C212 252 330 224 408 250 L408 400 L226 400 C216 380 212 360 212 340 Z"/>
  <path id="la" class="cavity" d="M494 240 C590 212 714 262 718 360 L714 400 L494 400 Z"/>
  <path id="rv" class="cavity" style="fill:#DCE4F4" d="M236 440 L408 440 L430 698 C340 650 262 560 236 440 Z"/>
  <path id="lv" class="cavity" d="M494 440 L714 440 C700 580 622 700 526 762 C502 700 494 560 494 440 Z"/>
  <path id="lvot" class="cavity" d="M436 214 L476 214 L494 440 L462 440 Z"/>
  <g id="av"><path class="leaflet" style="stroke-width:7" d="M436 222 L454 244 M476 222 L458 244"/></g>
  <g id="tv"><path class="leaflet" style="stroke-width:7" d="M236 420 L300 432 M408 420 L344 432"/></g>
  <g id="mv"><path class="leaflet" style="stroke-width:7" d="M508 420 L574 434 M714 420 L640 434"/></g>
"""
    if lvad:
        s += """
  <path id="graft" class="graft" d="M452 846 C250 830 96 620 116 380 C128 240 250 130 400 112"/>
  <path id="inflow" class="metal" d="M500 742 L556 742 L548 812 L508 812 Z"/>
  <g id="pump"><circle class="metal" cx="520" cy="846" r="56"/><path class="line" d="M520 808 L520 884 M482 846 L558 846"/></g>
  <path id="lvadpath" fill="none" stroke="none" d="M600 560 C580 660 540 720 528 760 L520 846 L452 846 C250 830 96 620 116 380 C128 240 250 130 400 112 L420 70"/>
"""
    return s

# A left ventricle in long axis that can be morphed between shapes (same commands in every path).
LVN = dict(wall="M250 300 C250 560 350 780 450 824 C550 780 650 560 650 300 Z", cav="M300 300 C300 520 380 720 450 762 C520 720 600 520 600 300 Z",
           la="M300 300 L300 170 C300 96 600 96 600 170 L600 300 Z", law="M262 300 L262 164 C262 54 638 54 638 164 L638 300 Z",
           ant="M300 300 L454 332", post="M600 300 L446 332", ca="M454 332 L372 600", cp="M446 332 L528 600", pa=(0, 0), pp=(0, 0))
LVD = dict(wall="M176 300 C160 596 318 800 450 810 C582 800 740 596 724 300 Z", cav="M208 300 C196 566 330 766 450 774 C570 766 704 566 692 300 Z",
           la="M208 300 L250 170 C270 96 630 96 650 170 L692 300 Z", law="M170 300 L212 164 C240 54 660 54 688 164 L730 300 Z",
           ant="M208 300 L398 404", post="M692 300 L502 404", ca="M398 404 L302 620", cp="M502 404 L598 620", pa=(-70, 20), pp=(70, 20))

def lv_long(s=LVN):
    """Long-axis left ventricle with atrium, mitral leaflets, chords and papillary muscles.
    Ids: #lw #lc #law #la #ant #post #ca #cp #pa #pp."""
    return f"""
  <path id="law" class="wall" d="{s['law']}"/><path id="la" class="cavity" d="{s['la']}"/>
  <path id="lw" class="muscle" d="{s['wall']}"/><path id="lc" class="cavity" d="{s['cav']}"/>
  <g id="pa"><path class="muscle-dark" d="M346 690 L360 596 L386 600 L392 706 Z"/></g><g id="pp"><path class="muscle-dark" d="M554 690 L540 596 L514 600 L508 706 Z"/></g>
  <path id="ca" class="chord" d="{s['ca']}"/><path id="cp" class="chord" d="{s['cp']}"/>
  <path id="ant" class="leaflet" d="{s['ant']}"/><path id="post" class="leaflet" d="{s['post']}"/>
"""

def lv_morph(to, s, dur=1.8, cue=None, note=None, at=None):
    """Steps that take the lv_long drawing to shape s (LVN, LVD or one of your own)."""
    kw = dict(dur=dur, ease="power2.inOut")
    first = dict(kw)
    if note: first["note"] = note
    if at is not None: first["at"] = at
    steps = [to("#lw", cue, attr={"d": s["wall"]}, **first)]
    for i, k in (("#lc", "cav"), ("#la", "la"), ("#law", "law"), ("#ant", "ant"), ("#post", "post"), ("#ca", "ca"), ("#cp", "cp")):
        steps.append(to(i, attr={"d": s[k]}, **kw))
    steps.append(to("#pa", x=s["pa"][0], y=s["pa"][1], **kw)); steps.append(to("#pp", x=s["pp"][0], y=s["pp"][1], **kw))
    return steps

LVR = dict(LVD); LVR.update(wall="M236 300 C226 520 300 690 450 700 C600 690 674 520 664 300 Z", cav="M276 300 C268 500 330 650 450 656 C570 650 632 500 624 300 Z",
           la="M276 300 L290 170 C300 96 600 96 610 170 L624 300 Z", law="M238 300 L252 164 C262 54 638 54 648 164 L662 300 Z",
           ant="M276 300 L452 336", post="M624 300 L448 336", ca="M452 336 L372 560", cp="M448 336 L528 560", pa=(0, -40), pp=(0, -40))
SCAR = "M262 610 C320 720 400 772 450 774 C500 772 580 720 638 610 C690 640 560 808 450 810 C340 808 210 640 262 610 Z"   # the apical scar of LVD

def ecg(x0, y, w, beats, h=70):
    """Sinus rhythm as one path."""
    b = w / beats; d = f"M{x0} {y}"
    for _ in range(beats):
        d += (f" l{.16*b:.1f} 0 q{.04*b:.1f} {-h*.2:.0f} {.08*b:.1f} 0 l{.06*b:.1f} 0 l{.02*b:.1f} {h*.12:.0f} l{.03*b:.1f} {-h*1.12:.0f} l{.03*b:.1f} {h*1.25:.0f} l{.02*b:.1f} {-h*.25:.0f}"
              f" l{.1*b:.1f} 0 q{.07*b:.1f} {-h*.34:.0f} {.14*b:.1f} 0 l{.36*b:.1f} 0")
    return d
def vt(x0, y, w, n, h=62):
    """Ventricular tachycardia: wide, fast, regular."""
    a = w / n / 4; d = f"M{x0} {y}"
    for _ in range(n): d += f" q{a:.1f} {-h * 2} {2 * a:.1f} 0 q{a:.1f} {h * 2} {2 * a:.1f} 0"
    return d

import math
def blob(cx, cy, r, rt=None):
    """A circle of four curves whose top point can sit at another radius (rt): every blob morphs into every other."""
    rt = r if rt is None else rt; k = 0.5523
    f = lambda *v: " ".join(f"{x:.0f}" for x in v)
    return (f"M{f(cx + r, cy)} C{f(cx + r, cy - k * r, cx + k * r, cy - rt, cx, cy - rt)} C{f(cx - k * r, cy - rt, cx - r, cy - k * r, cx - r, cy)}"
            f" C{f(cx - r, cy + k * r, cx - k * r, cy + r, cx, cy + r)} C{f(cx + k * r, cy + r, cx + r, cy + k * r, cx + r, cy)} Z")
def sector(cx, cy, r1, r2, a1, a2):
    """Part of a ring between two radii and two angles (degrees, counter-clockwise from 3 o'clock)."""
    p = lambda r, a: f"{cx + r * math.cos(math.radians(a)):.0f} {cy - r * math.sin(math.radians(a)):.0f}"
    return f"M{p(r2, a1)} A{r2} {r2} 0 0 0 {p(r2, a2)} L{p(r1, a2)} A{r1} {r1} 0 0 1 {p(r1, a1)} Z"

def sarcomere(cx=500, cy=330, half=300, rows=5, gap=55, ident="sc"):
    """One sarcomere: Z lines with their thin filaments (#<ident>l, #<ident>r: move them with x to shorten or stretch)
    and the thick filaments with their heads (#<ident>m) in the middle."""
    ys = [cy + (i - (rows - 1) / 2) * gap for i in range(rows)]; top, bot = ys[0] - 26, ys[-1] + 26
    def z(x):
        pts = " ".join(f"L{x + (10 if i % 2 else -10)} {top + i * (bot - top) / 10:.0f}" for i in range(1, 11))
        return f'<path d="M{x - 10} {top} {pts}" fill="none" stroke="#3F4D94" stroke-width="9" stroke-linejoin="round" stroke-linecap="round"/>'
    thin = lambda x0, x1: "".join(f'<path d="M{x0} {y:.0f} L{x1} {y:.0f}" stroke="#C3952E" stroke-width="7" stroke-linecap="round"/>' for y in ys)
    thick = ""
    for y in [(a + b) / 2 for a, b in zip(ys, ys[1:])]:
        thick += f'<path d="M{cx - half * .53:.0f} {y:.0f} L{cx + half * .53:.0f} {y:.0f}" stroke="#7C3A30" stroke-width="19" stroke-linecap="round"/><path d="M{cx - half * .53:.0f} {y - 3:.0f} L{cx + half * .53:.0f} {y - 3:.0f}" stroke="#C97868" stroke-width="9" stroke-linecap="round"/>'
        for k in range(4):
            for s in (-1, 1):
                x = cx + s * (half * .16 + k * half * .11)
                thick += f'<path d="M{x:.0f} {y - 9:.0f} L{x + s * 8:.0f} {y - 20:.0f} M{x:.0f} {y + 9:.0f} L{x + s * 8:.0f} {y + 20:.0f}" stroke="#7C3A30" stroke-width="5" stroke-linecap="round"/>'
    return (f'<g id="{ident}m">{thick}</g><g id="{ident}l">{thin(cx - half, cx - half * .22)}{z(cx - half)}</g><g id="{ident}r">{thin(cx + half * .22, cx + half)}{z(cx + half)}</g>')

# The heart from the front, arrested: a cross-clamp on the ascending aorta and a cardioplegia cannula in the root (over atlas.ext()).
CPG_R = "M428 352 C440 400 452 450 456 482 C402 484 352 524 330 602 C324 642 332 682 352 712"
CPG_L = "M428 352 C450 420 540 470 648 492 C672 582 676 722 628 872"
def clamp(ident="clamp"):
    s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    d = "M512 262 L372 256 L250 176 M512 276 L372 270 L236 196"
    return (f'<g id="{ident}"><path d="{d}" {s} stroke="#4E545B" stroke-width="15"/><path d="{d}" {s} stroke="#CBD0D5" stroke-width="8"/>'
            '<circle cx="236" cy="162" r="17" fill="none" stroke="#4E545B" stroke-width="8"/><circle cx="216" cy="198" r="17" fill="none" stroke="#4E545B" stroke-width="8"/></g>')
def cannula(ident="cann", kind="gold"):
    from atlas import tube
    return f'<g id="{ident}">' + tube("M110 236 C220 250 330 300 426 350", 13, kind, cap="round") + '</g>'
def cool(ident="cool", color="#7F92D6", o=.3):
    from atlas import VENT_X
    return f'<path id="{ident}" d="{VENT_X}" fill="{color}"/>'
def flows():
    return f'<path id="fr" d="{CPG_R}" fill="none" stroke="none"/><path id="fl" d="{CPG_L}" fill="none" stroke="none"/>'
def badge(ident, x, y, text, fill="#2F7D5B", w=None):
    w = w or 34 + 16 * len(text)
    return f'<g id="{ident}"><rect x="{x}" y="{y}" width="{w}" height="46" rx="23" fill="{fill}"/><text x="{x + w / 2}" y="{y + 32}" text-anchor="middle" style="fill:#FBF9F4;font-size:26px;font-weight:600">{text}</text></g>'

def af(x0, y, w, n, h=70, seed=3):
    """Atrial fibrillation: no P waves, a wavy baseline, narrow complexes at irregular intervals."""
    rnd = random.Random(seed); gaps = [rnd.uniform(.55, 1.6) for _ in range(n)]; k = w / sum(gaps); d = f"M{x0} {y}"
    for g in gaps:
        L = g * k - 14; m = max(2, int(L / 9))
        for i in range(m): d += f" q{L / m / 2:.1f} {(-1) ** i * h * .1:.0f} {L / m:.1f} 0"
        d += f" l3 {h * .12:.0f} l4 {-h * 1.1:.0f} l4 {h * 1.2:.0f} l3 {-h * .22:.0f}"
    return d

LIMA = "M700 110 C770 300 730 520 668 640"            # over atlas.ext(): left internal mammary artery to the LAD
SVG_RCA = "M420 340 C320 400 290 560 340 690"         # a vein graft from the ascending aorta to the distal right coronary artery
def plaque(ident, x, y, r=12):
    return f'<ellipse id="{ident}" cx="{x}" cy="{y}" rx="{r}" ry="{r}" fill="#F2D97E" stroke="#7A6520" stroke-width="3.5"/>'
def clock(cx, cy, r=96, label="", arc=120, ident="clock"):
    """A clock face with a hand (#<ident>h: rotate it about "cx cy") and a red arc (#<ident>a, draw it) of `arc` degrees from 12 o'clock."""
    a = math.radians(arc); x, y = cx + (r - 22) * math.sin(a), cy - (r - 22) * math.cos(a)
    o = f'<g id="{ident}"><circle cx="{cx}" cy="{cy}" r="{r}" fill="#FBF9F4" stroke="#4E545B" stroke-width="7"/>'
    o += "".join(f'<path d="M{cx + (r - 16) * math.sin(i * math.pi / 6):.0f} {cy - (r - 16) * math.cos(i * math.pi / 6):.0f} L{cx + (r - 4) * math.sin(i * math.pi / 6):.0f} {cy - (r - 4) * math.cos(i * math.pi / 6):.0f}" stroke="#4E545B" stroke-width="5"/>' for i in range(12))
    o += f'<path id="{ident}a" d="M{cx} {cy - r + 22} A{r - 22} {r - 22} 0 {1 if arc > 180 else 0} 1 {x:.1f} {y:.1f}" fill="none" stroke="#E8472A" stroke-width="14" stroke-linecap="round"/>'
    o += f'<g id="{ident}h"><path d="M{cx} {cy} L{cx} {cy - r + 26}" stroke="#25282D" stroke-width="8" stroke-linecap="round"/></g><circle cx="{cx}" cy="{cy}" r="10" fill="#25282D"/>'
    if label: o += f'<text class="s" x="{cx}" y="{cy + r + 36}" text-anchor="middle">{label}</text>'
    return o + '</g>'
def stabilizer(ident="stab"):
    s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    d = "M634 740 L634 652 C634 620 698 620 698 652 L698 740 M666 628 C740 580 860 548 960 530"
    return f'<g id="{ident}"><path d="{d}" {s} stroke="#4E545B" stroke-width="17"/><path d="{d}" {s} stroke="#CBD0D5" stroke-width="9"/></g>'

BRAIN = "M250 400 C240 280 340 190 500 190 C660 190 780 270 780 390 C780 460 740 510 680 520 C660 570 600 590 560 570 L548 640 L470 640 L478 552 C400 560 290 520 250 400 Z"
def brain_small(emboli=True):
    """A brain above atlas.ext() (use viewBox "-130 -210 1090 1140"); emboli: dots of class em inside it (#emb)."""
    from atlas import vol
    gy = "".join(f'<path d="{d}" fill="none" stroke="#A8935F" stroke-width="7" stroke-linecap="round" opacity=".7"/>' for d in ("M320 330 C360 290 400 330 440 290 C470 260 520 300 560 260", "M300 420 C350 390 380 440 430 400 C480 360 520 420 580 370 C620 340 680 380 720 340", "M380 500 C420 470 470 520 520 480 C570 440 620 500 680 450"))
    emb = "".join(f'<circle class="em" cx="{x}" cy="{y}" r="16" fill="#25282D"/>' for x, y in ((360, 360), (470, 300), (590, 330), (520, 430), (660, 420))) if emboli else ""
    return f'<g transform="translate(335 -290) scale(.5)">{vol(BRAIN, "tis", "br", lx=.35, ly=.25)}{gy}<g id="emb">{emb}</g></g>'

def staged(o1, o2):
    """Brain, carotid plaque (#cp), heart, coronary plaque (#lp), a mammary graft (#lima), gauges #gs (stroke) and #gm (infarction),
    order badges #b1 #b2, rings #pb (brain protected) and #ph (heart protected)."""
    from atlas import ext, tube, gauge, VENT_X
    D = 'fill="none" stroke="#2F7D5B" stroke-width="8" stroke-dasharray="10 12"'
    return (brain_small() + ext() + plaque("cp", 590, 96, 15) + plaque("lp", 664, 566, 12) + '<g id="lima">' + tube(LIMA, 12, "art", cap="round") + '</g>'
            + f'<ellipse id="pb" cx="592" cy="-90" rx="160" ry="120" {D}/><path id="ph" d="{VENT_X}" {D}/>'
            + gauge("gs", -112, 560, 96, 300, "#8E5C80", "stroke", .5) + gauge("gm", 4, 560, 96, 300, "#C97868", "infarction", .5)
            + badge("b1", 770, -160, "1 · " + o1, "#2D6CB0") + badge("b2", 770, -96, "2 · " + o2, "#2D6CB0"))
STAGED_TABLE = [("CEA, then CABG", "lowest", "highest"), ("CABG, then CEA", "highest", "lowest"), ("Synchronous", "in between", "in between")]

def ta_heart():
    """Tricuspid atresia on atlas.heart(): a muscular floor (#floor) where the tricuspid valve should be, a small right
    ventricle without an inlet (#rv), a ventricular septal defect (#vsd) and the way through the atrial septum, which lies
    behind the aortic root (#asd, dashed). Left atrium #lac, left ventricle #lv."""
    import atlas as A
    s = A.heart().replace(A.RVP, "M398 560 C396 610 410 668 436 700 C452 712 462 700 460 680 C456 640 456 580 460 530 C462 490 468 440 478 404 L456 400 C450 440 436 500 398 560 Z")
    s = s.replace(f'<path d="M290 496 L392 472 L400 508 L292 540 Z" fill="{A.BLUE}"/>', '')
    a = s.index('<g id="tv">'); b = s.index('</g>', a) + 4; s = s[:a] + s[b:]
    a = s.index('<path id="band"'); b = s.index('/>', a) + 2; s = s[:a] + s[b:]
    a = s.index('<path class="muscle-dark" d="M338 690'); b = s.index('</g>', a); s = s[:a] + s[b:]
    s += '<path id="floor" d="M262 522 C310 512 356 502 398 494" fill="none" stroke="#A9574A" stroke-width="16" stroke-linecap="round"/><path d="M262 522 C310 512 356 502 398 494" fill="none" stroke="#E7A193" stroke-width="9" stroke-linecap="round"/>'
    s += f'<path id="vsd" d="M452 556 C474 550 498 550 518 556 L514 606 C494 600 474 600 454 606 Z" fill="{A.MIX}"/>'
    s += '<path id="asd" d="M384 408 C440 386 520 376 584 380" fill="none" stroke="#6B4160" stroke-width="7" stroke-dasharray="4 13" stroke-linecap="round"/>'
    return s

MEMB = lambda d, i: f'<g id="{i}"><path d="{d}" fill="none" stroke="#8C7A46" stroke-width="11" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#EDE1C6" stroke-width="5" stroke-linecap="round"/></g>'
def cor_tri():
    """Subdivided left atrium (cor triatriatum) on atlas.heart(): #mem, a membrane across the left atrium with one opening at
    about (661, 411); #up, the upper chamber shaded as congested (show it); #way, the surgeon's way through the atrial septum."""
    import atlas as A
    s = A.heart()
    s += '<path id="up" d="M580 330 C636 300 730 308 758 360 C768 390 760 412 742 424 L574 396 C570 372 572 350 580 330 Z" fill="#E9A99C"/>'
    s += MEMB("M574 396 L646 408 M676 413 L742 424", "mem")
    s += '<path id="way" d="M330 420 C384 408 520 376 600 372" fill="none" stroke="#25282D" stroke-width="6" stroke-dasharray="4 13" stroke-linecap="round"/>'
    return s

def axes(x0, y0, x1, y1, xl, yl, ident="ax"):
    """Two axes meeting at (x0, y0), the y axis up to y1, the x axis out to x1, with their names."""
    return (f'<g id="{ident}"><path d="M{x0} {y1} L{x0} {y0} L{x1} {y0}" fill="none" stroke="#8F8A80" stroke-width="4" stroke-linecap="round"/>'
            f'<text class="s" x="{(x0 + x1) / 2}" y="{y0 + 44}" text-anchor="middle">{xl}</text>'
            f'<text class="s" x="{x0 - 22}" y="{(y0 + y1) / 2}" text-anchor="middle" transform="rotate(-90 {x0 - 22} {(y0 + y1) / 2})">{yl}</text></g>')
def torsade(x0, y, w, n, h=110):
    """Torsade de pointes: fast, wide complexes whose height swells and shrinks and whose polarity turns over."""
    a = w / n / 2; d = f"M{x0} {y}"
    for i in range(n):
        amp = h * math.sin(math.pi * (i + .5) / (n / 2)); d += f" q{a / 2:.1f} {-amp * 2:.0f} {a:.1f} 0 q{a / 2:.1f} {amp * 1.2:.0f} {a:.1f} 0"
    return d
def vf(x0, y, w, n, h=40, seed=5):
    """Ventricular fibrillation: a chaotic baseline."""
    rnd = random.Random(seed); a = w / n; d = f"M{x0} {y}"
    for _ in range(n): d += f" q{a / 2:.1f} {rnd.uniform(-h, h) * 2:.0f} {a:.1f} {rnd.uniform(-6, 6):.0f}"
    return d
