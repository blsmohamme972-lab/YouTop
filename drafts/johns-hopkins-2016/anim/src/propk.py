"""propk: props and charts for films about a decision, a drug, a number or a trial, and two views of the chest (plate look).
Every function returns svg text (no <svg> element). Ids are given by the caller, so a film can move every part."""
import math
from atlas import *
from atlas import _id

INK, SOFT, PAPER, LINE, TRACK = "#25282D", "#6F6A60", "#FBF9F4", "#8F8A80", "#E7E1D4"
GOOD, BAD, AMB, SKY, GREY = "#2E7D66", "#D63C20", "#A9690A", "#5563B8", "#4E545B"
COL = {"good": GOOD, "bad": BAD, "amb": AMB, "sky": SKY, "ink": GREY, "art": PAL["art"][1], "ven": PAL["ven"][1], "gold": PAL["gold"][1]}


def txt(x, y, s, cls="", anchor="middle", ident="", style=""):
    """One line of text at (x, y). cls: "" (34), "s" (28), "big" (44), plus a tone: hl good bad sky."""
    i = f' id="{ident}"' if ident else ""; c = f' class="{cls}"' if cls else ""; st = f' style="{style}"' if style else ""
    return f'<text{i}{c} x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}"{st}>{s}</text>'


# ---------------------------------------------------------------- charts
BARS = {}
def bars(ident, x, y, w, rows, h=50, gap=118, vmax=None):
    """Horizontal bars for comparing numbers, one under the other from (x, y) down; w is the length of the longest bar.
    rows: (name, value, colour key or colour, text shown at the bar's end). Leave 150 units free right of x + w for that text.
    Row i: #<ident><i> (its name and track). The bar #<ident><i>b starts empty: grow(ident, i, cue) fills it and shows its
    value #<ident><i>v."""
    vmax = vmax or max(r[1] for r in rows); out = []; BARS[ident] = []
    for i, r in enumerate(rows):
        name, v, col, shown = (list(r) + [None] * 4)[:4]
        col = COL.get(col, col or GREY); yy = y + i * gap; bw = max(8, w * v / vmax); BARS[ident].append(bw)
        out.append(f'<g id="{ident}{i}">' + txt(x, yy - 16, name, anchor="start")
                   + f'<rect x="{x}" y="{yy}" width="{w}" height="{h}" rx="{h / 2}" fill="{TRACK}"/></g>'
                   + f'<rect id="{ident}{i}b" x="{x}" y="{yy}" width="0.1" height="{h}" rx="{h / 2}" fill="{col}"/>'
                   + txt(x + bw + 16, yy + h / 2 + 12, shown if shown is not None else f"{v:g}", ident=f"{ident}{i}v", anchor="start"))
    return "".join(out)

def grow(ident, i, cue=None, dur=1.1, **kw):
    """The steps that fill bar i of bars(ident, ...) and show its value."""
    from sb import to, show
    return [to(f"#{ident}{i}b", cue, attr={"width": round(BARS[ident][i])}, dur=dur, **kw), show(f"#{ident}{i}v", at=dur * .7)]


def platelets(ident, x, y, n=10, gap=82, r=27, cols=None):
    """A row (or rows of `cols`) of platelets, all blocked by a drug (grey, struck through), the first at (x, y). Platelet i is
    #<ident><i>; its fresh replacement #<ident><i>n lies over it and appears with renew(ident, [i, ...], cue)."""
    o = ""; cols = cols or n; go = PAL["gold"]
    for i in range(n):
        cx, cy = x + (i % cols) * gap, y + (i // cols) * gap
        o += (f'<g id="{ident}{i}"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .72:.0f}" fill="#CFCAC0" stroke="#8F8A80" stroke-width="3"/>'
              f'<path d="M{cx - r * .5:.0f} {cy + r * .4:.0f} L{cx + r * .5:.0f} {cy - r * .4:.0f}" stroke="#6A665E" stroke-width="4" stroke-linecap="round"/></g>'
              f'<g id="{ident}{i}n" opacity="0"><ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * .72:.0f}" fill="{go[0]}" stroke="{go[3]}" stroke-width="3"/>'
              f'<ellipse cx="{cx - r * .3:.0f}" cy="{cy - r * .22:.0f}" rx="{r * .3:.0f}" ry="{r * .15:.0f}" fill="#FFF8E0"/></g>')
    return o

def renew(ident, ks, cue=None, gap=.3, at=0, note=None):
    """The steps that replace the platelets numbered ks by fresh ones, one after the other."""
    from sb import show
    out = [show(f"#{ident}{k}n", cue, at=at + j * gap, pop=True) for j, k in enumerate(ks)]
    if note and out: out[0]["note"] = note
    return out

def scale(ident, x, y, w, zones, ticks, h=30, start=0.0):
    """A scale from (x, y) to (x + w, y) in coloured zones, with a marker. zones: (from, to, colour key, text under it), fractions 0..1;
    ticks: (fraction, text above). The marker #<ident>-m (a ring) starts at the fraction `start`: move it with to("#<ident>-m", x=fraction * w)."""
    o = f'<g id="{ident}">'
    for a, b, col, t in zones:
        o += f'<rect x="{x + a * w:.0f}" y="{y - h / 2:.0f}" width="{(b - a) * w:.0f}" height="{h}" fill="{COL.get(col, col)}"/>' + (txt(x + (a + b) / 2 * w, y + h / 2 + 46, t) if t else "")
    for f, t in ticks:
        o += f'<path d="M{x + f * w:.0f} {y - h / 2 - 10:.0f} L{x + f * w:.0f} {y + h / 2 + 10:.0f}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x + f * w, y - h / 2 - 24, t)
    return o + f'</g><g id="{ident}-m"' + (f' transform="translate({start * w:.0f} 0)"' if start else "") + f'><circle cx="{x}" cy="{y}" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="8"/></g>'


def timeline(ident, x, y, w, ticks, sw=8):
    """A time line from (x, y) to (x + w, y). ticks: (fraction 0..1, text above, small text below); either text may be "".
    Ids: #<ident> (the line and every tick) #<ident>-t<i> (one tick with its texts) #<ident>-m (a ring that marks "now", drawn
    at the start: move it with to("#<ident>-m", x=fraction * w))."""
    o = f'<g id="{ident}"><path d="M{x} {y} L{x + w} {y}" stroke="{GREY}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
    for i, t in enumerate(ticks):
        f, up, dn = (list(t) + ["", ""])[:3]; tx = x + f * w
        o += f'<g id="{ident}-t{i}"><path d="M{tx:.0f} {y - 18} L{tx:.0f} {y + 18}" stroke="{GREY}" stroke-width="6" stroke-linecap="round"/>'
        if up: o += txt(tx, y - 36, up)
        if dn: o += txt(tx, y + 62, dn)
        o += '</g>'
    return o + f'</g><g id="{ident}-m"><circle cx="{x}" cy="{y}" r="20" fill="{PAPER}" stroke="{BAD}" stroke-width="8"/></g>'

def span(ident, x0, x1, y, col="sky", text="", sw=30, cls="", tx=None):
    """A band from x0 to x1 at height y (a drug being taken, a time of risk). #<ident> is one path: drw("#<ident>") lays it
    from left to right. Its text #<ident>-x stands above its start."""
    c = COL.get(col, col)
    o = f'<path id="{ident}" d="M{x0} {y} L{x1} {y}" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'
    return o + (txt(x0 - sw / 2 + 2 if tx is None else tx, y - sw / 2 - 14, text, cls=cls, anchor="start", ident=f"{ident}-x") if text else "")


def pill(ident, x, y, kind="cap", a="art", b="neu", s=1.0, rot=-28):
    """A capsule (kind="cap": its two halves in the palette kinds a and b) or a tablet (kind="tab", kind a) centred on (x, y).
    Move #<ident> with absolute x and y; shrink it with to("#<ident> .pl", scale=.6, transformOrigin="50% 50%")."""
    if kind == "tab":
        body = vol(ring(0, 0, 36), a, sw=3) + f'<path d="M-24 -9 L24 9" stroke="{PAL[a][3]}" stroke-width="3" stroke-linecap="round" opacity=".55"/>'
    else:
        body = vol("M0 -25 L-36 -25 C-70 -25 -70 25 -36 25 L0 25 Z", a, sw=3) + vol("M0 -25 L36 -25 C70 -25 70 25 36 25 L0 25 Z", b, sw=3)
    return f'<g id="{ident}" transform="translate({x} {y})"><g class="pl"><g transform="rotate({rot}) scale({s})">{body}</g></g></g>'


BAGS = {}
def bag(ident, x, y, w=150, h=200, col=None, frac=0.92, label=""):
    """A blood bag with its top left corner at (x, y): #<ident> (all) and #<ident>f (what is in it: a rect; set its level with
    to("#<ident>f", attr=bag_set(ident, fraction)))."""
    col = col or PAL["art"][2]; c = _id(); BAGS[ident] = (y, h); iy = y + 8 + (h - 16) * (1 - frac)
    o = f'<g id="{ident}"><defs><clipPath id="{c}"><rect x="{x + 8}" y="{y + 8}" width="{w - 16}" height="{h - 16}" rx="18"/></clipPath></defs>'
    o += f'<path d="M{x + w / 2 - 16} {y} L{x + w / 2 - 16} {y - 30} L{x + w / 2 + 16} {y - 30} L{x + w / 2 + 16} {y}" fill="{PAPER}" stroke="{LINE}" stroke-width="3"/><circle cx="{x + w / 2}" cy="{y - 16}" r="6" fill="none" stroke="{LINE}" stroke-width="3"/>'
    o += f'<path d="M{x + w / 2} {y + h} C{x + w / 2} {y + h + 40} {x + w / 2 + 18} {y + h + 46} {x + w / 2 + 18} {y + h + 84}" fill="none" stroke="{LINE}" stroke-width="7" stroke-linecap="round"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24" fill="{PAPER}" stroke="{LINE}" stroke-width="4"/>'
    o += f'<g clip-path="url(#{c})"><rect id="{ident}f" x="{x + 8}" y="{iy:.0f}" width="{w - 16}" height="{(h - 16) * frac:.0f}" fill="{col}"/></g>'
    o += f'<rect x="{x + w * .2}" y="{y + h * .3}" width="{w * .6}" height="{h * .26}" rx="6" fill="{PAPER}" opacity=".92"/>'
    if label: o += txt(x + w / 2, y + h * .3 + h * .26 / 2 + 12, label)
    return o + '</g>'

def bag_set(ident, frac):
    y, h = BAGS[ident]
    return {"y": round(y + 8 + (h - 16) * (1 - frac)), "height": round((h - 16) * frac)}



def stab(ident, x, y, ang=80):
    """A tissue stabiliser for off-pump surgery: two feet that lie either side of an artery at (x, y) running in the direction
    ang (degrees), and its arm. #<ident>."""
    s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    d = "M-52 -25 L46 -25 C78 -25 78 25 46 25 L-52 25 M70 0 C130 -10 200 -70 300 -84"
    return f'<g id="{ident}"><g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f})"><path d="{d}" {s} stroke="#4E545B" stroke-width="17"/><path d="{d}" {s} stroke="#CBD0D5" stroke-width="9"/></g></g>'

# ---------------------------------------------------------------- the chest cut across (as on a CT slice)
def chest_axial(lima=True, adh=False):
    """The chest cut across at the level of the ventricles, laid out as a CT slice: FRONT IS UP, THE PATIENT'S LEFT IS ON THE
    PICTURE'S RIGHT. viewBox "40 0 920 780". Ids: #cx-skin #cx-wall #cx-st (sternum) #cx-lungr #cx-lungl #cx-heart #cx-rv #cx-lv
    (cavities; the right ventricle lies just behind the sternum) #cx-ra #cx-la #cx-dao (descending aorta) #cx-sp (spine)
    #cx-lima (a patent mammary graft, cut across, just behind the sternum on the left) #cx-rima (the right mammary artery in
    its bed) #cx-adh (adhesions between sternum and heart, for a redo). #saw: a saw blade above the sternum (move it with y;
    the back table of the sternum is 62 units below its tip). #f-saw: an invisible path from the skin to the back table."""
    o = vol("M500 40 C770 40 940 190 940 400 C940 620 770 740 500 740 C230 740 60 620 60 400 C60 190 230 40 500 40 Z", "fat", "cx-skin", sw=3)
    o += vol("M500 84 C738 84 896 214 896 400 C896 596 746 700 500 700 C254 700 104 596 104 400 C104 214 262 84 500 84 Z", "mus", "cx-wall", sw=3)
    o += f'<path d="M500 136 C700 136 850 240 850 400 C850 560 720 656 500 656 C280 656 150 560 150 400 C150 240 300 136 500 136 Z" fill="#F4EDE4" stroke="{PAL["mus"][3]}" stroke-width="2.5"/>'
    o += vol("M440 150 C300 150 168 250 164 400 C160 540 262 640 392 642 C424 642 432 606 414 560 C388 500 356 466 356 400 C356 330 400 284 436 236 C456 206 462 168 440 150 Z", "lung", "cx-lungr", sw=3)
    o += vol("M590 158 C706 150 832 250 836 400 C840 540 738 640 618 642 C592 642 584 622 604 600 C668 572 724 512 724 428 C724 344 668 290 610 256 C578 236 566 178 590 158 Z", "lung", "cx-lungl", sw=3)
    o += vol(ring(500, 598, 52), "bone", "cx-sp", sw=3) + vol("M466 640 C448 676 474 712 500 712 C526 712 552 676 534 640 C516 654 484 654 466 640 Z", "bone", sw=3)
    o += vol(ring(594, 566, 31), "art", "cx-dao", sw=3)
    o += vol("M438 236 C478 176 606 186 664 262 C722 338 720 444 660 500 C598 552 480 544 430 478 C392 424 396 300 438 236 Z", "mus", "cx-heart", sw=3.5)
    o += f'<path id="cx-rv" d="M458 250 C500 204 590 212 640 270 C604 286 548 292 500 322 C470 340 452 330 448 300 C446 282 450 264 458 250 Z" fill="{BLUE}" stroke="{PAL["ven"][3]}" stroke-width="2.5"/>'
    o += f'<path id="cx-lv" d="M560 336 C606 312 672 344 680 400 C686 448 650 486 606 486 C562 486 532 452 534 408 C535 376 542 348 560 336 Z" fill="{RED}" stroke="{PAL["art"][3]}" stroke-width="2.5"/>'
    o += f'<path id="cx-ra" d="M428 356 C452 340 492 352 500 392 C506 432 482 462 452 458 C424 452 412 384 428 356 Z" fill="{BLUE}" stroke="{PAL["ven"][3]}" stroke-width="2.5"/>'
    o += f'<path id="cx-la" d="M486 486 C520 470 584 490 600 512 C580 536 508 540 478 520 C468 508 472 494 486 486 Z" fill="{RED}" stroke="{PAL["art"][3]}" stroke-width="2.5"/>'
    o += vol("M436 98 C470 86 530 86 564 98 C574 112 570 128 556 134 C522 144 478 144 444 134 C430 128 426 112 436 98 Z", "bone", "cx-st", sw=3)
    o += f'<g id="cx-rima">{vol(ring(404, 132, 8), "art", sw=2.5)}</g>'
    if adh: o += f'<g id="cx-adh">' + "".join(f'<path d="M{x} 140 C{x + 4} 160 {x - 6} 190 {x + 2} {y}" fill="none" stroke="{SOFT}" stroke-width="2.5" stroke-linecap="round" opacity=".7"/>' for x, y in ((470, 232), (490, 216), (512, 212), (534, 214), (554, 224))) + '</g>'
    if lima: o += f'<g id="cx-lima">{vol(ring(556, 160, 11), "art", sw=3)}</g>'
    o += f'<g id="saw"><path d="M492 -40 L508 -40 L508 26 L500 36 L492 26 Z" fill="#CBD0D5" stroke="#4E545B" stroke-width="3" stroke-linejoin="round"/><path d="M492 -40 L508 -40 L508 -64 L492 -64 Z" fill="#4E545B"/></g>'
    return o + '<path id="f-saw" d="M500 36 L500 98" fill="none" stroke="none"/>'


# ---------------------------------------------------------------- the front wall of the chest and its mammary arteries
SW_Y = (168, 238, 308, 378, 448, 514)          # the six spaces between the cartilages
def sternum_wall():
    """The sternum with the costal cartilages and both internal mammary arteries, seen as if the wall were glass.
    viewBox "110 40 780 700". Each side s ("a" on the picture's left, "b" on its right) has: #sw-ima<s> (the artery) #sw-ped<s>
    (the strip of fascia, muscle and veins taken with it in a pedicled harvest) #sw-sb<s> (its branches to the sternum) #sw-ic<s>
    (the branches along the ribs) #sw-loop<s> (the same branches drawn as arcades that still join rib and sternum once the
    trunk is gone: hidden at first) #sw-pale<s> (a grey-blue wash over that half of the sternum, a bone without blood: hidden at first).
    Flow paths, one for each space i (0 to 5): #f-sw<s><i> from the rib side along the arcade into the sternum. #sw-st: the bone."""
    o = ""
    for sgn, s in ((-1, "a"), (1, "b")):
        for i, y in enumerate((126, 200, 272, 342, 412, 480, 544)):
            x0 = 500 + sgn * (58 if i else 70)
            o += tube(f"M{x0} {y} C{x0 + sgn * 80} {y + 6} {x0 + sgn * 170} {y + 26} {x0 + sgn * 270} {y + 64}", 30, "neu")
    ST = ("M430 92 C460 78 540 78 570 92 L584 168 C560 190 440 190 416 168 Z", "M442 196 C470 186 530 186 558 196 L570 556 C556 598 444 598 430 556 Z", "M478 604 C490 598 510 598 522 604 L512 690 C504 702 496 702 488 690 Z")
    c = _id(); o += f'<defs><clipPath id="{c}">' + "".join(f'<path d="{d}"/>' for d in ST) + '</clipPath></defs>'
    o += '<g id="sw-st">' + "".join(vol(d, "bone", sw=3.5) for d in ST) + '</g>'
    for sgn, s in ((-1, "a"), (1, "b")):
        X = 500 + sgn * 128; E = 500 + sgn * 62
        o += f'<g clip-path="url(#{c})"><rect id="sw-pale{s}" x="{min(500, 500 + sgn * 90)}" y="70" width="90" height="640" fill="#5F6B8C" opacity=".5"/></g>'
        o += f'<path id="sw-ped{s}" d="M{X} 70 L{X} 640" fill="none" stroke="#E9B9A8" stroke-width="58" stroke-linecap="round" opacity=".75"/>'
        o += f'<g id="sw-ic{s}">' + "".join(artery(f"M{X} {y} C{X + sgn * 50} {y + 4} {X + sgn * 120} {y + 22} {X + sgn * 200} {y + 52}", 6) for y in SW_Y) + '</g>'
        o += f'<g id="sw-sb{s}">' + "".join(artery(f"M{X} {y} C{X - sgn * 22} {y - 8} {X - sgn * 44} {y + 6} {E - sgn * 20} {y}", 6) for y in SW_Y) + '</g>'
        loops = [f"M{X + sgn * 200} {y + 52} C{X + sgn * 120} {y + 22} {X + sgn * 50} {y + 4} {X} {y} C{X - sgn * 22} {y - 8} {X - sgn * 44} {y + 6} {E - sgn * 20} {y}" for y in SW_Y]
        o += f'<g id="sw-loop{s}">' + "".join(artery(d, 6) for d in loops) + '</g>'
        o += "".join(f'<path id="f-sw{s}{i}" d="{d}" fill="none" stroke="none"/>' for i, d in enumerate(loops))
        o += f'<g id="sw-ima{s}">' + tube(f"M{X} 62 C{X + sgn * 6} 240 {X - sgn * 4} 460 {X} 648", 15, "art") + '</g>'
    return o


SHEET = [
    ("bars + timeline + pills + bag", lambda: bars("b", 80, 110, 520, [("On pump", 62, "bad", "62%"), ("Off pump", 48, "good", "48%")]).replace('width="0.1"', 'width="300"')
     + timeline("tl", 80, 470, 800, [(0, "7 days", ""), (.29, "5 days", "stop"), (1, "CABG", "day 0")]) + span("sp", 80, 312, 560, "sky", "clopidogrel")
     + pill("p1", 720, 150) + pill("p2", 860, 150, "tab", "neu") + bag("bg", 700, 560, frac=.6, label="RBC"), "0 0 1000 900"),
    ("chest_axial(adh=True)", lambda: chest_axial(adh=True), "40 -80 920 860"),
    ("sternum_wall()", lambda: sternum_wall(), "110 40 780 700"),
]


def cx_aneurysm(on=True):
    """Laid over chest_axial(): the slice a little higher, where a large aneurysm of the ascending aorta lies against the back of the sternum:
    #cx-an (the fat of the mediastinum over the heart, the pulmonary trunk #cx-pa, the vena cava #cx-svc and the aneurysm #cx-aa, cut across).
    Hidden: #cx-bleed (blood welling up through the saw cut). Flow: #f-cx-bleed (out of the aneurysm, up through the cut, over the skin)."""
    o = f'<g id="cx-an" opacity="{1 if on else 0}"><path d="M438 236 C478 176 606 186 664 262 C722 338 720 444 660 500 C598 552 480 544 430 478 C392 424 396 300 438 236 Z" fill="{PAL["fat"][0]}" stroke="{PAL["fat"][3]}" stroke-width="3"/>'
    o += vol("M572 340 C610 316 664 330 680 372 C704 392 716 428 702 456 C680 446 656 430 636 430 C600 448 556 438 540 410 C536 380 548 354 572 340 Z", "ven", "cx-pa", sw=3) + vol(ring(404, 336, 26), "ven", "cx-svc", sw=3)
    o += vol(ring(492, 250, 108), "art", "cx-aa", sw=4) + f'<circle cx="492" cy="250" r="90" fill="{RED}" stroke="{PAL["art"][3]}" stroke-width="2.5"/></g>'
    o += (f'<g id="cx-bleed" opacity="0"><path d="M496 160 C492 120 500 96 498 60 C496 40 504 20 500 -6" fill="none" stroke="{PAL["art"][1]}" stroke-width="16" stroke-linecap="round"/>'
          f'<path d="M486 46 C452 34 420 42 396 62 M514 46 C548 32 584 42 606 64" fill="none" stroke="{PAL["art"][1]}" stroke-width="11" stroke-linecap="round"/></g>')
    return o + '<path id="f-cx-bleed" d="M494 236 C492 180 498 120 498 60 C498 30 500 0 500 -50" fill="none" stroke="none"/>'
SHEET += [("chest_axial + cx_aneurysm, bleeding", lambda: chest_axial(adh=True) + cx_aneurysm().replace('id="cx-bleed" opacity="0"', 'id="cx-bleed"'), "40 -80 920 860")]
