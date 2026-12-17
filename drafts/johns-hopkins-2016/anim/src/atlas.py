"""Careful anatomy for the plate look: two-tone (cel) shading, own-colour outlines, hatched cut faces,
one soft contact shadow. Every drawing is built from named parts, so a lesson can move, dye or hide them."""
_k = [0]
def _id():
    _k[0] += 1
    return f"k{_k[0]}"

DEFS = '<defs><filter id="soft" x="-40%" y="-40%" width="180%" height="180%"><feGaussianBlur stdDeviation="16"/></filter></defs>'      # kept for old sources; new drawings use gradients (a phone draws them faster)

def ground(cx, cy, rx, ry=26):
    """The one soft contact shadow under the object."""
    g = _id()
    return (f'<defs><radialGradient id="{g}"><stop offset="0" stop-color="#25282D" stop-opacity=".2"/><stop offset=".55" stop-color="#25282D" stop-opacity=".1"/>'
            f'<stop offset="1" stop-color="#25282D" stop-opacity="0"/></radialGradient></defs><ellipse cx="{cx}" cy="{cy}" rx="{rx * 1.12:.0f}" ry="{ry * 1.9:.0f}" fill="url(#{g})"/>')

def cel(d, cls, ident="", dx=-9, dy=-11, hatch=False, style=""):
    """A closed shape: flat colour, own-colour outline, a darker rim on the lower right and a gentle light from the upper left."""
    m = _id(); g = _id(); i = f' id="{ident}"' if ident else ""; st = f' style="{style}"' if style else ""
    out = f'<g{i}><path class="{cls}"{st} d="{d}"/>'
    if hatch: out += f'<path d="{d}" fill="url(#hatch)" stroke="none" opacity=".55"/>'
    return out + (f'<defs><linearGradient id="{g}" x1=".05" y1="0" x2=".8" y2=".9"><stop offset="0" stop-color="#fff" stop-opacity=".34"/><stop offset=".5" stop-color="#fff" stop-opacity="0"/></linearGradient></defs>'
                  f'<path d="{d}" fill="url(#{g})" stroke="none"/>'
                  f'<mask id="{m}"><path d="{d}" fill="#fff"/><path d="{d}" fill="#000" transform="translate({dx} {dy})"/></mask>'
                  f'<path class="shade" d="{d}" mask="url(#{m})"/></g>')

PAL = {  # light, base, dark, outline, lumen
    "art": ("#F08A7B", "#D9584A", "#B03D31", "#8C2B21", "#6E1D16"), "ven": ("#AEBBEC", "#7F92D6", "#5B6EBA", "#3F4D94", "#2C3670"),
    "neu": ("#F2EFE9", "#DDD8CF", "#BBB5A9", "#8F8A80", "#6A665E"), "mus": ("#F4C6BA", "#E7A193", "#C97868", "#A9574A", "#7C3A30"),
    "gold": ("#F6DC93", "#E6B94F", "#C3952E", "#9A7420", "#6E5212"), "atr": ("#F1CEC6", "#DFAEA4", "#C08A7F", "#96584E", "#6F3F37"),
    "lung": ("#F6DAD3", "#E9BDB4", "#D29C92", "#A8726A", "#7C504A"), "tis": ("#F8F0DC", "#EDE1C6", "#D5C49B", "#A8935F", "#7C6B41"),
    "fat": ("#FBEDB5", "#F2D97E", "#D8BA52", "#A88C2E", "#7A6520"), "mix": ("#C9A0C4", "#B07A9E", "#8E5C80", "#6B4160", "#4C2C44"),
    "liver": ("#C98A76", "#A9614F", "#86463A", "#633228", "#45221B"), "bone": ("#FBF6EA", "#EFE6D2", "#D8CBB0", "#A39679", "#766B55"),
    "graft": ("#FFFFFF", "#F4F1EA", "#D9D4C8", "#8F8A80", "#6A665E"), "steel": ("#EEF1F4", "#CBD0D5", "#A2A9B1", "#767D86", "#4E545B")}
TUBE = {k: (v[1], v[3]) for k, v in PAL.items()}
BOX = 'maskUnits="userSpaceOnUse" x="-400" y="-400" width="2000" height="2000"'

def tube(d, w, kind="art", ident="", cap="butt", dx=None, dy=None):
    """A vessel as a lit cylinder: outline, a dark edge, the body and pale stripes towards the light (upper left).
    Classes inside: .dk .body .hi (dye all three to change its colour); morph or draw it with "#id path"."""
    li, ba, dk, ol, _ = PAL[kind]; m = _id(); i = f' id="{ident}"' if ident else ""
    s = f'fill="none" stroke-linecap="{cap}" stroke-linejoin="round"'
    T = lambda f: f'transform="translate({-w * f * .9:.1f} {-w * f:.1f})"'
    return (f'<g{i}><path d="{d}" {s} stroke="{ol}" stroke-width="{w + 6}"/>'
            f'<mask id="{m}" {BOX}><path d="{d}" {s} stroke="#fff" stroke-width="{w}"/></mask><g mask="url(#{m})">'
            f'<path class="dk" d="{d}" {s} stroke="{dk}" stroke-width="{w}"/>'
            f'<path class="body" d="{d}" {s} stroke="{ba}" stroke-width="{w * .92:.1f}" {T(.03)} opacity=".55"/>'
            f'<path class="body" d="{d}" {s} stroke="{ba}" stroke-width="{w * .8:.1f}" {T(.075)}/>'
            f'<path class="hi" d="{d}" {s} stroke="{li}" stroke-width="{w * .52:.1f}" {T(.115)} opacity=".45"/>'
            f'<path class="hi" d="{d}" {s} stroke="{li}" stroke-width="{w * .3:.1f}" {T(.16)} opacity=".8"/>'
            f'<path class="sp" d="{d}" {s} stroke="#fff" stroke-width="{max(1.6, w * .07):.1f}" {T(.205)} opacity=".5"/></g></g>')

def cut(x, y, w, ang=0, kind="art"):
    """The cut end of a vessel of width w at (x, y); ang is the direction of the vessel in degrees (0 = runs left to right)."""
    li, ba, dk, ol, lu = PAL[kind]
    return (f'<g transform="rotate({ang} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="{w * .2:.1f}" ry="{w / 2 + 1.5:.1f}" fill="{li}" stroke="{ol}" stroke-width="3"/>'
            f'<ellipse cx="{x}" cy="{y}" rx="{w * .13:.1f}" ry="{w * .36:.1f}" fill="{lu}"/></g>')

def vol(d, kind="mus", ident="", lx=.3, ly=.25, sw=3.5, r=.95):
    """A closed shape with volume: lit from the upper left, a core shadow on the lower right, a soft highlight, its own
    darker outline. Morph with to("#id path", attr={"d": ...}); dye with to("#id .body", fill=...)."""
    li, ba, dk, ol, _ = PAL[kind]; g, h, sh, c = _id(), _id(), _id(), _id(); i = f' id="{ident}"' if ident else ""
    return (f'<g{i}><defs><radialGradient id="{g}" cx="{lx}" cy="{ly}" r="{r}"><stop offset="0" stop-color="{li}"/><stop offset=".5" stop-color="{ba}"/><stop offset="1" stop-color="{dk}"/></radialGradient>'
            f'<radialGradient id="{h}" cx="{lx}" cy="{ly - .03:.2f}" r=".36"><stop offset="0" stop-color="#fff" stop-opacity=".5"/><stop offset=".45" stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>'
            f'<linearGradient id="{sh}" x1=".15" y1=".05" x2=".95" y2=".98"><stop offset=".5" stop-color="{ol}" stop-opacity="0"/><stop offset="1" stop-color="{ol}" stop-opacity=".46"/></linearGradient>'
            f'<clipPath id="{c}"><path d="{d}"/></clipPath></defs>'
            f'<path class="body" d="{d}" fill="url(#{g})" stroke="{ol}" stroke-width="{sw}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="url(#{sh})" stroke="none"/><path d="{d}" fill="url(#{h})" stroke="none"/>'
            f'<g clip-path="url(#{c})"><path d="{d}" fill="none" stroke="{dk}" stroke-width="34" opacity=".09"/><path d="{d}" fill="none" stroke="{dk}" stroke-width="16" opacity=".12"/></g></g>')

def gloss(d, w=10, o=.38):
    """A soft highlight drawn along a lit edge."""
    return f'<path d="{d}" fill="none" stroke="#fff" stroke-width="{w}" stroke-linecap="round" opacity="{o}"/>'

def artery(d, w=11, kind="art", ident="", cls=""):
    """A small surface vessel (a coronary artery, a collateral): outline, body, highlight."""
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""; c = f' class="{cls}"' if cls else ""
    s = 'fill="none" stroke-linecap="round" stroke-linejoin="round"'
    return (f'<g{i}{c}><path d="{d}" {s} stroke="{ol}" stroke-width="{w + 4}"/><path class="body" d="{d}" {s} stroke="{ba}" stroke-width="{w}"/>'
            f'<path d="{d}" {s} stroke="{li}" stroke-width="{w * .3:.1f}" transform="translate({-w * .14:.1f} {-w * .16:.1f})"/></g>')

RED, BLUE = "#F7DAD3", "#DDE2F4"          # blood seen in a cut chamber: oxygenated, deoxygenated

LEAF = 'class="tissue" style="stroke-width:2.5"'

VENT = "M246 520 C226 600 268 748 420 872 C470 912 540 916 584 880 C700 792 780 660 764 520 C758 468 730 440 696 432 L572 440 L548 396 C520 372 470 366 440 378 L402 470 Z"
VENT_DIL = "M240 520 C186 610 232 770 420 884 C470 918 540 916 584 880 C700 792 780 660 764 520 C758 468 730 440 696 432 L572 440 L548 396 C520 372 470 366 440 378 L402 470 Z"
LVP = "M688 462 C716 540 706 650 654 740 C624 798 584 846 552 858 C522 800 508 700 510 610 C511 550 520 500 540 462 Z"
RVP = "M288 532 C280 628 330 752 446 848 C470 858 478 832 470 792 C456 700 452 610 458 530 C462 478 474 432 492 404 L446 398 C434 436 414 472 392 506 Z"
RV_TOF = "M288 532 C294 624 352 730 446 816 C466 826 474 808 468 780 C456 700 452 610 458 530 C460 480 466 436 478 404 L456 400 C450 440 428 478 392 506 Z"
RV_DIL = "M276 532 C232 630 290 768 446 858 C470 866 478 836 470 796 C456 700 452 610 458 530 C462 478 474 432 492 404 L446 398 C434 436 414 472 392 506 Z"
RV_DORV = "M288 532 C280 628 330 752 446 848 C470 858 478 832 470 792 C456 700 452 610 458 530 C462 478 474 432 492 404 L462 400 C460 430 458 456 454 476 C450 458 448 440 448 424 L398 428 C398 460 396 484 392 506 Z"
RV_DORV_F = "M288 532 C280 628 330 752 446 848 C470 858 478 832 470 792 C456 700 452 610 458 530 C462 478 474 432 492 404 L480 402 C476 430 468 456 454 476 C450 458 448 440 448 424 L398 428 C398 460 396 484 392 506 Z"
RV_SMALL = "M296 536 C298 600 330 664 400 716 C420 726 432 712 430 690 C428 640 440 580 452 530 C458 490 466 440 478 404 L456 400 C450 440 428 478 392 506 Z"
MIX = "#E6DCEC"
LV_SLIT = "M640 512 C658 580 650 664 622 724 C604 684 600 600 612 512 Z"
def PLATE(i, d):
    """A sealed (atretic) valve: a plate where the leaflets should be."""
    return f'<g id="{i}"><path d="{d}" fill="none" stroke="#8C7A46" stroke-width="15" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#F1E6CB" stroke-width="8" stroke-linecap="round"/></g>'
STITCH = 'fill="none" stroke="#25282D" stroke-width="3" stroke-dasharray="3 8"'
PATCH = 'fill="#FBF9F4" stroke="#6F6A60" stroke-width="3"'

def heart(kind=None):
    """The heart cut in the frontal plane, seen from the front. viewBox about "100 40 820 920".
    Ids: #svc #ivc #ao (arch and ascending aorta) #root #rpa #lpa #pa (trunk) #pvs #la #ra #vent (cut walls)
    #rv #lv (cavities) #tv #mv (leaflets) #pm (papillary muscles and chords) #band.
    kind="tof": tetralogy of Fallot (#vsd, a narrow outflow and trunk, a thick right ventricle, the aorta over the septum).
    kind="hlhs": hypoplastic left heart (#mplate #aplate sealed valves, a slit #lv, a thread #asc, a wide #pda; mixed blood beyond the right atrium).
    kind="repaired": the same after repair (#vpatch on the defect, #opatch across the pulmonary annulus, no pulmonary valve)."""
    tof = kind == "tof"; rep = kind == "repaired"; pai = kind == "paivs"; dorv = kind == "dorv"; hl = kind == "hlhs"; pk = "mix" if hl else "ven"
    vent, lv, rv = (VENT_DIL if hl else VENT), (LV_SLIT if hl else LVP), (RV_DIL if hl else RV_TOF if tof else RV_SMALL if pai else RV_DORV if dorv else RVP)
    la = "M566 318 C628 280 744 292 776 356 C796 408 764 440 700 442 L588 450 C560 420 548 366 566 318 Z"
    ra = "M236 292 C176 322 150 424 170 500 C180 540 222 532 262 524 L398 496 C412 430 396 350 352 306 C322 282 266 278 236 292 Z"
    o = DEFS + ground(470, 922, 290)
    o += tube("M186 264 C300 248 430 252 566 268", 46, pk, "rpa")
    if hl: o += tube("M446 236 C426 290 424 350 440 420", 20, "mix", "asc") + tube("M742 396 C750 300 722 190 612 160 C540 142 470 170 446 236", 60, "mix", "ao", cap="round")
    else: o += tube("M742 396 C750 300 722 190 612 160 C520 136 438 196 432 296 C430 340 427 384 424 430" if dorv else "M742 396 C750 300 722 190 612 160 C520 136 438 196 432 296 C430 350 476 410 552 456", 72, "art", "ao")
    o += tube("M520 150 L512 84 M590 140 L592 74 M654 168 L674 104", 26, "mix" if hl else "art", "neck")
    o += tube("M282 92 L282 320", 60, "ven", "svc") + tube("M222 700 L222 500", 56, "ven", "ivc")
    o += tube("M560 268 C640 262 720 254 796 244", 46, pk, "lpa")
    o += tube("M770 344 L852 326 M776 404 L854 412", 30, "art", "pvs")
    o += cel(la, "wall", "la") + f'<path d="M580 330 C636 300 730 308 758 360 C772 400 750 424 700 426 L598 432 C576 410 568 368 580 330 Z" id="lac" fill="{RED}"/>'
    o += cel(ra, "wall", "ra") + f'<path d="M244 308 C194 336 170 424 186 492 C194 520 224 514 258 508 L384 482 C394 426 380 358 342 320 C316 300 270 296 244 308 Z" id="rac" fill="{MIX if hl else BLUE}"/>'
    o += cel(vent, "muscle", "vent", hatch=True)
    if not dorv and not hl: o += tube("M560 500 C544 462 524 430 506 406" if (tof or rep) else "M578 488 C556 456 530 430 506 406", 56, "art", "root")
    o += f'<path id="lv" d="{lv}" fill="{RED}" stroke="#A9574A" stroke-width="2.5"/><path id="rv" d="{rv}" fill="{MIX if hl else BLUE}" stroke="#A9574A" stroke-width="2.5"/>'
    if not hl: o += f'<path d="M602 418 L684 416 L686 468 L600 468 Z" fill="{RED}"/>'
    o += f'<path d="M290 496 L392 472 L400 508 L292 540 Z" fill="{MIX if hl else BLUE}"/>'
    if dorv:
        o += f'<path id="vsd" d="M459 500 C480 492 512 490 541 496 L524 560 C500 556 478 556 457 562 Z" fill="{MIX}"/>'
        o += '<path d="M400 428 C406 408 421 408 424 426 C428 408 443 408 447 426" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    elif tof or rep:
        o += f'<path id="vsd" d="M459 500 C480 492 512 490 541 496 L524 560 C500 556 478 556 457 562 Z" fill="{MIX if tof else RED}"/>'
        o += '<path d="M522 500 C528 479 545 479 548 498 C553 479 570 479 576 500" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    elif hl:
        o += PLATE("mplate", "M602 446 L690 444") + PLATE("aplate", "M424 404 L456 396")
    else:
        o += '<path d="M543 462 C549 441 566 441 569 460 C574 441 591 441 597 462" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    o += f'<circle cx="566" cy="270" r="31" fill="{PAL[pk][1]}" stroke="{PAL[pk][3]}" stroke-width="3.5"/>' + tube("M477 404 C486 350 520 308 566 270" if dorv else "M468 404 C480 350 516 308 566 270", 30 if tof else 38 if pai else 46 if dorv else 62, pk, "pa")
    o += f'<path d="M520 262 L622 262" stroke="{PAL[pk][1]}" stroke-width="38" fill="none"/>'
    if hl: o += tube("M642 262 C646 240 650 222 652 200", 40, "mix", "pda")
    if tof: o += '<path d="M456 400 C460 412 466 412 468 401 C471 412 477 412 480 402" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    elif dorv: o += '<path d="M463 400 C466 413 474 414 477 402 C480 414 488 414 491 403" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    elif pai: o += '<path id="plate" d="M452 398 L484 406" fill="none" stroke="#8C7A46" stroke-width="13" stroke-linecap="round"/><path d="M452 398 L484 406" fill="none" stroke="#F1E6CB" stroke-width="7" stroke-linecap="round"/>' + tube("M650 252 C652 232 654 214 656 196", 26, "mix", "pda")
    elif not rep: o += '<path d="M441 398 C448 420 466 422 470 400 C476 422 494 420 500 402" fill="none" stroke="#F4E9D2" stroke-width="4" stroke-linecap="round"/>'
    o += ('<g id="pm">' + ('' if hl else '<path class="muscle-dark" d="M690 668 C672 650 650 632 640 612 C640 660 644 706 656 744 Z"/><path class="muscle-dark" d="M618 806 C610 776 600 744 594 716 C584 750 578 800 578 842 Z"/>'
          '<path class="chord" fill="none" d="M640 614 L666 532 M640 614 L634 550 M594 718 L632 552 M594 718 L662 534"/>') +
          ('' if pai else '<path class="muscle-dark" d="M338 690 C352 670 362 650 366 630 C374 660 372 700 356 730 Z"/><path class="chord" fill="none" d="M366 632 L310 586 M366 632 L362 574"/>') + '</g>')
    if not pai: o += '<path id="band" d="M462 700 C436 716 398 720 362 712" fill="none" stroke="#CF8274" stroke-width="9" stroke-linecap="round"/>'
    if not hl: o += f'<g id="mv"><path id="mva" {LEAF} d="M592 448 C600 490 612 524 634 552 C628 520 618 486 608 448 Z"/><path id="mvp" {LEAF} d="M694 448 C690 490 680 514 664 534 C676 506 682 480 680 448 Z"/></g>'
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
    o = DEFS + ground(500, 800, 330) + vol(rl, "lung", "lungr", lx=.6, ly=.2) + vol(ll, "lung", "lungl", lx=.35, ly=.2)
    o += '<path d="M214 520 C290 500 370 440 442 400 M204 640 C290 620 370 600 436 560 M592 470 C660 520 740 560 806 600" fill="none" stroke="#A8726A" stroke-width="3" opacity=".55" stroke-linecap="round"/>'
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


AO_N = "M474 486 C440 412 420 300 452 232 C492 132 650 112 728 192 C764 240 760 330 756 480"
AO_T = "M540 500 C520 420 470 320 480 240 C500 140 650 112 728 192 C764 240 760 330 756 480"
VENT_X = "M352 470 C400 452 470 474 520 480 C560 486 612 470 652 476 C704 482 752 492 774 522 C802 612 742 792 642 886 C622 902 590 900 568 886 C440 822 330 722 318 622 C314 560 330 502 352 470 Z"
NECK = "M500 176 L480 66 M590 144 L590 54 M672 164 L690 70"

def ext(kind="normal", cor=True, pa=50, veins=True, front="", back="", glenn=False):
    """The heart from the front, whole, with its great vessels. viewBox about "100 30 820 900".
    Ids: #pab (both branch pulmonary arteries) #lvn (left pulmonary veins) #rvn #laa #svc #ivc #ra #neck #ao (whole aorta) #ao2 (its front part) #pa (trunk)
    #vent #raa #rca #lad #dg #am.
    kind: "normal"; "tga" (aorta in front, from the right ventricle; pulmonary trunk behind it); "pavsd" (no pulmonary trunk,
    small branch arteries of width pa); glenn=True: the superior vena cava sewn to the right pulmonary artery (#gst stitches); "bare" (no aorta, no pulmonary arteries: add your own). front: svg drawn just behind the ventricles."""
    c = _id(); o = DEFS + ground(520, 912, 280)
    ao = {"normal": AO_N, "pavsd": AO_N, "tga": AO_T, "truncus": AO_N}.get(kind); ak = "mix" if kind == "truncus" else "art"; aw = 96 if kind == "truncus" else 84
    if ao: o += tube(NECK, 32, ak, "neck") + cut(480, 66, 32, 80, ak) + cut(590, 54, 32, 90, ak) + cut(690, 70, 32, 98, ak) + tube(ao, aw, ak, "ao")
    o += back
    SVC = lambda y: tube(f"M300 86 L300 {y}", 74, "ven", "svc") + cut(300, 86, 74, 90, "ven")
    if glenn: o += SVC(318)        # the superior vena cava ends on the right pulmonary artery (bidirectional Glenn)
    if kind not in ("bare", "truncus"):
        o += tube("M152 332 C300 312 520 300 650 318 C720 302 800 312 872 338", pa, "ven", "pab") + cut(152, 332, pa, 0, "ven") + cut(872, 338, pa, 0, "ven")
        if glenn: o += f'<path id="gst" d="M264 {322 - pa / 2:.0f} C282 {330 - pa / 2:.0f} 318 {328 - pa / 2:.0f} 336 {318 - pa / 2:.0f}" {STITCH} style="stroke-width:4"/>'
    if veins:
        o += tube("M740 432 L868 414 M746 492 L870 496", 28, "art", "lvn") + cut(868, 414, 28, -8) + cut(870, 496, 28, 2)
        o += tube("M250 440 L140 428 M250 506 L138 506", 28, "art", "rvn") + cut(140, 428, 28, 6) + cut(138, 506, 28, 0)
    o += vol("M690 424 C716 384 790 388 804 440 C810 484 772 508 730 504 C700 500 678 462 690 424 Z", "atr", "laa")
    o += ("" if glenn else SVC(380)) + tube("M300 770 L300 600", 74, "ven", "ivc") + cut(300, 770, 74, 90, "ven")
    o += vol("M336 332 C262 318 190 380 180 482 C172 584 232 654 322 654 C362 642 372 500 362 400 Z", "atr", "ra")
    if kind == "tga": o += tube("M610 500 C640 430 650 380 652 318", 80, "ven", "pa", cap="round")
    if ao: o += f'<clipPath id="{c}"><rect x="370" y="216" width="{200 if kind != "tga" else 230}" height="330"/></clipPath><g clip-path="url(#{c})">' + tube(ao, aw, ak, "ao2") + '</g>'
    if kind == "normal": o += tube("M592 506 C596 432 612 372 652 318", 86, "ven", "pa", cap="round")
    o += front + vol(VENT_X, "mus", "vent", lx=.34, ly=.2)
    o += '<g id="gl">' + gloss("M372 520 C352 580 360 660 420 740", 14, .3) + '</g>'
    o += vol("M338 384 C380 352 452 384 472 442 C474 474 440 490 400 484 C368 480 340 472 332 452 Z", "atr", "raa")
    if cor:
        o += '<path d="M452 482 C400 484 350 524 330 604 M650 494 C674 584 678 722 630 874" fill="none" stroke="#B0584C" stroke-width="26" stroke-linecap="round" opacity=".28"/>'
        o += artery("M648 492 C672 582 676 722 628 872", 11, "art", "lad") + artery("M664 584 C700 612 720 652 726 704", 8, "art", "dg")
        o += artery("M456 482 C402 484 352 524 330 602 C324 642 332 682 352 712", 11, "art", "rca") + artery("M372 546 C430 580 470 640 486 700", 8, "art", "am")
    return o

PSV = dict(openL="M330 520 C326 470 322 430 326 392", openR="M570 520 C574 470 578 430 574 392", domeL="M330 520 C350 450 400 400 434 372", domeR="M570 520 C550 450 500 400 466 372",
           splitL="M330 520 C332 470 340 430 356 396", splitR="M570 520 C568 470 560 430 544 396",
           paN="M330 520 C320 420 322 200 322 70 L578 70 C578 200 580 420 570 520 Z", paD="M330 520 C246 420 250 220 318 70 L582 70 C650 220 654 420 570 520 Z",
           rvN="M318 516 C300 600 276 720 270 900 L630 900 C624 720 600 600 582 516 Z", rvH="M318 516 C336 600 330 720 326 900 L574 900 C570 720 564 600 582 516 Z")
def ps_outflow(ps=False):
    """The right ventricular outflow, the pulmonary valve and the pulmonary trunk cut lengthwise; blood runs upwards.
    Ids: #rvc (cavity, morph PSV rvN/rvH) #pal (trunk, lumen and wall: morph "#pal path" paN/paD) #lfL #lfR (leaflets: morph their paths
    openL/domeL/splitL ...). viewBox about "100 40 700 880"."""
    lf = lambda i, d: f'<g id="{i}"><path d="{d}" fill="none" stroke="#8C7A46" stroke-width="15" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#F1E6CB" stroke-width="9" stroke-linecap="round"/></g>'
    o = DEFS + cel("M120 900 L120 660 C120 560 230 540 322 508 L578 508 C670 540 780 560 780 660 L780 900 Z", "muscle", "rvw", hatch=True)
    o += f'<path id="rvc" d="{PSV["rvN"]}" fill="{BLUE}" stroke="#A9574A" stroke-width="2.5"/>'
    o += f'<g id="pal"><path d="{PSV["paN"]}" fill="{BLUE}" stroke="#3F4D94" stroke-width="24" stroke-linejoin="round"/><path d="{PSV["paN"]}" fill="{BLUE}" stroke="#7F92D6" stroke-width="17" stroke-linejoin="round"/><path d="{PSV["paN"]}" fill="{BLUE}" stroke="#AEBBEC" stroke-width="5" stroke-linejoin="round" transform="translate(-3 -1)"/></g>'
    o += f'<rect x="300" y="40" width="300" height="42" fill="#F3F0EA"/><path d="M332 512 L568 512" stroke="{BLUE}" stroke-width="26"/>'
    o += '<circle cx="324" cy="518" r="13" fill="#F2D97E" stroke="#A88C2E" stroke-width="3"/><circle cx="576" cy="518" r="13" fill="#F2D97E" stroke="#A88C2E" stroke-width="3"/>'
    if ps: o = o.replace(PSV["paN"], PSV["paD"]).replace(PSV["rvN"], PSV["rvH"])
    return o + lf("lfL", PSV["domeL" if ps else "openL"]) + lf("lfR", PSV["domeR" if ps else "openR"])


def root_d(cx=450, y1=640, a=78, s=128, j=84, top=120):
    """The lumen of the aortic root cut lengthwise: a = half the annulus, s = half the sinuses, j = half the sinotubular junction."""
    return (f"M{cx - a} {y1} C{cx - a - 30} {y1 - 30} {cx - s} {y1 - 70} {cx - s} {y1 - 120} C{cx - s} {y1 - 170} {cx - j - 6} {y1 - 200} {cx - j} {y1 - 230} L{cx - j} {top} "
            f"L{cx + j} {top} L{cx + j} {y1 - 230} C{cx + j + 6} {y1 - 200} {cx + s} {y1 - 170} {cx + s} {y1 - 120} C{cx + s} {y1 - 70} {cx + a + 30} {y1 - 30} {cx + a} {y1} Z")
def cusp_d(cx=450, y1=640, a=78, state="closed"):
    """The two cusps seen in the long section: "closed", "open", "leak" (they do not meet) or "prolapse" (the left one sags below the other)."""
    L = {"closed": f"M{cx - a} {y1} C{cx - a + 8} {y1 - 76} {cx - 30} {y1 - 100} {cx - 4} {y1 - 60}", "open": f"M{cx - a} {y1} C{cx - a - 6} {y1 - 50} {cx - a + 2} {y1 - 100} {cx - a + 20} {y1 - 150}",
         "leak": f"M{cx - a} {y1} C{cx - a + 8} {y1 - 64} {cx - 56} {y1 - 84} {cx - 34} {y1 - 46}", "prolapse": f"M{cx - a} {y1} C{cx - a + 20} {y1 - 30} {cx - 40} {y1 - 30} {cx - 10} {y1 + 16}"}[state]
    R = {"closed": f"M{cx + a} {y1} C{cx + a - 8} {y1 - 76} {cx + 30} {y1 - 100} {cx + 4} {y1 - 60}", "open": f"M{cx + a} {y1} C{cx + a + 6} {y1 - 50} {cx + a - 2} {y1 - 100} {cx + a - 20} {y1 - 150}",
         "leak": f"M{cx + a} {y1} C{cx + a - 8} {y1 - 64} {cx + 56} {y1 - 84} {cx + 34} {y1 - 46}", "prolapse": f"M{cx + a} {y1} C{cx + a - 8} {y1 - 76} {cx + 30} {y1 - 100} {cx + 4} {y1 - 60}"}[state]
    return L, R
def wall3(d, kind="art", fill=RED, ident="", w=19):
    """A hollow organ in section: the lumen filled, the wall as a shaded band. Morph with to("#id path", attr={"d": ...})."""
    li, ba, dk, ol, _ = PAL[kind]; i = f' id="{ident}"' if ident else ""
    return (f'<g{i}><path d="{d}" fill="{fill}" stroke="{ol}" stroke-width="{w + 7}" stroke-linejoin="round"/><path d="{d}" fill="{fill}" stroke="{ba}" stroke-width="{w}" stroke-linejoin="round"/>'
            f'<path d="{d}" fill="{fill}" stroke="{li}" stroke-width="{w * .28:.1f}" stroke-linejoin="round" transform="translate({-w * .16:.1f} {-w * .1:.1f})"/></g>')
def leaf(i, d, w=9):
    return f'<g id="{i}"><path d="{d}" fill="none" stroke="#8C7A46" stroke-width="{w + 6}" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#F1E6CB" stroke-width="{w}" stroke-linecap="round"/></g>'
def root(cx=450, y1=640, a=78, s=128, j=84, top=120, ident="root", kind="art", state="closed", lvot=True, cor=True, p=""):
    """The aortic root cut lengthwise (blood runs upwards): left ventricular outflow, annulus, sinuses with the coronary openings,
    sinotubular junction, ascending aorta. Ids: #<ident> (wall and lumen), #<ident>L #<ident>R (cusps), #<ident>o (outflow). viewBox about "150 80 600 860"."""
    o = ""
    if lvot:
        o += cel(f"M{cx - a - 150} {y1 + 250} L{cx - a - 150} {y1 + 60} C{cx - a - 150} {y1 + 20} {cx - a - 60} {y1 + 4} {cx - a} {y1 - 4} L{cx - a + 6} {y1 + 250} Z", "muscle", ident + "s", hatch=True)
        o += f'<path id="{ident}o" d="M{cx - a + 4} {y1 - 6} L{cx + a - 4} {y1 - 6} L{cx + a + 20} {y1 + 250} L{cx - a + 6} {y1 + 250} Z" fill="{RED}"/>'
        o += leaf(ident + "m", f"M{cx + a} {y1} C{cx + a + 6} {y1 + 80} {cx + a + 14} {y1 + 160} {cx + a + 22} {y1 + 240}", 10)
    if cor: o += artery(f"M{cx + s - 6} {y1 - 130} C{cx + s + 50} {y1 - 140} {cx + s + 90} {y1 - 110} {cx + s + 120} {y1 - 60}", 16, kind, ident + "lc") + artery(f"M{cx - s + 6} {y1 - 130} C{cx - s - 50} {y1 - 140} {cx - s - 90} {y1 - 110} {cx - s - 120} {y1 - 60}", 16, kind, ident + "rc")
    o += wall3(root_d(cx, y1, a, s, j, top), kind, RED, ident)
    o += f'<rect class="cap" x="{cx - j - 40}" y="{top - 22}" width="{2 * j + 80}" height="24" fill="#F3F0EA"/>'
    if lvot: o += f'<path d="M{cx - a + 14} {y1 + 1} L{cx + a - 14} {y1 + 1}" stroke="{RED}" stroke-width="30"/>'
    L, R = cusp_d(cx, y1, a, state)
    return o + p + leaf(ident + "L", L) + leaf(ident + "R", R)

def trefoil(cx, cy, r):
    """The outline of the root seen from above: three sinuses. Anterior is up, the patient's left is on the right."""
    P = lambda ang, rr: (cx + rr * math.cos(math.radians(ang)), cy + rr * math.sin(math.radians(ang)))
    c = [P(-150, r * .84), P(-30, r * .84), P(90, r * .84)]; R = r * .74
    return f"M{c[0][0]:.0f} {c[0][1]:.0f} A{R:.0f} {R:.0f} 0 0 1 {c[1][0]:.0f} {c[1][1]:.0f} A{R:.0f} {R:.0f} 0 0 1 {c[2][0]:.0f} {c[2][1]:.0f} A{R:.0f} {R:.0f} 0 0 1 {c[0][0]:.0f} {c[0][1]:.0f} Z"
def root_top(cx=450, cy=450, r=200, kind="art", ident="rt", cor=True):
    """The aortic (or truncal) root and valve seen from above, closed. Anterior is up, the patient's left is on the right: the right
    coronary sinus in front, the left coronary sinus on the right behind, the non-coronary sinus on the left behind.
    Ids: #<ident> (wall), #<ident>c (the three closed cusps), #<ident>g (a gap that opens: scale it from 0), #<ident>rc #<ident>lc (coronary arteries)."""
    P = lambda ang, rr: (cx + rr * math.cos(math.radians(ang)), cy + rr * math.sin(math.radians(ang)))
    d = trefoil(cx, cy, r); o = ""
    if cor:
        x, y = P(-100, r * 1.0); o += artery(f"M{x:.0f} {y:.0f} C{x - 60:.0f} {y - 50:.0f} {x - 150:.0f} {y - 40:.0f} {x - 210:.0f} {y + 30:.0f}", 20, kind, ident + "rc")
        x, y = P(20, r * 1.0); o += artery(f"M{x:.0f} {y:.0f} C{x + 70:.0f} {y - 10:.0f} {x + 130:.0f} {y + 10:.0f} {x + 180:.0f} {y + 70:.0f}", 20, kind, ident + "lc")
    o += wall3(d, kind, "#F1E6CB", ident, w=24)
    lines = "".join(f"M{cx} {cy} Q{(cx + x) / 2 + (y - cy) * .12:.0f} {(cy + y) / 2 - (x - cx) * .12:.0f} {x:.0f} {y:.0f} " for x, y in (P(-150, r * .8), P(-30, r * .8), P(90, r * .8)))
    o += f'<g id="{ident}c"><path d="{lines}" fill="none" stroke="#8C7A46" stroke-width="6" stroke-linecap="round"/><path d="{lines}" fill="none" stroke="#C9B67E" stroke-width="2"/><circle cx="{cx}" cy="{cy}" r="9" fill="#C9B67E" stroke="#8C7A46" stroke-width="3"/></g>'
    if cor:
        for ang in (-100, 20):
            x, y = P(ang, r * .86); o += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="15" ry="11" transform="rotate({ang + 90} {x:.0f} {y:.0f})" fill="#6E1D16" stroke="#8C2B21" stroke-width="3"/>'
    return o


AO_ARCH = "M300 900 C290 640 300 400 420 300 C520 230 660 250 710 340 C750 420 740 600 740 900"
def coarct():
    """The aortic arch from the front left with a coarctation opposite the duct. viewBox about "-60 40 1080 880".
    Ids: #neck #ao #co (the narrowing: two bites out of the tube; hide it for a normal or repaired aorta) #duct (ligament or duct, cut)."""
    ol = PAL["art"][3]; bg = "#F3F0EA"
    o = DEFS + tube("M430 262 L410 110 M540 236 L540 90 M650 262 L676 116", 40, "art", "neck") + cut(410, 110, 40, 82) + cut(540, 90, 40, 90) + cut(676, 116, 40, 100)
    o += tube(AO_ARCH, 92, "art", "ao")
    RN, LN = "M777 392 C756 438 750 460 750 480 C750 500 762 522 789 568", "M682 416 C704 448 714 464 714 480 C714 496 708 512 691 544"
    o += (f'<g id="co"><path d="M799 392 L{RN[1:]} L799 568 Z" fill="{bg}"/><path d="{RN}" fill="none" stroke="{ol}" stroke-width="4"/>'
          f'<path d="M679 416 L{LN[1:]} L679 544 Z" fill="{bg}"/><path d="{LN}" fill="none" stroke="{ol}" stroke-width="4"/></g>')
    o += tube("M616 606 C650 574 688 534 714 494", 30, "mix", "duct") + cut(616, 606, 30, -44, "mix")
    return o

def person(x, y, ident="walker", shirt="ven", h=200):
    """A standing figure with its feet at (x, y), h tall. Move the whole figure with to("#<ident>", x=..., y=...)."""
    k = h / 206; li, ba, dk, ol, _ = PAL[shirt]
    return (f'<g id="{ident}"><g transform="translate({x} {y}) scale({k:.3f})">'
            '<path d="M-13 -92 L-17 -8 M13 -92 L19 -8" stroke="#2A2F3A" stroke-width="26" stroke-linecap="round" fill="none"/><path d="M-13 -92 L-17 -8 M13 -92 L19 -8" stroke="#4A5266" stroke-width="20" stroke-linecap="round" fill="none"/>'
            '<path d="M-32 -4 L-10 -4 M12 -4 L36 -4" stroke="#25282D" stroke-width="13" stroke-linecap="round"/>'
            f'<path d="M-34 -148 L-44 -92 M34 -148 L46 -96" stroke="{ol}" stroke-width="20" stroke-linecap="round" fill="none"/><path d="M-34 -148 L-44 -92 M34 -148 L46 -96" stroke="{ba}" stroke-width="14" stroke-linecap="round" fill="none"/>'
            f'<path d="M-32 -152 C-32 -170 32 -170 32 -152 L27 -84 C27 -74 -27 -74 -27 -84 Z" fill="{ba}" stroke="{ol}" stroke-width="3.5" stroke-linejoin="round"/>'
            f'<path d="M-20 -156 C-22 -130 -20 -104 -16 -86" fill="none" stroke="{li}" stroke-width="8" stroke-linecap="round" opacity=".8"/>'
            '<circle cx="0" cy="-186" r="23" fill="#EBC9A8" stroke="#A8805A" stroke-width="3.5"/><circle cx="-7" cy="-193" r="7" fill="#fff" opacity=".4"/></g></g>')

def lab(ident, x, y, lines, pt=None, cls="", anchor="start", lh=None, frm=None, size=""):
    """A label: lines of text starting at (x, y), and, with pt, a leader from the text (frm, default just left of its first line) to a dot on the part.
    size: "" (34), "big" (44), "s" (28). The player keeps a label's size on the screen while the camera is close (it shrinks about its dot)."""
    lh = lh or {"big": 50, "s": 32}.get(size, 36)
    c = (cls + " " + size).strip(); c = f' class="{c}"' if c else ""
    t = "".join(f'<text{c} x="{x}" y="{y + i * lh}" text-anchor="{anchor}">{s}</text>' for i, s in enumerate([lines] if isinstance(lines, str) else lines))
    if pt:
        fx, fy = frm or (x - 10 if anchor == "start" else x + 10 if anchor == "end" else x, y - 12)
        t = f'<path class="lead" d="M{fx} {fy} L{pt[0]} {pt[1]}"/><circle class="dot" cx="{pt[0]}" cy="{pt[1]}" r="6"/>' + t
    return f'<g id="{ident}">{t}</g>'

def gauge(ident, x, y, w, h, fill, label, frac=1.0):
    """A vertical bar that fills from the bottom: morph "#<ident>f" with attr y and height (use gset)."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/>'
            f'<rect id="{ident}f" x="{x + 6}" y="{y + 6 + (h - 12) * (1 - frac):.0f}" width="{w - 12}" height="{(h - 12) * frac:.0f}" rx="6" fill="{fill}"/>'
            f'<text class="s" x="{x + w / 2}" y="{y + h + 34}" text-anchor="middle">{label}</text>')
def gset(y, h, frac):
    """attr for a gauge drawn at y with height h, to show frac."""
    return {"y": round(y + 6 + (h - 12) * (1 - frac)), "height": round((h - 12) * frac)}
