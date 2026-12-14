from sb import *
from atlas import *
from propk import *
from rootk import *

cal = lambda i, x0, x1, y: f'<g id="{i}" opacity="0"><path d="M{x0} {y} L{x1} {y} M{x0} {y - 20} L{x0} {y + 20} M{x1} {y - 20} L{x1} {y + 20}" stroke="#FBF9F4" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{x0} {y} L{x1} {y} M{x0} {y - 20} L{x0} {y + 20} M{x1} {y - 20} L{x1} {y + 20}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
ZX = 900; zy = lambda z: 760 - z * 140
zbar = (f'<rect x="{ZX - 15}" y="{zy(4)}" width="30" height="{zy(3) - zy(4)}" fill="{BAD}"/><rect x="{ZX - 15}" y="{zy(3)}" width="30" height="{zy(2) - zy(3)}" fill="{AMB}"/><rect x="{ZX - 15}" y="{zy(2)}" width="30" height="{zy(0) - zy(2)}" fill="#B9BEC6"/>'
        + "".join(f'<path d="M{ZX - 26} {zy(z)} L{ZX + 26} {zy(z)}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(ZX + 44, zy(z) + 12, s, anchor="start") for z, s in ((0, "0"), (2, "2"), (3, "3"), (4, "4")))
        + txt(ZX, zy(4) - 44, "Z-score") + f'<g id="zmark"><circle cx="{ZX}" cy="{zy(0)}" r="22" fill="{PAPER}" stroke="{INK}" stroke-width="8"/></g>')
d1 = SVG("60 80 960 860", aroot("normal") + cal("calA", 262, 638, 520) + txt(450, 498, "4.5 cm", ident="t-d") + zbar)
bx = lambda i, y, s: f'<g id="{i}"><rect x="490" y="{y}" width="470" height="110" rx="18" fill="{PAPER}" stroke="{LINE}" stroke-width="5"/>' + txt(725, y + 67, s) + '</g>'
YS = (70, 240, 410, 580)
ghent = (f'<g id="rootbox"><rect x="50" y="300" width="330" height="140" rx="18" fill="#FBE9E4" stroke="{BAD}" stroke-width="6"/>' + txt(215, 358, "dilated") + txt(215, 402, "aortic root") + '</g>'
         + txt(432, 386, "+", "big")
         + f'<path id="bracket" d="M462 370 L476 370 M476 125 L476 635 M476 125 L490 125 M476 295 L490 295 M476 465 L490 465 M476 635 L490 635" fill="none" stroke="{LINE}" stroke-width="5" stroke-linecap="round"/>'
         + bx("boxA", YS[0], "lens dislocation") + bx("boxB", YS[1], "FBN1 mutation") + bx("boxC", YS[2], "systemic score 7 or more") + bx("boxD", YS[3], "family history of Marfan")
         + f'<rect id="ring" x="482" y="62" width="486" height="126" rx="24" fill="none" stroke="{AMB}" stroke-width="9"/>'
         + f'<rect id="okring" x="482" y="572" width="486" height="126" rx="24" fill="none" stroke="{GOOD}" stroke-width="11"/>'
         + txt(215, 520, "= Marfan syndrome", ident="t-eq"))
d2 = SVG("0 20 1000 720", ghent)

save(87, "Confirming Marfan syndrome", "87", [
 Q("The question. A girl of seventeen is evaluated for Marfan syndrome. Which finding best confirms the diagnosis?",
   "A 17-year-old is evaluated for **Marfan syndrome**.", ask="Which finding best confirms it?"),
 A("The answer is {reveal}B. {state}A family history of Marfan syndrome, with a root Z-score of three point five.",
   ["Bifid uvula and blue/gray appearance of the whites of the eyes", "Family history of MFS and an aortic root diameter of 4.5 cm (Z-score = 3.5)",
    "Pectus excavatum and an aortic root aneurysm of 5.5 cm", "Positive genetic test for FBN-1 gene"], 1,
   "**Family history** plus a **dilated root** (Z-score 3.5)."),
 DIV,
 D("How wide is too wide",
   "{r}Marfan syndrome weakens the aortic root, and the sinuses dilate. {z}The Z-score says how far the diameter lies from normal for body size. {t}Dilated means two or more in adults, three or more under twenty.",
   d1,
   [*rk_to("sinus", "r", dur=2.4), to("#zmark", "r", y=-490, dur=2.4), show("#calA", "r", at=2.4), show("#t-d", "r", at=2.4, note="The sinuses dilate: 4.5 cm at seventeen."),
    pulse("#zmark", "z", times=2, note="Z-score: distance from normal for size."), *rk_beat("sinus", "z"),
    note("Dilated: Z 2 in adults, Z 3 under twenty.", "t")]),
 D("The root needs a partner",
   "{o}But a wide root alone is not Marfan syndrome. {p}The Ghent criteria ask for a partner: {l}a dislocated lens, {m}a causal fibrillin mutation, {s}a systemic score of seven or more, {f}or an affected relative. She has one.",
   d2,
   [pulse("#rootbox", "o", times=2, note="A wide root alone is not Marfan syndrome."),
    show("#bracket", "p", note="Ghent criteria: the root needs a partner."),
    show("#boxA", "l"), show("#ring", "l"),
    show("#boxB", "m"), to("#ring", "m", y=170, dur=.4),
    show("#boxC", "s"), to("#ring", "s", y=340, dur=.4, note="A lens, a mutation, or a systemic score."),
    show("#boxD", "f"), to("#ring", "f", y=510, dur=.4), show("#okring", "f", at=.8), show("#t-eq", "f", at=.8, note="Hers: an affected parent. Diagnosis made.")]),
 WN("{d}A fibrillin variant alone is not enough: many are of uncertain meaning. {a}A bifid uvula points to Loeys-Dietz. {c}Pectus excavatum adds one point to the systemic score.",
    [W("d", 3, "Many variants are of **uncertain meaning**."), W("a", 0, "Points to **Loeys-Dietz** syndrome."), W("c", 2, "Adds **one point**; seven are needed.")]),
 R("Take home. {a}A dilated root, by Z-score for age, {b}plus an affected relative. {answer}Family history and a dilated root.",
   [("a", "A **dilated root**, by Z-score for age"), ("b", "plus an **affected relative**")],
   "**Family history and a dilated root**"),
])
