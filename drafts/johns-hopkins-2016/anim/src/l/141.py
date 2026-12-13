from sb import *
from atlas import *
from parts import plaque, badge, SVG_RCA

VLAD = "M480 330 C600 360 690 480 672 640"
svg = SVG("-130 30 1090 900", ext() + f"""
  <path id="scar" d="M560 700 C600 690 640 720 640 770 C620 830 580 856 556 850 C540 800 540 740 560 700 Z" fill="#E9E2D2" stroke="#9A8E70" stroke-width="3"/>
  <g id="v1">{tube(SVG_RCA, 15, "ven", cap="round")}</g><g id="v2">{tube(VLAD, 15, "ven", cap="round")}</g>
  {plaque("pd", 706, 630, 11)}
  {badge("b-m", -112, 110, "previous MI", "#B4452F")}{badge("b-v", -112, 180, "vein grafts only", "#B4452F")}{badge("b-i", -112, 250, "incomplete", "#B4452F")}{badge("b-f", -112, 320, "female gender", "#B4452F")}
  {badge("b-d", -112, 560, "diabetes", "#8A9099")}<path id="strike" d="M-122 584 L64 584" stroke="#25282D" stroke-width="6" stroke-linecap="round" fill="none"/>
  {lab("l-d", -112, 656, ["not an independent", "risk factor"], cls="s", lh=30)}
  {lab("l-u", 800, 700, ["left", "ungrafted"], (716, 634), "s", frm=(820, 670), lh=30)}
""")

save(141, "Reoperative coronary surgery", "29.1", [
 Q("The question. Which of the following has not been identified as an independent risk factor for recurrent angina after coronary artery bypass grafting?",
   "Which is **not** an independent risk factor for **recurrent angina** after CABG?"),
 A("The correct answer is {reveal}D. {state}Diabetes.",
   ["Previous myocardial infarction", "Use of only vein grafts", "Incomplete revascularization", "Diabetes", "Female gender"], 3,
   "**Diabetes** is not an independent risk factor for recurrent angina."),
 DIV,
 D("Why angina comes back",
   "{m}Four things predict the return of angina. A previous myocardial infarction. {v}Vein grafts only, with no mammary artery. {i}Incomplete revascularization: a diseased vessel left without a graft. {f}And female gender. {d}Diabetes is not on the list. It has not been identified as an independent risk factor for recurrent angina.",
   svg,
   [show("#scar", "m", opacity=0.9, note="A previous myocardial infarction."), show("#b-m", pop=True),
    drw("#v1 path", "v", dur=1.0, note="Only vein grafts: no internal mammary artery."), drw("#v2 path", at=0.5, dur=1.0), show("#b-v", at=0.3, pop=True),
    show("#pd", "i", pop=True, note="Incomplete revascularization: a diseased vessel without a graft."), pulse("#dg", at=0.3, times=2, scale=1.05), show("#l-u", at=0.4), show("#b-i", at=0.2, pop=True),
    show("#b-f", "f", pop=True, note="Female gender."),
    show("#b-d", "d", pop=True, note="Diabetes: not identified as an independent risk factor for recurrent angina."), drw("#strike", at=1.4, dur=0.5), show("#l-d", at=1.8)],
   hidden=["#scar", "#pd", "#b-m", "#b-v", "#b-i", "#b-f", "#b-d", "#l-d", "#l-u"]),
 P("Lowering the risk",
   "{a}Use an internal mammary artery graft. {b}And graft every diseased vessel: a complete revascularization.",
   [I("a", "An **internal mammary artery** graft", icon="check"), I("b", "**Complete** revascularization", icon="check")]),
 R("Take home. {a}Previous infarction, vein grafts only, incomplete revascularization and female gender predict recurrent angina. {answer}Diabetes does not.",
   [("a", "MI · veins only · incomplete · female")],
   "D · **Diabetes**"),
])
