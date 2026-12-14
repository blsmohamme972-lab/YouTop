from sb import *
from atlas import *
from propk import *

DOT = "#34418F"
FW, BK = "M400 680 C420 570 440 470 468 404 C480 350 516 308 566 270", "M566 270 C516 308 480 350 468 404 C440 470 420 570 400 680"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
zap = ('<g id="zap"><path d="M372 520 L404 548 L384 562 L420 602" fill="none" stroke="#6B4A08" stroke-width="15" stroke-linecap="round" stroke-linejoin="round"/>'
       '<path d="M372 520 L404 548 L384 562 L420 602" fill="none" stroke="#F4C542" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></g>')
d1 = SVG("100 40 990 920", heart("repaired") + fp("f-fw", FW) + fp("f-bk", BK) + zap
         + lab("l-pt", 936, 330, ["patch:", "no valve"], (503, 334)) + lab("l-st", 936, 520, ["narrowing:", "54 mmHg"], (456, 424)))
box = lambda x, y, w, h, col=LINE, fill=PAPER: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{fill}" stroke="{col}" stroke-width="5"/>'
card = lambda i, x, a, b: f'<g id="{i}">' + box(x, 480, 300, 200) + txt(x + 150, 566, a) + txt(x + 150, 610, b) + '</g>'
d2 = SVG("0 60 1000 700", '<g id="hospA">' + box(40, 120, 300, 170) + txt(190, 190, "community") + txt(190, 232, "hospital") + '</g>'
         + '<g id="hospB">' + box(640, 120, 320, 170, GOOD, "#E8F3EE") + txt(800, 190, "congenital") + txt(800, 232, "heart centre") + '</g>'
         + f'<path d="M356 205 L616 205 M596 185 L620 205 L596 225" fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
         + f'<path id="tree" d="M800 290 L800 385 M180 385 L820 385 M180 385 L180 480 M500 385 L500 480 M820 385 L820 480" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
         + card("cardA", 30, "cardiac MRI:", "volumes, anatomy") + card("cardB", 350, "arrhythmia", "study") + card("cardC", 670, "new valve, and", "rhythm surgery")
         + person(390, 332, "walker", "ven", 150))

save(93, "Repaired tetralogy, in trouble far from its surgeons", "93", [
 Q("The question. A man repaired for tetralogy in childhood has ventricular tachycardia at a community hospital. Echo shows outflow stenosis and severe pulmonary regurgitation. The next best step?",
   "Age 28. Tetralogy repaired at 5; **lost to follow-up**; operative report missing. Now **non-sustained VT**. Echo: gradient 54 mmHg, **severe pulmonary regurgitation**.", ask="The next best step?"),
 A("The answer is {reveal}D. {state}Refer him to a centre with congenital cardiac expertise.",
   ["Consult electrophysiology", "Obtain a cardiac MRI", "Perform a pulmonary valve replacement with a mechanical valve", "Refer to a center with congenital cardiac expertise"], 3,
   "**Refer** to a congenital heart centre."),
 DIV,
 D("What the old repair left behind",
   "{p}His repair opened the outflow with a patch and left no pulmonary valve: {b}blood falls back with every beat. {s}A residual narrowing adds pressure. {v}The stretched, scarred ventricle now fires ventricular tachycardia.",
   d1,
   [flow("#f-fw", color=DOT, r=7, count=2, dur=1.5),
    pulse("#opatch", "p", times=2), show("#l-pt", "p", note="A patch opened the outflow: no valve."),
    flow("#f-bk", "b", color="#7A2B33", r=7, count=3, dur=1.5, note="Blood falls back with every beat."),
    show("#l-st", "s", note="A residual narrowing adds pressure."),
    show("#zap", "v"), loop("#zap", "v", opacity=.25, dur=.22), note("A stretched, scarred ventricle: VT.", "v")]),
 D("One team for the whole problem",
   "{c}Such a heart belongs in a centre with adult congenital expertise. {m}There MRI defines the anatomy, {e}the arrhythmia is studied, {o}and one planned operation follows: a new pulmonary valve, often with arrhythmia surgery.",
   d2,
   [to("#walker", "c", x=190, dur=2.6, ease="none", note="Refer: adult congenital expertise."), pulse("#hospB", "c", times=2, at=2.6),
    show("#tree", "m"), show("#cardA", "m", note="MRI defines the anatomy and the ventricle."),
    show("#cardB", "e", note="The arrhythmia is studied."),
    show("#cardC", "o", note="One planned operation, by a team that knows.")]),
 WN("{b}An MRI, {a}or an electrophysiology consult, is only one piece of that care. {c}And a mechanical valve is a poor choice in the pulmonary position.",
    [W("b", 1, "Only **one piece** of the assessment."), W("a", 0, "The arrhythmia is **not the whole problem**."), W("c", 2, "A **poor choice** in the pulmonary position.")]),
 R("Take home. {a}Repaired congenital disease, in trouble as an adult, {b}goes to a congenital centre, whole. {answer}Refer to congenital cardiac expertise.",
   [("a", "Repaired tetralogy, **new trouble** as an adult"), ("b", "The whole problem: **congenital centre**")],
   "**Refer to congenital cardiac expertise**"),
])
