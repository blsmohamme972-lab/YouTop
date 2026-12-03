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
