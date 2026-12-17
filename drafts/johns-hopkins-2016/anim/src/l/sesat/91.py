from sb import *
from atlas import *
from cabgk import *
from propk import *

an = SVG("0 -70 1000 680", artery_long("normal") + txt(500, -16, "1 cm", cls="big", ident="l-an"))
x, y, _ = at(COR["cx"], .14)
heart = SVG("0 0 1000 950", heart_front() + f'<g id="an">{vol(ring(round(x), round(y), 17), "art", sw=3)}</g>' + stenosis("lad", .25, "tight") + stenosis("cx", .5, "tight") + stenosis("rca", .35, "tight")
            + graft("lima") + graft("ao-om") + graft("ao-rca") + lab("l-a", 820, 330, ["aneurysm"], (round(x), round(y))))

save(91, "Coronary aneurysm at CABG", "91", [
 Q("The question. A man of seventy-two with triple-vessel disease is referred for bypass surgery. His angiogram also shows a one centimetre aneurysm of the proximal circumflex artery. What is the best next step?",
   "Triple-vessel disease, referred for CABG. Also a **1.0 cm aneurysm** of the proximal circumflex.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Bypass surgery, with no intervention on the aneurysm.",
   ["CABG, then a covered stent for the aneurysm", "CABG with ligation of the circumflex on both sides of it", "CABG with no intervention on the aneurysm", "Angioplasty of all three vessels with a covered stent"], 2,
   "CABG, and **leave the aneurysm alone**."),
 DIV,
 D("A small coronary aneurysm",
   "{a}An atherosclerotic wall weakens and bulges. {s}At one centimetre such an aneurysm rarely ruptures. {b}Larger, growing ones, or those that fill with clot and embolise, are the ones to treat.",
   an,
   [flow("#f-al", count=6, dur=2.2, r=8, color="#D9584A"), *along_go("normal", "aneurysm", "a", dur=1.6), show("#l-an", at=1.2, note="The wall weakens and bulges."),
    note("At 1 cm it rarely ruptures.", "s"), note("Treat the large, the growing, the embolising.", "b")]),
 D("Graft beyond it",
   "{t}The three stenoses are the real problem. {g}Grafts beyond them restore flow to each territory, the circumflex included. {l}Ligating or covering the aneurysm adds risk without proven benefit.",
   heart,
   [to("#laa", opacity=.25, dur=.01), show("#st-lad, #st-cx, #st-rca", "t", pop=True, stagger=.2), *sew("lima", "g"), *sew("ao-om", at=.9), *sew("ao-rca", at=.9),
    show("#l-a", "l"), pulse("#an", times=2, note="Leave it: treating it adds risk, not benefit.")]),
 WN("{a}A covered stent, {b}ligation or {c}a catheter treatment of everything adds risk without proven benefit.",
    [W("a", 0, "Adds risk, **no proven benefit**."), W("b", 1, "Ligation is **not needed** for a small one."), W("c", 3, "Three-vessel disease needs **CABG**.")]),
 R("Take home. {a}Small coronary aneurysms rarely rupture. {b}Treat the large, growing or embolising ones. {answer}Bypass grafting, and leave the aneurysm alone.",
   [("a", "Small aneurysm: **rarely ruptures**"), ("b", "Treat if **large, growing or embolising**")],
   "CABG with **no intervention** on the aneurysm"),
])
