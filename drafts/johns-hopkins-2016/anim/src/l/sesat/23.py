from sb import *
from atlas import *
from propk import *
from aok import *

base = lambda: on(aorta(brain=True), *FLA, "ao-eff")
dis = SVG(VB_AO, base() + lab("l-in", 384, 262, "innominate", AOP["inn"], anchor="end") + lab("l-ax", 196, 92, ["right", "axillary"], AOP["ax"], frm=(262, 132)))
plan = SVG(VB_AO, on(base(), "ao-fl-inn", "ao-fl-rsc") + lab("l-f", 540, 960, ["femoral", "artery"], AOP["feml"], anchor="end") + txt(206, 880, "18 °C", cls="big", anchor="start", ident="t-c"))

save(23, "Where to cannulate a dissected aorta", "23", [
 Q("The question. A type A dissection with tamponade. The innominate artery arises from the false lumen, and the right axillary artery is found dissected. The best cannulation and brain protection?",
   "Acute **type A dissection** to the iliac bifurcation; pericardial effusion with contrast. Cool right arm: **innominate artery from the false lumen**. At operation: **the axillary artery is dissected**.", ask="The best management option?"),
 A("The answer is {reveal}B. {state}Femoral artery cannulation, deep hypothermic arrest, and retrograde cerebral perfusion.",
   ["Central aortic cannulation with DHCA and retrograde cerebral perfusion", "Femoral artery cannulation with DHCA and retrograde cerebral perfusion", "Left axillary cannulation, moderate hypothermic arrest, antegrade cerebral perfusion", "Right axillary artery cannulation with DHCA and retrograde cerebral perfusion"], 1,
   "**Femoral cannulation**, deep hypothermic arrest, **retrograde cerebral perfusion**."),
 DIV,
 D("The usual route is torn",
   "{d}The false channel runs from the root to the iliac arteries. {i}It feeds the innominate artery, {x}and the right axillary artery, the usual choice, is dissected too.",
   dis,
   [beat("#ao-heart", scale=.97, bpm=104), flow("#f-ao-fl-a", "d", color="#C9B1DE", r=6, count=5, dur=2.6, note="A false channel from the root to the iliacs."),
    to("#ao-fl-inn", "i", opacity=1, dur=.8, note="It feeds the innominate artery."), show("#l-in", "i"),
    to("#ao-fl-rsc", "x", opacity=1, dur=.8, note="The right axillary artery is dissected too."), show("#l-ax", "x")]),
 D("Femoral inflow, the brain from behind",
   "{f}So the cannula goes into the femoral artery. {c}The patient is cooled deeply and the circulation stopped. {r}The brain is perfused backwards through the superior vena cava, away from the torn vessels.",
   plan,
   [beat("#ao-heart", scale=.97, bpm=104, until="c"), show("#ao-can-fem", "f"), show("#l-f", "f"), flow("#f-ao-fem", "f", at=.4, color="#D9584A", r=7, count=5, dur=2.4, note="Arterial inflow through the femoral artery."),
    show("#t-c", "c", note="Deep hypothermia, then circulatory arrest."),
    show("#ao-svc", "r"), show("#ao-can-rcp", "r", at=.4), flow("#f-ao-rcp", "r", at=.8, color="#D9584A", r=6, count=5, dur=2.2, note="Retrograde cerebral perfusion via the SVC."),
    pulse("#ao-brain", "r", at=2.0, times=2)]),
 WN("{a}Cannulating a leaking aorta in tamponade is dangerous. {c}Left axillary flow may not reach a brain fed by the false lumen. {d}The right axillary artery is dissected.",
    [W("a", 0, "A leaking aorta with **tamponade**: dangerous."), W("c", 2, "May **not reach** the brain."), W("d", 3, "That artery is **dissected**.")]),
 R("Take home. {a}Axillary and innominate dissected: go femoral. {b}Protect the brain through the veins. {answer}Femoral cannulation, deep arrest, retrograde perfusion.",
   [("a", "Axillary and innominate dissected: **femoral inflow**"), ("b", "Brain: **retrograde perfusion** through the SVC")],
   "**Femoral cannulation, DHCA, retrograde cerebral perfusion**"),
])
