from sb import *
from atlas import *
from cabgk import *
from propk import *

sten = SVG("0 0 1000 720", artery_long("stent") + txt(500, 80, "tissue grows inside the stent", ident="t-r") + pill("pr", 420, 580, "cap", "art", "neu") + txt(470, 594, "prasugrel", anchor="start", ident="t-pr"))
days = SVG("0 40 1000 800", txt(110, 150, "New platelets: about a tenth each day", anchor="start") + platelets("pl", 136, 240)
           + span("c5", 122, 667, 430, "sky", "clopidogrel, ticagrelor: 5 days", sw=26) + span("p7", 122, 878, 560, "art", "prasugrel: 7 days", sw=26)
           + timeline("tl", 110, 710, 780, [(0, "stop", ""), (5 / 7, "5 days", ""), (1, "7 days", "")]))

save(100, "Prasugrel before CABG", "100", [
 Q("The question. A man with a stent in his left anterior descending has in-stent restenosis and needs bypass surgery. He takes aspirin, a beta-blocker and prasugrel. How long before surgery should prasugrel be stopped?",
   "In-stent restenosis one year after a drug-eluting stent; progressive angina. On a beta-blocker, aspirin and **prasugrel**.", ask="Optimal timing of CABG after stopping prasugrel?"),
 A("The answer is {reveal}C. {state}Seven days.",
   ["5 days", "1 day", "7 days", "14 days"], 2,
   "**Seven days** after stopping prasugrel."),
 DIV,
 D("A stronger thienopyridine",
   "{r}Tissue has grown inside his stent: restenosis, and now he needs bypass surgery. {p}He takes prasugrel, which blocks the platelet P2Y12 receptor for the platelet's whole life, {m}and more strongly than clopidogrel.",
   sten,
   [flow("#f-al", until="r", count=5, dur=2.4, r=8, color="#D9584A"), *along_go("stent", "restenosis", "r", dur=1.6), show("#t-r", "r", at=.8),
    show("#pr, #t-pr", "p", pop=True, note="Blocks P2Y12 for the platelet's whole life."), note("Stronger than clopidogrel.", "m")]),
 D("Seven days",
   "{n}Function returns only as new platelets are made, about a tenth each day. {f}Clopidogrel and ticagrelor are stopped about five days before elective surgery; {s}prasugrel at least seven. {a}Aspirin and the beta-blocker continue.",
   days,
   [*renew("pl", [0, 1, 2, 3], "n", gap=.45), to("#tl-m", "n", x=446, dur=1.8),
    drw("#c5", "f", dur=1.2), show("#c5-x", "f"), to("#tl-m", "f", x=557, dur=1.0), *renew("pl", [4], "f", at=.6),
    drw("#p7", "s", dur=1.2), show("#p7-x", "s"), to("#tl-m", "s", x=780, dur=1.2), *renew("pl", [5, 6], "s", gap=.5, at=.3),
    note("Aspirin and the beta-blocker continue.", "a")]),
 WN("{a}Five days is enough for clopidogrel, not for prasugrel. {b}One day leaves the platelets blocked. {c}Fourteen days adds a week of angina without benefit.",
    [W("a", 0, "Enough for **clopidogrel**, not prasugrel."), W("b", 1, "Platelets still **blocked**: bleeding."), W("c", 3, "A week of angina, **no benefit**.")]),
 R("Take home. {a}Clopidogrel and ticagrelor: about five days. {b}Prasugrel: at least seven. {answer}Seven days.",
   [("a", "Clopidogrel, ticagrelor: **5 days**"), ("b", "Prasugrel: at least **7 days**")],
   "**7 days**"),
])
