from sb import *
from atlas import *
from propk import *
from rootk import *
from aok import on

LC, RC = "M372 640 C380 564 420 540 446 580", "M528 640 C520 564 480 540 454 580"
LPIN, RPIN = "M372 640 C374 600 376 560 380 500", "M528 640 C538 600 540 560 532 500"
TLC, TLO = "M388 552 C406 560 430 584 442 610", "M388 552 C394 528 398 500 400 474"
TRC, TRO = "M496 552 C478 560 454 584 442 610", "M496 552 C490 528 486 500 484 474"
FX0, FX1, FY0, FY1 = 384, 500, 470, 690; FC = (FX0 + FX1) / 2
def mesh(x0, y0, x1, y1, w, n=8):
    a, b = [], []
    for k in range(n + 1):
        f = k / n; x = x0 + (x1 - x0) * f; y = y0 + (y1 - y0) * f; s = (w / 2 - 4) * (1 if k % 2 else -1); a.append(f"{x + s:.0f} {y:.0f}"); b.append(f"{x - s:.0f} {y:.0f}")
    return "".join(f'<path d="M{" L".join(p)}" fill="none" stroke="#5F6670" stroke-width="4" stroke-linejoin="round"/>' for p in (a, b))
frame = (f'<g id="frame" opacity="0"><rect x="{FX0}" y="{FY0}" width="{FX1 - FX0}" height="{FY1 - FY0}" fill="#FBF9F4" fill-opacity=".3"/>' + mesh(FC, FY0, FC, FY1, FX1 - FX0)
         + f'<path d="M{FX0} {FY0} L{FX0} {FY1} M{FX1} {FY0} L{FX1} {FY1}" stroke="#5F6670" stroke-width="5" fill="none" stroke-linecap="round"/>' + leaf("tvL", TLC, 7) + leaf("tvR", TRC, 7) + '</g>')
nod = lambda i, x, y: f'<circle id="{i}" cx="{x}" cy="{y}" r="13" fill="#F1E3A6" stroke="#A8935F" stroke-width="3"/>'
pvl = '<path id="f-pvl" d="M556 486 C534 512 510 540 507 590 C505 640 506 700 486 820" fill="none" stroke="none"/>'
gap = lab("l-gap", 640, 700, "gap", (513, 630))
d1 = SVG(VB_RK, aroot("normal") + frame + nod("nodL", 402, 566) + nod("nodR", 498, 566) + pvl + gap)
d2 = SVG(VB_RK, on(aroot("normal").replace(LC, LPIN).replace(RC, RPIN) + frame, "frame") + nod("nodL", 378, 580) + nod("nodR", 527, 578) + pvl + gap
         + '<rect id="skirtR" x="500" y="592" width="5" height="62" rx="2.5" fill="#EADFC6" stroke="#8C7A46" stroke-width="2.5"/>')
LEAK = "#A32E22"

save(90, "Transcatheter or surgical aortic valve", "90", [
 Q("The question. A woman of eighty, at intermediate risk, has severe symptomatic aortic stenosis. Compared with surgical valve replacement, the transcatheter valve has a higher rate of what?",
   "Age 80, intermediate risk, severe symptomatic aortic stenosis. **Transcatheter** compared with **surgical** valve replacement.", ask="TAVR has a higher rate of?"),
 A("The answer is {reveal}D. {state}Significant leak around the valve.",
   ["Acute kidney injury", "Major life-threatening bleeding", "Postoperative atrial fibrillation", "Significant perivalvular leak"], 3,
   "**Significant paravalvular leak**."),
 DIV,
 D("Pressed in, not sewn in",
   "{c}Surgery cuts out the calcified valve and sews a new one to a clean annulus. {x}A transcatheter valve is only pressed outwards, against the old leaflets and their calcium. {g}Where a nodule holds the frame off the wall, a gap remains, {l}and blood leaks back around the valve.",
   d1,
   [to("#frame", scaleX=.22, svgOrigin="442 580", dur=.01),
    pulse("#nodL, #nodR", "c", times=2, note="Surgery: valve cut out, a new one sewn in."),
    to("#frame", "x", opacity=1, dur=.3), to("#frame", "x", scaleX=1, svgOrigin="442 580", dur=1.4, at=.2),
    to("#rk-L path", "x", attr={"d": LPIN}, dur=1.4, at=.2), to("#rk-R path", "x", attr={"d": RPIN}, dur=1.4, at=.2), to("#nodL", "x", x=-24, y=14, dur=1.4, at=.2),
    to("#nodR", "x", x=29, y=12, dur=1.4, at=.2, note="TAVR: pressed against leaflets and calcium."),
    loop("#tvL path", "g", attr={"d": TLO}, dur=.45), loop("#tvR path", "g", attr={"d": TRO}, dur=.45), show("#l-gap", "g", note="A nodule holds the frame off: a gap."),
    flow("#f-pvl", "l", color=LEAK, r=5, count=4, dur=1.4, note="Blood leaks back around the valve.")]),
 D("A leak that matters",
   "{m}This matters: even a moderate leak is linked to more late deaths. {s}Newer valves carry an outer skirt that swells into the gaps: {r}the leak is smaller, but not gone.",
   d2,
   [loop("#tvL path", attr={"d": TLO}, dur=.45), loop("#tvR path", attr={"d": TRO}, dur=.45), flow("#f-pvl", color=LEAK, r=5, count=4, dur=1.4, until="s"),
    note("Even a moderate leak: more late deaths.", "m"),
    to("#skirtR", "s", attr={"width": 22}, dur=1.2, note="Newer valves: an outer skirt fills the gap."),
    flow("#f-pvl", "r", color=LEAK, r=3, count=1, dur=1.9, note="A smaller leak, but not gone.")]),
 WN("{a}Kidney injury, {b}major bleeding {c}and new atrial fibrillation are all commoner after surgery, not after the transcatheter valve.",
    [W("a", 0, "Commoner after **surgery**."), W("b", 1, "Far commoner after **open surgery**."), W("c", 2, "Also commoner after **surgery**.")]),
 R("Take home. {a}A transcatheter valve is pressed in, not sewn in. {b}Its price is leak around the valve. {answer}Significant paravalvular leak.",
   [("a", "TAVR is **pressed in**, not sewn in"), ("b", "Its price: **leak around the valve**")],
   "**Significant paravalvular leak**"),
])
