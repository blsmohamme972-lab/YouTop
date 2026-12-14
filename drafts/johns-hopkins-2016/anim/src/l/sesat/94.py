from sb import *
from atlas import *
from propk import *

DOT = "#34418F"; GY, GH = 660, 240
FW, BK = "M400 680 C420 570 440 470 468 404 C480 350 516 308 566 270", "M566 270 C516 308 480 350 468 404 C440 470 420 570 400 680"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
pv = '<path d="M446 398 C452 414 462 414 469 402 C476 414 486 414 492 404" fill="none" stroke="#F4E9D2" stroke-width="5" stroke-linecap="round"/>'
base = heart("repaired") + pv + fp("f-fw", FW) + fp("f-bk", BK)
d1 = SVG("100 40 820 920", base + '<rect id="slice" x="262" y="500" width="400" height="24" rx="6" fill="#5563B8" fill-opacity=".4" stroke="#5563B8" stroke-width="3"/>'
         + gauge("rvv", 104, GY, 54, GH, "#7E8AD0", "", .06) + lab("l-v", 168, 836, ["RV", "volume"]))
d2 = SVG("100 40 820 920", base + '<circle id="spot" cx="469" cy="402" r="44" fill="none" stroke="#A9690A" stroke-width="9" stroke-dasharray="14 9"/>')

save(94, "Repaired tetralogy with new symptoms", "94", [
 Q("The question. A young woman, repaired for tetralogy as a neonate with her pulmonary valve preserved, is now short of breath. Echo: pulmonary gradient fifty-two. The best next step?",
   "Age 22. Tetralogy repaired as a neonate, **pulmonary valve preserved**. Now **dyspnoea**, RV heave. Echo: gradient **52 mmHg**.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}A cardiac MRI.",
   ["Cardiac MRI", "Pulmonic balloon valvuloplasty", "Right heart catheterization", "Transesophageal echocardiogram"], 0,
   "**Cardiac MRI** comes next."),
 DIV,
 D("Measuring the right ventricle",
   "{e}Echo sees the right ventricle poorly: it wraps around the heart, behind the sternum. {s}MRI cuts it into slices and adds them up: {v}true volumes, and a true ejection fraction. {r}It also measures how much blood leaks back.",
   d1,
   [pulse("#rv", "e", times=2, note="Echo sees the right ventricle poorly."),
    show("#slice", "s"), to("#slice", "s", y=290, dur=3.0, ease="none"), to("#rvvf", "s", attr=gset(GY, GH, .82), dur=3.0, ease="none", note="MRI: slice by slice, the volumes add up."),
    note("True volumes and ejection fraction.", "v"),
    flow("#f-bk", "r", color="#7A2B33", r=7, count=3, dur=1.5, note="And how much blood leaks back.")],
   hidden=["#opatch"]),
 D("Where is the narrowing",
   "{w}And it shows exactly where the narrowing lies: {a}at the valve, {o}in the outflow tract, {b}or in the branch pulmonary arteries. {d}Those answers decide between a balloon, an operation, or watching.",
   d2,
   [flow("#f-fw", color=DOT, r=7, count=2, dur=1.5),
    show("#spot", "a", note="At the valve?"),
    to("#spot", "o", x=-26, y=62, dur=.5, note="In the outflow tract?"),
    to("#spot", "b", x=-140, y=-168, dur=.6), to("#spot", "b", x=206, y=-176, dur=.7, at=1.2, note="In the branch pulmonary arteries?"),
    note("That decides: balloon, surgery or waiting.", "d")],
   hidden=["#opatch"]),
 WN("{c}Right heart catheterisation {d}and transoesophageal echo add less than MRI. {b}Balloon valvuloplasty waits until the anatomy is known.",
    [W("c", 2, "Adds **less** than MRI."), W("d", 3, "Sees the right ventricle **no better**."), W("b", 1, "Not before the **anatomy is known**.")]),
 R("Take home. {a}Repaired tetralogy with new symptoms: {b}measure the right ventricle and map the outflow first. {answer}Cardiac MRI.",
   [("a", "Repaired tetralogy, **new symptoms**"), ("b", "Measure the **right ventricle**; map the outflow")],
   "**Cardiac MRI**"),
])
