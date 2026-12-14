from sb import *
from atlas import *
from cabgk import *
from propk import *

acs = SVG("0 0 1000 720", artery_long("tight") + txt(500, 80, "a torn plaque, covered in platelets", ident="t-r")
          + pill("asp", 330, 560, "tab", "neu") + txt(330, 650, "aspirin", ident="t-asp") + pill("pp", 670, 560, "cap", "ven", "neu") + txt(670, 650, "P2Y12 inhibitor", ident="t-pp"))
year = SVG("0 40 1000 780", span("as", 110, 890, 230, "sky", "aspirin: for life", sw=30) + span("pp", 150, 890, 400, "good", "P2Y12 inhibitor: 12 months", sw=30)
           + timeline("tl", 110, 600, 780, [(0, "surgery", ""), (.5, "6 months", ""), (1, "12 months", "")]) + txt(500, 750, "Her stent is 3 years old: nothing more needed", ident="t-st"))

save(44, "Two antiplatelet drugs after CABG", "44", [
 Q("The question. Three years after a stent, a woman has a non-ST elevation infarction, then bypass surgery with two mammary arteries and a vein graft. The strongest reason to add a P2Y12 inhibitor to aspirin?",
   "A drug-eluting stent **3 years ago**. Now a **non-ST elevation MI**, then CABG: two mammary arteries, and a vein graft to a diffusely diseased RCA.", ask="The strongest indication for a P2Y12 inhibitor with aspirin?"),
 A("The answer is {reveal}B. {state}The recent non-ST elevation myocardial infarction.",
   ["Previous percutaneous coronary intervention", "Recent non-ST segment elevation MI", "Diffusely diseased right coronary artery", "Use of saphenous vein graft as a conduit"], 1,
   "The **recent non-ST elevation MI**."),
 DIV,
 D("An acute coronary syndrome",
   "{r}In an acute coronary syndrome a plaque tears and platelets pile onto it. {y}For a year the risk of another event stays high, {d}and two antiplatelet drugs lower death, infarction and stroke, whatever the treatment, surgery included.",
   acs,
   [flow("#f-al", until="r", count=5, dur=2.6, r=7, color="#D9584A"), *along_go("tight", "rupture", "r", dur=1.2), show("#t-r", "r", at=.8),
    note("For a year the risk stays high.", "y"),
    show("#asp, #t-asp, #pp, #t-pp", "d", pop=True, stagger=.15, note="Two drugs: fewer deaths, infarctions, strokes.")]),
 D("Twelve months",
   "{a}Aspirin is for life. {p}The second drug restarts once the bleeding risk has passed, and continues for twelve months. {s}Her stent, three years old, is long past needing one.",
   year,
   [drw("#as", "a", dur=1.2), show("#as-x", "a"), drw("#pp", "p", dur=1.8), show("#pp-x", "p"), to("#tl-m", "p", x=780, dur=2.0),
    show("#t-st", "s", note="The old stent no longer needs it.")]),
 WN("{a}The stent is three years old. {b}Diffuse disease in the right coronary and {c}a vein graft are not proven reasons.",
    [W("a", 0, "Three years ago: **long past** its period."), W("b", 2, "**Not a proven** reason."), W("c", 3, "A vein graft alone: **not proven**.")]),
 R("Take home. {a}After bypass surgery: aspirin for life. {b}After an acute coronary syndrome, add a second drug for twelve months. {answer}The recent non-ST elevation infarction.",
   [("a", "After CABG: **aspirin for life**"), ("b", "After an ACS: a second drug for **12 months**")],
   "The **recent non-ST elevation MI**"),
])
