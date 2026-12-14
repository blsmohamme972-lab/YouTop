from sb import *
from atlas import *
from propk import *
from aok import *

V = "190 0 760 1030"
d1 = SVG(V, aorta() + lab("l-t", 716, 330, "tear", AOP["tear_b"]) + lab("l-l", 744, 930, ["left leg:", "no flow"], AOP["feml"]))
d2 = SVG(V, on(aorta(), *FLB, "ao-fl-ill") + lab("l-s", 730, 470, ["stent", "graft"], C(1.9, 28)))

save(27, "Type B dissection with a numb leg", "27", [
 Q("The question. A man with Marfan syndrome has sudden back pain and a numb left leg. CT shows an acute type B dissection. The appropriate therapy?",
   "Marfan syndrome, 35 years old. **Sudden back pain and left leg numbness** for one hour. CT: **acute type B dissection**.", ask="The appropriate therapy?"),
 A("The answer is {reveal}C. {state}An endovascular stent graft.",
   ["Anti-impulse therapy", "Descending aortic replacement", "Endovascular stent graft", "Open fenestration"], 2,
   "**An endovascular stent graft** over the entry tear."),
 DIV,
 D("A false channel that starves the leg",
   "{t}Blood enters the wall beyond the left subclavian artery. {f}The false channel runs down, squeezes the true one, {l}and reaches the left iliac artery: the leg loses its flow. This is malperfusion.",
   d1,
   [beat("#ao-heart", scale=.96, bpm=96), flow("#f-ao-true", color="#D9584A", r=7, count=4, dur=2.4),
    flow("#f-ao-ilr", color="#D9584A", r=6, count=3, dur=1.2), flow("#f-ao-ill", color="#D9584A", r=6, count=3, dur=1.2, until="l"),
    *flon("B", "t", note="A tear beyond the left subclavian artery."), show("#l-t", "t"),
    flow("#f-ao-fl-b", "f", color="#C9B1DE", r=6, count=4, dur=2.2, note="The false channel squeezes the true one."),
    to("#ao-fl-ill", "l", opacity=1, dur=.8), to("#ao-ill", "l", opacity=.35, dur=1.0, at=.4, note="The left leg loses its flow: malperfusion."), show("#l-l", "l", at=.6)]),
 D("Cover the tear",
   "{s}A stent graft is passed up from the groin and opened over the entry tear. {c}The false channel loses its inflow, the true one expands, {p}and flow returns to the leg.",
   d2,
   [to("#ao-ill", opacity=.35, dur=.01), beat("#ao-heart", scale=.96, bpm=96), flow("#f-ao-ilr", color="#D9584A", r=6, count=3, dur=1.2),
    to("#ao-tevar", "s", opacity=1, dur=1.4, note="A stent graft, opened over the entry tear."), show("#l-s", "s", at=.8),
    to("#ao-tear-b", "c", opacity=0, dur=.5), to("#ao-fl-isth, #ao-fl-desc", "c", opacity=0, dur=1.4), to("#ao-fl-abd, #ao-fl-ill", "c", opacity=.25, dur=1.4, at=.4, note="The false channel loses its inflow."),
    to("#ao-ill", "p", opacity=1, dur=1.0), to("#ao-fl-ill", "p", opacity=0, dur=.8), flow("#f-ao-ill", "p", color="#D9584A", r=6, count=3, dur=1.2, note="Flow returns to the leg.")]),
 WN("{a}Anti-impulse therapy alone cannot reopen a compressed lumen. {b}Open replacement carries high mortality and paraplegia. {d}Open fenestration leaves the entry tear open.",
    [W("a", 0, "Cannot reopen a **compressed lumen**."), W("b", 1, "High **mortality** and paraplegia."), W("d", 3, "Leaves the **entry tear** open.")]),
 R("Take home. {a}Type B dissection with malperfusion is complicated. {b}Cover the entry tear. {answer}An endovascular stent graft.",
   [("a", "Type B with malperfusion: **complicated**"), ("b", "**Cover the entry tear**; the true lumen reopens")],
   "**Endovascular stent graft**"),
])
