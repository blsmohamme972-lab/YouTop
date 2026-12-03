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

def heart():
    """The heart cut in the frontal plane, seen from the front. viewBox about "60 40 800 920".
    Ids: #svc #ivc #ao (arch and ascending aorta) #root #rpa #lpa #pa (trunk) #pvs #la #ra #vent (cut walls)
    #rv #lv (cavities) #tv #mv (leaflets) #pm (papillary muscles and chords) #band."""
    vent = "M246 520 C226 600 268 748 420 872 C470 912 540 916 584 880 C700 792 780 660 764 520 C758 468 730 440 696 432 L572 440 L548 396 C520 372 470 366 440 378 L402 470 Z"
    lv = "M688 462 C716 540 706 650 654 740 C624 798 584 846 552 858 C522 800 508 700 510 610 C511 550 520 500 540 462 Z"
    rv = "M288 532 C280 628 330 752 446 848 C470 858 478 832 470 792 C456 700 452 610 458 530 C462 478 474 432 492 404 L446 398 C434 436 414 472 392 506 Z"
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
    o += tube("M578 488 C556 456 530 430 506 406", 56, "art", "root")
    o += f'<path id="lv" d="{lv}" fill="{RED}" stroke="#A9574A" stroke-width="2.5"/><path id="rv" d="{rv}" fill="{BLUE}" stroke="#A9574A" stroke-width="2.5"/>'
    o += f'<path d="M602 418 L684 416 L686 468 L600 468 Z" fill="{RED}"/><path d="M290 496 L392 472 L400 508 L292 540 Z" fill="{BLUE}"/>'
    o += '<path d="M543 462 C549 441 566 441 569 460 C574 441 591 441 597 462" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    o += '<circle cx="566" cy="270" r="31" fill="#7F92D6" stroke="#46539A" stroke-width="3.5"/>' + tube("M470 404 C480 350 516 308 566 270", 62, "ven", "pa")
    o += '<path d="M520 262 L622 262" stroke="#7F92D6" stroke-width="38" fill="none"/>'
    o += '<path d="M441 398 C448 420 466 422 470 400 C476 422 494 420 500 402" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    o += ('<g id="pm"><path class="muscle-dark" d="M690 668 C672 650 650 632 640 612 C640 660 644 706 656 744 Z"/><path class="muscle-dark" d="M618 806 C610 776 600 744 594 716 C584 750 578 800 578 842 Z"/>'
          '<path class="chord" fill="none" d="M640 614 L666 532 M640 614 L634 550 M594 718 L632 552 M594 718 L662 534"/>'
          '<path class="muscle-dark" d="M338 690 C352 670 362 650 366 630 C374 660 372 700 356 730 Z"/><path class="chord" fill="none" d="M366 632 L310 586 M366 632 L362 574"/></g>')
    o += '<path id="band" d="M462 700 C436 716 398 720 362 712" fill="none" stroke="#CF8274" stroke-width="9" stroke-linecap="round"/>'
    o += f'<g id="mv"><path id="mva" {LEAF} d="M592 448 C600 490 612 524 634 552 C628 520 618 486 608 448 Z"/><path id="mvp" {LEAF} d="M694 448 C690 490 680 514 664 534 C676 506 682 480 680 448 Z"/></g>'
    o += f'<g id="tv"><path {LEAF} d="M394 500 C392 532 380 554 362 574 C372 548 378 528 380 502 Z"/><path {LEAF} d="M284 528 C288 552 296 570 310 588 C304 566 298 548 298 524 Z"/></g>'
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
