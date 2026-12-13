"""A four-chamber heart in the plate look, for septal defects and shunts. viewBox about "100 30 860 900".
Right heart on the left of the picture. Ids: #body (walls), #ra #la #rv #lv (cavities), #svc #pvs, #tv #mv (leaflets),
#mva1 #mva2 (the two halves of the anterior mitral leaflet: a cleft opens between them when kind has "cleft"),
holes (each hidden until shown): #h-sv (sinus venosus, high, at the SVC), #h-sec (secundum, mid), #h-pri (primum, low,
above the valves), #h-vsd; invisible flow paths: #f-lr (LA to RA to RV), #f-rl (RA to LA), #f-mr (LV back into LA),
#f-pri (LA to RA through the primum hole)."""
from atlas import cel, tube, ground, DEFS, RED, BLUE, MIX, LEAF, PATCH, STITCH

BODY = ("M300 196 C186 220 146 320 152 430 C160 610 330 790 520 884 C706 790 850 610 856 430 "
        "C862 318 820 214 704 196 C628 184 566 196 506 214 C442 196 372 184 300 196 Z")
RA = "M206 300 C210 246 300 236 410 244 L490 254 L490 448 L214 448 C204 402 202 348 206 300 Z"
LA = "M510 254 L600 244 C706 236 790 250 798 306 C804 352 800 404 790 448 L510 448 Z"
RV = "M204 496 L466 496 L482 806 C380 766 250 650 204 496 Z"
LV = "M536 496 L786 496 C774 646 664 800 528 852 C518 724 524 600 536 496 Z"

def hole(ident, y1, y2, fill="#C9B6DA"):
    return (f'<g id="{ident}"><path d="M484 {y1} C496 {y1 - 6} 504 {y1 - 6} 516 {y1} L516 {y2} C504 {y2 + 6} 496 {y2 + 6} 484 {y2} Z" fill="{fill}"/>'
            f'<path d="M484 {y1} C496 {y1 - 6} 504 {y1 - 6} 516 {y1} M484 {y2} C496 {y2 + 6} 504 {y2 + 6} 516 {y2}" fill="none" stroke="#8C3B30" stroke-width="7" stroke-linecap="round"/></g>')

def h4(kind=""):
    o = DEFS + ground(500, 900, 300)
    o += tube("M330 40 L330 262", 76, "ven", "svc") + tube("M960 300 L796 318 M960 404 L796 392", 34, "art", "pvs")
    o += cel(BODY, "wall", "body")
    o += f'<path id="ra" d="{RA}" fill="{BLUE}" stroke="#A9574A" stroke-width="2.5"/><path id="la" d="{LA}" fill="{RED}" stroke="#A9574A" stroke-width="2.5"/>'
    o += f'<path id="rv" d="{RV}" fill="{BLUE}" stroke="#A9574A" stroke-width="2.5"/><path id="lv" d="{LV}" fill="{RED}" stroke="#A9574A" stroke-width="2.5"/>'
    # valves: two leaflets each, hanging from the annulus into the ventricle
    o += (f'<g id="tv"><path {LEAF} d="M214 470 C236 520 270 560 300 584 C290 548 270 508 262 470 Z"/>'
          f'<path {LEAF} d="M466 470 C452 520 430 560 404 586 C410 548 420 508 418 470 Z"/></g>')
    cl = "cleft" in kind
    o += (f'<g id="mv"><path id="mva1" {LEAF} d="M538 470 C548 520 566 556 {588 if cl else 596} 584 C{592 if cl else 600} 548 {594 if cl else 606} 508 {592 if cl else 610} 470 Z"/>'
          f'<path id="mva2" {LEAF} d="M{618 if cl else 610} 470 C{622 if cl else 610} 508 {630 if cl else 612} 548 {640 if cl else 616} 586 C652 560 660 520 664 470 Z"/>'
          f'<path {LEAF} d="M786 470 C772 520 746 560 716 586 C722 548 734 508 734 470 Z"/></g>')
    o += hole("h-sv", 258, 300) + hole("h-sec", 320, 392) + hole("h-pri", 408, 448)
    o += f'<path id="h-vsd" d="M462 530 L540 530 L540 586 L462 586 Z" fill="#C9B6DA"/>'
    o += ('<path id="f-lr" d="M700 330 C620 340 560 356 500 356 C420 356 360 380 330 450 C310 520 320 600 360 680" fill="none" stroke="none"/>'
          '<path id="f-rl" d="M300 330 C380 340 440 356 500 356 C580 356 640 370 680 400" fill="none" stroke="none"/>'
          '<path id="f-mr" d="M650 720 C630 640 616 560 614 490 C612 430 640 380 690 330" fill="none" stroke="none"/>'
          '<path id="f-pri" d="M700 390 C620 410 560 428 500 428 C430 428 380 440 340 470" fill="none" stroke="none"/>')
    return o
