"""Careful anatomy for the plate look: two-tone (cel) shading, own-colour outlines, hatched cut faces,
one soft contact shadow. Every drawing is built from named parts, so a lesson can move, dye or hide them."""
_k = [0]
def _id():
    _k[0] += 1
    return f"k{_k[0]}"

DEFS = '<defs><filter id="soft" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="16"/></filter></defs>'
TUBE = {"art": ("#D9584A", "#9C3327"), "ven": ("#7F92D6", "#46539A"), "neu": ("#DDD8CF", "#8F8A80"), "mus": ("#E7A193", "#A9574A"), "gold": ("#E6B94F", "#9A7420")}

def ground(cx, cy, rx, ry=26):
    """The one soft contact shadow under the object."""
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="#25282D" opacity=".16" filter="url(#soft)"/>'

def cel(d, cls, ident="", dx=-9, dy=-11, hatch=False, style=""):
    """A closed shape: flat colour, own-colour outline, and a darker rim on the lower right."""
    m = _id(); i = f' id="{ident}"' if ident else ""; st = f' style="{style}"' if style else ""
    out = f'<g{i}><path class="{cls}"{st} d="{d}"/>'
    if hatch: out += f'<path d="{d}" fill="url(#hatch)" stroke="none" opacity=".55"/>'
    return out + (f'<mask id="{m}"><path d="{d}" fill="#fff"/><path d="{d}" fill="#000" transform="translate({dx} {dy})"/></mask>'
                  f'<path class="shade" d="{d}" mask="url(#{m})"/></g>')

def tube(d, w, kind="art", ident="", cap="butt", dx=-5, dy=-6):
    """A vessel: darker outline, flat body, a shaded side."""
    c, o = TUBE[kind]; m = _id(); i = f' id="{ident}"' if ident else ""
    s = f'fill="none" stroke-linecap="{cap}" stroke-linejoin="round"'
    return (f'<g{i}><path d="{d}" {s} stroke="{o}" stroke-width="{w + 7}"/><path class="body" d="{d}" {s} stroke="{c}" stroke-width="{w}"/>'
            f'<mask id="{m}" maskUnits="userSpaceOnUse" x="-200" y="-200" width="1500" height="1600"><path d="{d}" {s} stroke="#fff" stroke-width="{w}"/><path d="{d}" {s} stroke="#000" stroke-width="{w}" transform="translate({dx} {dy})"/></mask>'
            f'<path d="{d}" {s} stroke="rgba(60,25,40,.22)" stroke-width="{w}" mask="url(#{m})"/></g>')

RED, BLUE = "#F7DAD3", "#DDE2F4"          # blood seen in a cut chamber: oxygenated, deoxygenated

LEAF = 'class="tissue" style="stroke-width:2.5"'

VENT = "M246 520 C226 600 268 748 420 872 C470 912 540 916 584 880 C700 792 780 660 764 520 C758 468 730 440 696 432 L572 440 L548 396 C520 372 470 366 440 378 L402 470 Z"
VENT_DIL = "M240 520 C186 610 232 770 420 884 C470 918 540 916 584 880 C700 792 780 660 764 520 C758 468 730 440 696 432 L572 440 L548 396 C520 372 470 366 440 378 L402 470 Z"
LVP = "M688 462 C716 540 706 650 654 740 C624 798 584 846 552 858 C522 800 508 700 510 610 C511 550 520 500 540 462 Z"
RVP = "M288 532 C280 628 330 752 446 848 C470 858 478 832 470 792 C456 700 452 610 458 530 C462 478 474 432 492 404 L446 398 C434 436 414 472 392 506 Z"
RV_TOF = "M288 532 C294 624 352 730 446 816 C466 826 474 808 468 780 C456 700 452 610 458 530 C460 480 466 436 478 404 L456 400 C450 440 428 478 392 506 Z"
RV_DIL = "M276 532 C232 630 290 768 446 858 C470 866 478 836 470 796 C456 700 452 610 458 530 C462 478 474 432 492 404 L446 398 C434 436 414 472 392 506 Z"
MIX = "#E6DCEC"
STITCH = 'fill="none" stroke="#25282D" stroke-width="3" stroke-dasharray="3 8"'
PATCH = 'fill="#FBF9F4" stroke="#6F6A60" stroke-width="3"'

def heart(kind=None):
    """The heart cut in the frontal plane, seen from the front. viewBox about "100 40 820 920".
    Ids: #svc #ivc #ao (arch and ascending aorta) #root #rpa #lpa #pa (trunk) #pvs #la #ra #vent (cut walls)
    #rv #lv (cavities) #tv #mv (leaflets) #pm (papillary muscles and chords) #band.
    kind="tof": tetralogy of Fallot (#vsd, a narrow outflow and trunk, a thick right ventricle, the aorta over the septum).
    kind="repaired": the same after repair (#vpatch on the defect, #opatch across the pulmonary annulus, no pulmonary valve)."""
    tof = kind == "tof"; rep = kind == "repaired"
    vent, lv, rv = VENT, LVP, (RV_TOF if tof else RVP)
    la = "M566 318 C628 280 744 292 776 356 C796 408 764 440 700 442 L588 450 C560 420 548 366 566 318 Z"
    ra = "M236 292 C176 322 150 424 170 500 C180 540 222 532 262 524 L398 496 C412 430 396 350 352 306 C322 282 266 278 236 292 Z"
    o = DEFS + ground(470, 922, 290)
    o += tube("M186 264 C300 248 430 252 566 268", 46, "ven", "rpa")
    o += tube("M742 396 C750 300 722 190 612 160 C520 136 438 196 432 296 C430 350 476 410 552 456", 72, "art", "ao")
    o += tube("M520 150 L512 84 M590 140 L592 74 M654 168 L674 104", 26, "art", "neck")
    o += tube("M282 92 L282 320", 60, "ven", "svc") + tube("M222 700 L222 500", 56, "ven", "ivc")
    o += tube("M560 268 C640 262 720 254 796 244", 46, "ven", "lpa")
    o += tube("M770 344 L852 326 M776 404 L854 412", 30, "art", "pvs")
    o += cel(la, "wall", "la") + f'<path d="M580 330 C636 300 730 308 758 360 C772 400 750 424 700 426 L598 432 C576 410 568 368 580 330 Z" id="lac" fill="{RED}"/>'
    o += cel(ra, "wall", "ra") + f'<path d="M244 308 C194 336 170 424 186 492 C194 520 224 514 258 508 L384 482 C394 426 380 358 342 320 C316 300 270 296 244 308 Z" id="rac" fill="{BLUE}"/>'
    o += cel(vent, "muscle", "vent", hatch=True)
    o += tube("M560 500 C544 462 524 430 506 406" if (tof or rep) else "M578 488 C556 456 530 430 506 406", 56, "art", "root")
    o += f'<path id="lv" d="{lv}" fill="{RED}" stroke="#A9574A" stroke-width="2.5"/><path id="rv" d="{rv}" fill="{BLUE}" stroke="#A9574A" stroke-width="2.5"/>'
    o += f'<path d="M602 418 L684 416 L686 468 L600 468 Z" fill="{RED}"/><path d="M290 496 L392 472 L400 508 L292 540 Z" fill="{BLUE}"/>'
    if tof or rep:
        o += f'<path id="vsd" d="M459 500 C480 492 512 490 541 496 L524 560 C500 556 478 556 457 562 Z" fill="{MIX if tof else RED}"/>'
        o += '<path d="M522 500 C528 479 545 479 548 498 C553 479 570 479 576 500" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    else:
        o += '<path d="M543 462 C549 441 566 441 569 460 C574 441 591 441 597 462" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    o += '<circle cx="566" cy="270" r="31" fill="#7F92D6" stroke="#46539A" stroke-width="3.5"/>' + tube("M468 404 C480 350 516 308 566 270", 30 if tof else 62, "ven", "pa")
    o += '<path d="M520 262 L622 262" stroke="#7F92D6" stroke-width="38" fill="none"/>'
    if tof: o += '<path d="M456 400 C460 412 466 412 468 401 C471 412 477 412 480 402" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    elif not rep: o += '<path d="M441 398 C448 420 466 422 470 400 C476 422 494 420 500 402" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    o += ('<g id="pm"><path class="muscle-dark" d="M690 668 C672 650 650 632 640 612 C640 660 644 706 656 744 Z"/><path class="muscle-dark" d="M618 806 C610 776 600 744 594 716 C584 750 578 800 578 842 Z"/>'
          '<path class="chord" fill="none" d="M640 614 L666 532 M640 614 L634 550 M594 718 L632 552 M594 718 L662 534"/>'
          '<path class="muscle-dark" d="M338 690 C352 670 362 650 366 630 C374 660 372 700 356 730 Z"/><path class="chord" fill="none" d="M366 632 L310 586 M366 632 L362 574"/></g>')
    o += '<path id="band" d="M462 700 C436 716 398 720 362 712" fill="none" stroke="#CF8274" stroke-width="9" stroke-linecap="round"/>'
    o += f'<g id="mv"><path id="mva" {LEAF} d="M592 448 C600 490 612 524 634 552 C628 520 618 486 608 448 Z"/><path id="mvp" {LEAF} d="M694 448 C690 490 680 514 664 534 C676 506 682 480 680 448 Z"/></g>'
    o += f'<g id="tv"><path {LEAF} d="M394 500 C392 532 380 554 362 574 C372 548 378 528 380 502 Z"/><path {LEAF} d="M284 528 C288 552 296 570 310 588 C304 566 298 548 298 524 Z"/></g>'
    if rep:
        o += f'<g id="vpatch"><path {PATCH} d="M452 566 C448 540 450 514 458 492 L470 494 C464 516 462 540 466 564 Z"/><path {STITCH} d="M460 496 C454 520 454 542 458 562"/></g>'
        o += f'<g id="opatch"><path {PATCH} d="M440 452 C448 404 478 352 520 314 C534 326 526 346 510 364 C490 390 474 424 468 456 Z"/><path {STITCH} d="M448 446 C458 404 484 358 520 324"/></g>'
    return o

import math
def ring(cx, cy, r, rt=None):
    """A circle of four curves whose top point can sit at another radius (rt): every ring morphs into every other."""
    rt = r if rt is None else rt; k = 0.5523
    f = lambda *v: " ".join(f"{x:.0f}" for x in v)
    return (f"M{f(cx + r, cy)} C{f(cx + r, cy - k * r, cx + k * r, cy - rt, cx, cy - rt)} C{f(cx - k * r, cy - rt, cx - r, cy - k * r, cx - r, cy)}"
            f" C{f(cx - r, cy + k * r, cx - k * r, cy + r, cx, cy + r)} C{f(cx + k * r, cy + r, cx + r, cy + k * r, cx + r, cy)} Z")

SAX = (500, 450)
def short_axis(r=168, pm=True, rv=True):
    """The ventricles cut across at the papillary muscles, seen from the apex. viewBox about "80 150 720 600".
    Ids: #rvw (right ventricular wall) #rvc #lvw (cut wall of the left ventricle, radius 250) #cav (cavity: morph it with ring(*SAX, r))
    #pm1 #pm2 (papillary muscles; move them with the wall)."""
    cx, cy = SAX
    rvw = "M392 224 C250 190 110 300 108 450 C106 600 250 712 392 676 C330 610 300 530 300 450 C300 370 330 290 392 224 Z"
    rvc = "M356 250 C250 240 140 330 138 450 C136 570 250 662 356 650 C300 590 274 520 274 450 C274 380 300 310 356 250 Z"
    o = DEFS + ground(470, 730, 330, 24)
    if rv: o += cel(rvw, "muscle", "rvw", hatch=True) + f'<path id="rvc" d="{rvc}" fill="{BLUE}" stroke="#A9574A" stroke-width="2.5"/>'
    o += cel(ring(cx, cy, 250), "muscle", "lvw", hatch=True)
    o += f'<path id="cav" d="{ring(cx, cy, r)}" fill="{RED}" stroke="#A9574A" stroke-width="2.5"/>'
    if pm:
        for i, a in (("pm1", 232), ("pm2", 318)):
            x, y = cx + (r - 6) * math.cos(math.radians(a)), cy - (r - 6) * math.sin(math.radians(a))
            o += f'<g id="{i}"><circle class="muscle-dark" cx="{x:.0f}" cy="{y:.0f}" r="38"/></g>'
    return o

import re
def inset(body, box, at, scale, frame=True):
    """Shows the part `box` (x, y, w, h) of a drawing at `at` (x, y), enlarged. Returns the svg and a function that
    takes a point of the drawing to its place on the page (for flows and labels drawn outside it)."""
    x, y, w, h = box; X, Y = at; k = _id()
    T = lambda px, py: (X + (px - x) * scale, Y + (py - y) * scale)
    g = (f'<clipPath id="{k}"><rect x="{X}" y="{Y}" width="{w * scale:.0f}" height="{h * scale:.0f}" rx="20"/></clipPath>'
         f'<g clip-path="url(#{k})"><g transform="translate({X - x * scale:.1f} {Y - y * scale:.1f}) scale({scale})">{body}</g></g>')
    if frame: g += f'<rect x="{X}" y="{Y}" width="{w * scale:.0f}" height="{h * scale:.0f}" rx="20" fill="none" stroke="rgba(37,40,45,.28)" stroke-width="2.5"/>'
    return g, T
def tr(d, T):
    """A path (absolute M, L, C, Q only) taken through T."""
    n = [float(v) for v in re.findall(r"-?\d+\.?\d*", d)]; pts = iter([T(n[i], n[i + 1]) for i in range(0, len(n), 2)])
    return re.sub(r"(-?\d+\.?\d*)[ ,]+(-?\d+\.?\d*)", lambda m: "{:.0f} {:.0f}".format(*next(pts)), d)

CARBON = 'fill="#565A61" stroke="#2C2F34" stroke-width="3.5"'
def valve_frame():
    """A mechanical valve cut through its housing, seated in its annulus, blood on both sides.
    The orifice runs from x 240 to 660 at y 500; jets rise from y 470. viewBox about "50 230 800 540"."""
    o = f'<rect x="60" y="250" width="780" height="500" rx="34" fill="{RED}" stroke="rgba(37,40,45,.2)" stroke-width="2"/>'
    o += cel("M60 372 C110 384 150 420 172 462 L172 538 C150 580 110 616 60 628 Z", "wall", hatch=True) + cel("M840 372 C790 384 750 420 728 462 L728 538 C750 580 790 616 840 628 Z", "wall", hatch=True)
    for x in (172, 728):
        o += cel(f"M{x - 46} 500 C{x - 46} 452 {x + 46} 452 {x + 46} 500 C{x + 46} 548 {x - 46} 548 {x - 46} 500 Z", "tissue")
    for x in (200, 660):
        o += f'<rect x="{x}" y="420" width="40" height="160" rx="11" {CARBON}/><rect x="{x + 7}" y="428" width="8" height="144" rx="4" fill="#80858E"/>'
    return o
def plume(x, h, w=13, cls="sysC", ident="", lean=0):
    """A regurgitant jet rising from (x, 470)."""
    y = 470; i = f' id="{ident}"' if ident else ""
    return f'<path{i} class="{cls} jet" style="fill-opacity:.8;stroke-width:2.5" d="M{x - w * .5:.0f} {y} C{x - w * 1.7 + lean * .5:.0f} {y - h * .55:.0f} {x - w + lean:.0f} {y - h:.0f} {x + lean:.0f} {y - h:.0f} C{x + w + lean:.0f} {y - h:.0f} {x + w * 1.7 + lean * .5:.0f} {y - h * .55:.0f} {x + w * .5:.0f} {y} Z"/>'
def occluder(kind):
    L = 'fill="none" stroke-linecap="round"'
    def plate(d): return f'<path {L} stroke="#2C2F34" stroke-width="22" d="{d}"/><path {L} stroke="#6A6F78" stroke-width="5" d="{d}" transform="translate(0 -5)"/>'
    if kind == "bileaflet":      # closed: two leaflets, hinged near the middle
        return plate("M252 470 L436 520") + plate("M648 470 L464 520") + '<circle cx="432" cy="512" r="8" fill="#B4B9C0"/><circle cx="468" cy="512" r="8" fill="#B4B9C0"/>'
    if kind == "hall":           # one disc with a hole, guided by a central strut
        return plate("M252 512 L428 502") + plate("M472 498 L648 488") + f'<path {L} stroke="#2C2F34" stroke-width="8" d="M450 400 C450 450 438 500 452 548 C458 568 476 572 488 566"/>'
    return plate("M254 518 L646 482") + f'<path {L} stroke="#2C2F34" stroke-width="8" d="M330 428 C330 458 352 470 378 462 M570 572 C570 544 548 532 522 540"/>'     # tilting disc held by two struts

def kidney():
    """A kidney cut open: cortex, pyramids, pelvis, ureter, renal artery. It sits in x 130-450, y 200-660; the ureter runs to y 780.
    Ids: #kid (all of it) #ureter #rart."""
    K = "M290 200 C400 196 448 290 410 372 C392 410 392 450 410 488 C448 570 400 664 290 660 C186 660 130 560 130 430 C130 300 186 200 290 200 Z"
    o = '<g id="kid">' + tube("M520 170 C520 300 470 392 400 420", 24, "art", "rart") + tube("M402 442 C440 470 450 560 446 780", 20, "gold", "ureter")
    o += cel(K, "muscle-dark")
    o += '<path d="M290 236 C376 234 410 300 380 368 C360 410 360 450 380 492 C410 560 376 626 290 624 C208 624 166 540 166 430 C166 320 208 236 290 236 Z" fill="#E6A99C"/>'
    hx, hy = 352, 430
    for a in (62, 100, 140, 180, 220, 260, 298):
        bx, by = 288 + 96 * math.cos(math.radians(a)), 430 - 162 * math.sin(math.radians(a))
        nx, ny = -(by - hy), (bx - hx); n = math.hypot(nx, ny); nx, ny = nx / n * 30, ny / n * 30
        ax, ay = bx + (hx - bx) * .58, by + (hy - by) * .58
        o += f'<path d="M{ax:.0f} {ay:.0f} L{hx - 18:.0f} {hy:.0f}" stroke="#EDE1C6" stroke-width="9" stroke-linecap="round"/>'
        o += f'<path d="M{bx + nx:.0f} {by + ny:.0f} L{bx - nx:.0f} {by - ny:.0f} L{ax:.0f} {ay:.0f} Z" fill="#B9614F" stroke="#8E453A" stroke-width="2" stroke-linejoin="round"/>'
    o += '<path class="tissue" style="stroke-width:2.5" d="M410 404 C372 398 334 412 322 430 C334 448 372 462 410 456 C420 444 420 416 410 404 Z"/></g>'
    return o

def skin(x=560, y=420, w=300):
    """A block of skin in section: epidermis, dermis with collagen, fat. Ids: #derm, .fib (fine collagen), .fib2 (thick bundles, hidden until fibrosis)."""
    X = lambda f: x + w * f
    o = cel(f"M{x} {y} L{x + w} {y} L{x + w} {y + 300} L{x} {y + 300} Z", "tissue")
    o += f'<rect id="derm" x="{x}" y="{y + 26}" width="{w}" height="184" fill="#F4D6CB" stroke="#B98578" stroke-width="2"/>'
    o += f'<rect x="{x}" y="{y + 210}" width="{w}" height="90" fill="#F6E3A8" stroke="#B9973F" stroke-width="2"/>'
    o += "".join(f'<circle cx="{X(f):.0f}" cy="{y + 252 + (10 if i % 2 else -8)}" r="{26 if i % 2 else 22}" fill="#F9ECC0" stroke="#C9A94F" stroke-width="2"/>' for i, f in enumerate((.1, .27, .44, .61, .78, .93)))
    for k in range(4):
        yy = y + 70 + 36 * k
        o += f'<path class="fib" fill="none" stroke="#C98E7E" stroke-width="3" d="M{x + 8} {yy} C{X(.2):.0f} {yy - 16} {X(.3):.0f} {yy + 16} {X(.5):.0f} {yy} C{X(.7):.0f} {yy - 16} {X(.8):.0f} {yy + 16} {x + w - 8} {yy}"/>'
        o += f'<path class="fib2" fill="none" stroke="#9C5443" stroke-width="9" stroke-linecap="round" d="M{x + 10} {yy + 14} C{X(.25):.0f} {yy - 6} {X(.35):.0f} {yy + 34} {X(.55):.0f} {yy + 12} C{X(.72):.0f} {yy - 6} {X(.85):.0f} {yy + 30} {x + w - 10} {yy + 14}"/>'
    o += (f'<path d="M{x} {y} L{x + w} {y} L{x + w} {y + 30} C{X(.9):.0f} {y + 50} {X(.84):.0f} {y + 18} {X(.74):.0f} {y + 36} C{X(.64):.0f} {y + 54} {X(.58):.0f} {y + 20} {X(.48):.0f} {y + 38}'
          f' C{X(.38):.0f} {y + 54} {X(.32):.0f} {y + 20} {X(.22):.0f} {y + 38} C{X(.12):.0f} {y + 52} {X(.06):.0f} {y + 26} {x} {y + 36} Z" fill="#E8C6A0" stroke="#A07E52" stroke-width="2.5"/>')
    return o

COND = dict(inter="M286 326 C320 384 392 440 498 458", his="M498 458 C500 474 498 488 494 502",
            rbb="M494 502 C474 560 462 640 464 700 C440 716 400 720 364 712", lbb="M494 502 C506 540 514 600 516 660 C520 740 534 800 548 842", lf="M514 620 C560 690 596 740 618 780")
def conduction():
    """The conduction system, to lay over heart(). Ids: #sa #av #c-inter #c-his #c-rbb #c-lbb (paths: use them for flows too)."""
    w = lambda i, d, sw=6: f'<path d="{d}" fill="none" stroke="#7A5A12" stroke-width="{sw + 4}" stroke-linecap="round"/><path id="{i}" d="{d}" fill="none" stroke="#F2CB5C" stroke-width="{sw}" stroke-linecap="round"/>'
    o = w("c-inter", COND["inter"], 4) + w("c-rbb", COND["rbb"]) + w("c-lbb", COND["lbb"]) + w("c-lf", COND["lf"], 5) + w("c-his", COND["his"], 8)
    o += '<ellipse id="sa" cx="286" cy="326" rx="19" ry="12" fill="#F2CB5C" stroke="#7A5A12" stroke-width="3"/><circle id="av" cx="498" cy="458" r="15" fill="#F2CB5C" stroke="#7A5A12" stroke-width="3"/>'
    return o

def arteriole(cx=330, cy=440, R=230, r=120):
    """A small pulmonary artery cut across: adventitia, a ring of smooth muscle, endothelium, lumen.
    Ids: #lumen and #endo (morph both with ring(cx, cy, r) and ring(cx, cy, r + 12))."""
    o = cel(ring(cx, cy, R + 26), "tissue") + cel(ring(cx, cy, R), "muscle", hatch=True)
    for a in range(0, 360, 30):
        x1, y1 = cx + (R - 8) * math.cos(math.radians(a)), cy + (R - 8) * math.sin(math.radians(a))
        x0, y0 = cx + (R - 70) * math.cos(math.radians(a + 8)), cy + (R - 70) * math.sin(math.radians(a + 8))
        o += f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}" stroke="#A9574A" stroke-width="2.5" opacity=".7"/>'
    o += f'<path id="endo" d="{ring(cx, cy, r + 12)}" fill="#F4E9D2" stroke="#A8935F" stroke-width="2.5"/><path id="lumen" d="{ring(cx, cy, r)}" fill="#C9D0EE" stroke="#46539A" stroke-width="2.5"/>'
    return o


def mapcas(pa=True, coll=True):
    """Pulmonary atresia with VSD: the lungs, the descending aorta, four collaterals (#m1 to #m4, each with a hidden flow
    path #f1 to #f4 and a lung zone #z1 to #z4) and, with pa, the small true pulmonary arteries (#tpa). viewBox about "140 120 720 800"."""
    rl = "M446 262 C392 206 304 232 254 332 C204 440 172 600 182 716 C232 760 384 742 434 702 C446 600 450 420 446 262 Z"
    ll = "M554 262 C608 206 696 232 746 332 C796 440 828 600 818 716 C770 758 664 750 604 706 C574 650 600 566 574 486 C560 424 552 330 554 262 Z"
    M = ["M500 420 C452 424 436 470 388 462 C346 456 330 492 296 512", "M500 520 C444 536 410 590 348 628",
         "M500 444 C552 436 580 478 628 466 C668 456 690 496 714 530", "M500 560 C556 574 610 610 670 656"]
    Z = [(300, 470, 86, 96), (318, 640, 96, 70), (706, 480, 80, 92), (700, 664, 86, 60)]
    o = DEFS + ground(500, 800, 330) + cel(rl, "wall", "lungr") + cel(ll, "wall", "lungl")
    for k, (x, y, rx, ry) in enumerate(Z if coll else []):
        o += f'<ellipse id="z{k + 1}" cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" class="{("sysA", "sysB", "sysC", "sysA")[k]}" style="opacity:.75"/>'
    o += tube("M428 250 C428 168 500 158 500 250 L500 900", 44, "art", "dao")
    for k, d in enumerate(M if coll else []):
        o += tube(d, 15, "art", f"m{k + 1}", cap="round", dx=-3, dy=-3) + f'<path id="f{k + 1}" d="{d}" fill="none" stroke="none"/>'
    if pa:
        o += '<g id="tpa">' + tube("M500 350 C464 330 420 344 384 388 M500 350 C536 330 580 344 616 388", 9, "ven", cap="round", dx=-2, dy=-2) + '<circle cx="500" cy="350" r="9" fill="#7F92D6" stroke="#46539A" stroke-width="3"/></g>'
    return o

def embryo():
    """The early lung buds on the foregut, the dorsal aorta beside them and the splanchnic plexus that feeds the buds.
    Ids: #gut #buds #daorta, .spl (plexus vessels: thicken with stroke-width), .splo (their outlines), #six (the sixth arch artery)."""
    P = ["M690 400 C620 392 600 440 560 452", "M690 470 C640 478 620 500 584 508", "M690 540 C640 560 600 566 566 560",
         "M690 430 C560 350 420 372 372 444", "M690 505 C560 610 400 610 356 540", "M690 580 C560 660 420 640 380 580"]
    o = DEFS + ground(480, 860, 300)
    o += tube("M690 150 L690 840", 44, "art", "daorta")
    for d in P[3:]: o += f'<path class="splo" d="{d}" fill="none" stroke="#9C3327" stroke-width="10" stroke-linecap="round"/><path class="spl" d="{d}" fill="none" stroke="#D9584A" stroke-width="5" stroke-linecap="round"/>'
    o += tube("M460 150 L460 840", 58, "gold", "gut")
    o += cel("M440 420 C400 396 330 420 318 490 C308 560 350 610 404 600 C430 594 446 566 460 566 C474 566 490 594 516 600 C570 610 612 560 602 490 C590 420 520 396 480 420 C472 426 448 426 440 420 Z", "wall", "buds")
    for d in P[:3]: o += f'<path class="splo" d="{d}" fill="none" stroke="#9C3327" stroke-width="10" stroke-linecap="round"/><path class="spl" d="{d}" fill="none" stroke="#D9584A" stroke-width="5" stroke-linecap="round"/>'
    o += '<g id="six">' + tube("M250 180 C300 250 360 330 400 420", 16, "ven", cap="round", dx=-3, dy=-3) + '</g>'
    return o
