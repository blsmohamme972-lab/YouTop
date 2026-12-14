from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 950", heart_front() + graft("lima") + graft("ao-seq") + graft("ao-pda") + pill("asp", 100, 130, "tab", "neu") + txt(100, 216, "aspirin", ident="t-asp"))
day = SVG("0 40 1000 780", txt(205, 110, "chest drain") + gauge("dr", 150, 140, 110, 300, PAL["art"][2], "", .5) + txt(205, 492, "70 mL / h", ident="t-dr")
          + pill("asp", 640, 280, "tab", "neu") + txt(640, 372, "aspirin") + span("ok", 110, 305, 630, "good", "give aspirin", sw=30)
          + timeline("tl", 110, 720, 780, [(0, "ICU", ""), (.25, "6 hours", ""), (1, "24 hours", "")]))

save(73, "Aspirin after CABG", "73", [
 Q("The question. A man has just had urgent on-pump bypass surgery with a mammary artery and three vein grafts. In the first two hours his chest tubes drain seventy millilitres an hour. What is the best antiplatelet strategy?",
   "Urgent on-pump CABG: LIMA and **three vein grafts**. Chest tube output **70 mL an hour** for two hours.", ask="The best antiplatelet strategy?"),
 A("The answer is {reveal}A. {state}Give aspirin within six hours of arrival in the intensive care unit.",
   ["Aspirin within 6 hours of arrival in the ICU", "Dual antiplatelet therapy from 48 hours", "Load 300 mg of clopidogrel on arrival", "Start aspirin 24 hours after surgery"], 0,
   "**Aspirin within 6 hours** of arrival in the ICU."),
 DIV,
 D("Vein grafts need aspirin early",
   "{v}Three new vein grafts. {p}Platelets begin to settle on them within hours, {a}and early aspirin keeps them open: fewer deaths, infarctions and strokes.",
   heart,
   [flow("#f-g-ao-seq", "v", color="#D9584A", r=6), flow("#f-g-ao-pda", color="#D9584A", r=6), flow("#f-g-lima", color="#D9584A", r=6),
    pulse("#g-ao-seq-a, #g-ao-seq-a1, #g-ao-pda-a", "p", times=2, note="Platelets settle on a new vein graft within hours."),
    show("#asp, #t-asp", "a", pop=True, note="Early aspirin: fewer deaths, infarctions, strokes.")]),
 D("The first day",
   "{d}Seventy millilitres an hour is modest drainage and does not forbid it. {s}Give aspirin within six hours. {l}At twenty-four hours, much of the benefit for the vein grafts is lost.",
   day,
   [to("#drf", "d", attr=gset(140, 300, .2), dur=1.2, note="70 mL an hour: modest."),
    drw("#ok", "s", dur=1.0), show("#ok-x"), to("#tl-m", x=195, dur=1.2), pulse("#asp", at=.6, times=2),
    to("#tl-m", "l", x=780, dur=1.6), to("#asp", opacity=.3, dur=1.2, note="At 24 hours the benefit is largely lost.")]),
 WN("{a}A second drug comes later, when bleeding has settled. {b}A clopidogrel load on arrival invites bleeding. {c}Aspirin at twenty-four hours is too late.",
    [W("a", 1, "A second drug comes **later**."), W("b", 2, "A load on arrival: **bleeding**."), W("c", 3, "**Too late** for the vein grafts.")]),
 R("Take home. {a}Early aspirin protects vein grafts. {b}Modest drainage does not delay it. {answer}Aspirin within six hours.",
   [("a", "Early aspirin: **vein grafts stay open**"), ("b", "Modest drainage does **not** delay it")],
   "**Aspirin within 6 hours** of arrival in the ICU"),
])
