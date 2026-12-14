from sb import *
from atlas import *
from propk import *
import parts

RED = "#D9584A"; GY, GH = 110, 420
F = lambda p: (p - 50) / 80
ty = lambda p: GY + 6 + (GH - 12) * (1 - F(p))
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
GYR = "".join(f'<path d="{d}" fill="none" stroke="#B5645A" stroke-width="7" stroke-linecap="round" opacity=".6"/>' for d in (
    "M320 330 C360 290 400 330 440 290 C470 260 520 300 560 260", "M300 420 C350 390 380 440 430 400 C480 360 520 420 580 370 C620 340 680 380 720 340", "M380 500 C420 470 470 520 520 480 C570 440 620 500 680 450"))
AT, AA, AB, AC = "M658 560 C658 500 652 440 630 392", "M630 392 C600 340 556 306 508 292", "M630 392 C650 330 700 288 752 266", "M642 440 C708 432 770 414 812 384"
tick = lambda p: f'<path d="M96 {ty(p):.0f} L80 {ty(p):.0f}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(70, ty(p) + 12, str(p), anchor="end")
def row(i, y, s):
    return (f'<g id="{i}"><rect x="680" y="{y - 36}" width="46" height="46" rx="10" fill="{PAPER}" stroke="{LINE}" stroke-width="4"/>'
            f'<path d="M690 {y - 12} L700 {y - 1} L718 {y - 26}" fill="none" stroke="{GOOD}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>' + txt(744, y, s, anchor="start") + '</g>')
pump = ('<g id="pump"><circle cx="300" cy="620" r="42" fill="#D9DDE2" stroke="#4E545B" stroke-width="6"/>'
        '<g id="rotor"><path d="M300 620 L300 588 M300 620 L328 636 M300 620 L272 636" stroke="#4E545B" stroke-width="7" stroke-linecap="round" fill="none"/></g>'
        '<circle cx="300" cy="620" r="8" fill="#4E545B"/></g>')
SPIN = dict(rotation=360, svgOrigin="300 620", repeat=90, dur=.7, ease="none")
def pic(p, strain):
    o = tube("M342 620 L600 620 C640 620 658 600 658 560", 16, "art") + pump + txt(300, 710, "pump")
    o += '<g transform="translate(200 -90) scale(.9)">' + vol(parts.BRAIN, "atr", "brn", lx=.35, ly=.25) + GYR + '</g>'
    o += f'<path id="strain" d="{AT} {AA} {AB} {AC}" fill="none" stroke="#E8472A" stroke-width="30" stroke-linecap="round" opacity="{strain}"/>'
    o += tube(AT, 14, "art") + tube(AA, 11, "art") + tube(AB, 11, "art") + tube(AC, 10, "art")
    o += '<ellipse id="isc" cx="792" cy="240" rx="68" ry="48" fill="#7F8CA8" opacity="0"/>'
    o += '<g id="bleed"><ellipse cx="498" cy="284" rx="40" ry="30" fill="#9E1F1A"/><circle cx="462" cy="302" r="15" fill="#9E1F1A"/><circle cx="532" cy="262" r="13" fill="#9E1F1A"/></g>'
    o += '<circle id="clot" cx="658" cy="540" r="9" fill="#2E2022"/>'
    o += '<g id="gmap">' + gauge("map", 100, GY, 70, GH, RED, "", F(p)) + tick(60) + tick(120) + '</g>' + txt(135, GY + GH + 54, "MAP", "big")
    o += f'<g id="l90"><path d="M76 {ty(90):.0f} L196 {ty(90):.0f}" stroke="{BAD}" stroke-width="6" stroke-linecap="round" stroke-dasharray="12 9"/>' + txt(70, ty(90) + 12, "90", anchor="end", style=f"fill:{BAD}") + '</g>'
    o += '<g id="drug">' + pill("pl", 300, 298, "cap", "ven", "neu", s=1.2) + txt(246, 372, "lower the", anchor="start") + txt(246, 412, "pressure", anchor="start") + '</g>'
    o += row("rowA", 596, "INR 2 to 3") + row("rowB", 664, "aspirin")
    o += fp("f-in", "M342 620 L600 620 C640 620 658 600 658 560 C658 500 652 440 630 392")
    return SVG("0 40 960 700", o)
d1, d2 = pic(84, 0), pic(105, .4)

save(116, "Preventing stroke on an assist device", "116", [
 Q("The question. A woman on a durable left ventricular assist device takes aspirin and has a therapeutic INR. Her mean arterial pressure is one hundred and five. The most impactful way to prevent stroke?",
   "Durable LVAD. INR 2.75 on full-dose aspirin. **MAP 105 mmHg**. Echo: the aortic valve stays closed.", ask="The most impactful way to prevent stroke?"),
 A("The answer is {reveal}B. {state}Keep the mean arterial pressure below ninety.",
   ["Initiate dual antiplatelet therapy", "Maintain goal MAP below 90 mmHg", "Reduce INR goal to 1.5-2.5", "Titrate VAD speed to allow aortic valve opening"], 1,
   "Keep the **MAP below 90 mmHg**."),
 DIV,
 D("Pressure is what breaks vessels",
   "{c}A continuous-flow pump gives a steady pressure, read as a mean. {h}When it runs high, small brain arteries can burst, {i}and clots are driven into the brain: {b}both kinds of stroke rise with the pressure.",
   d1,
   [to("#rotor", **SPIN), flow("#f-in", color=RED, r=6, count=4, dur=2.6),
    pulse("#gmap", "c", times=1, note="The pump gives a steady mean pressure."),
    to("#mapf", "h", attr=gset(GY, GH, F(105)), dur=1.4), to("#strain", "h", opacity=.4, dur=1.2),
    show("#bleed", "h", at=1.5, note="High pressure: small arteries can burst,"),
    show("#clot", "i"), to("#clot", "i", x=-28, y=-148, dur=.7, ease="none"), to("#clot", "i", x=21, y=-226, dur=.5, ease="none", at=.7), to("#clot", "i", x=94, y=-274, dur=.5, ease="none", at=1.2),
    to("#isc", "i", opacity=.6, dur=1.2, at=1.7, note="and clots are driven into the brain."),
    pulse("#bleed", "b", times=2, note="Both kinds of stroke rise with pressure.")],
   hidden=["#drug", "#rowA", "#rowB"]),
 D("Below ninety",
   "{d}Blood pressure drugs bring the mean under ninety: {r}the strongest modifiable protection against stroke. {a}Her INR and her aspirin are already right.",
   d2,
   [to("#rotor", **SPIN), flow("#f-in", color=RED, r=6, count=4, dur=2.6),
    show("#drug", "d"), to("#mapf", "d", attr=gset(GY, GH, F(84)), fill=GOOD, dur=1.8, at=.5), to("#strain", "d", opacity=0, dur=1.6, at=.8, note="Bring the mean under ninety:"),
    pulse("#l90", "r", times=2, note="the strongest protection against stroke."),
    show("#rowA", "a"), show("#rowB", "a", at=.5, note="INR and aspirin are already right.")],
   hidden=["#bleed", "#clot"]),
 WN("{c}A lower INR invites pump thrombosis. {a}A second antiplatelet adds bleeding. {d}Opening the aortic valve by slowing the pump does not protect like pressure control.",
    [W("c", 2, "Invites **pump thrombosis**."), W("a", 0, "Adds **bleeding**."), W("d", 3, "Protects less than **pressure control**.")]),
 R("Take home. {a}On a pump, high pressure is the strongest modifiable cause of stroke. {b}Treat it. {answer}Keep the mean below ninety.",
   [("a", "On a pump: **pressure drives stroke**"), ("b", "Treat the **blood pressure**")],
   "**MAP below 90 mmHg**"),
])
