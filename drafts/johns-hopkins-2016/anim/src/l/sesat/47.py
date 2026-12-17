from sb import *
from atlas import *
from cabgk import *
from propk import *

hs = SVG("100 40 820 920", heart() + pivsd())
kd = SVG("60 120 900 760", kidney() + gauge("pf", 590, 220, 100, 320, PAL["art"][1], "", 1.0) + txt(640, 596, "flow") + gauge("cr", 780, 220, 100, 320, "#6F6A60", "", .14) + txt(830, 596, "creatinine"))

save(47, "Post-infarction VSD", "47", [
 Q("The question. A woman of seventy-five, five days after a right coronary occlusion, is in shock with a post-infarction ventricular septal defect. What is the strongest predictor of her mortality?",
   "Age 75, **shock** five days after an RCA occlusion. Echo: a **post-infarction VSD**.", ask="The strongest predictor of mortality?"),
 A("The answer is {reveal}C. {state}Renal function is the strongest predictor of death.",
   ["Age", "Gender", "Renal function", "Shunt fraction"], 2,
   "**Renal function** is the strongest predictor of mortality."),
 DIV,
 D("A hole in the septum",
   "{r}The dead septum ruptures. {s}With every beat blood crosses from the left ventricle to the right, {l}so less goes forward to the body, and the lungs flood.",
   hs,
   [show("#vsd", "r", pop=True), pulse("#vsd", at=.5, times=2), flow("#f-vsd", "s", color="#D9584A", r=8, count=6, dur=1.4, note="Left to right, with every beat."),
    note("Less flow to the organs; the lungs flood.", "l")]),
 D("The kidneys keep the score",
   "{k}The kidneys show how long and how deeply the organs have gone without flow. {c}Once they fail, that damage is carried through the operation and after it. {e}So support the circulation early, with a balloon pump or ECMO, before they do.",
   kd,
   [to("#pff", "k", attr=gset(220, 320, .3), dur=1.5), to("#kid", opacity=.5, dur=1.5, note="Low flow, for hours or days."),
    to("#crf", "c", attr=gset(220, 320, .86), dur=1.5, note="Kidney failure: the damage is carried on."),
    to("#pff", "e", attr=gset(220, 320, .8), dur=1.4), to("#kid", opacity=1, dur=1.4, note="Support early: balloon pump or ECMO.")]),
 WN("{a}Age, {b}sex and {c}the size of the shunt matter less once shock has set in.",
    [W("a", 0, "Matters **less** once shock has set in."), W("b", 1, "Not a strong predictor."), W("c", 3, "The shunt's size matters **less** than its effect.")]),
 R("Take home. {a}Kidney failure measures the depth of the shock. {b}Restore flow before the kidneys fail. {answer}Renal function.",
   [("a", "Kidney failure = **depth of the shock**"), ("b", "Support **early**, before the kidneys fail")],
   "**Renal function**"),
])
