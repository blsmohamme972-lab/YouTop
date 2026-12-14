from sb import *
from atlas import *
from cabgk import *
from propk import *

x0, w = 110, 780; d5 = x0 + w * 2 / 7
tl = SVG("0 60 1000 800", pill("p-clo", 250, 170) + txt(250, 262, "clopidogrel") + pill("p-asp", 700, 170, "tab", "neu") + txt(700, 262, "aspirin")
         + span("s-clo", x0, d5, 420, "sky", "clopidogrel 75 mg")
         + span("s-asp", x0, d5, 560, "bad", "aspirin 325 mg", sw=34) + span("s-asp2", d5 + 34, x0 + w, 560, "bad", "81 mg", sw=16, tx=600)
         + timeline("tl", x0, 720, w, [(0, "7 days", "before"), (2 / 7, "5 days", ""), (1, "CABG", "")]))
st = SVG("0 20 1000 800", artery_long("stent") + txt(500, 84, "drug-eluting stent", ident="l-st")
         + span("s-need", 110, 500, 600, "sky", "clopidogrel needed") + timeline("t2", 110, 720, 780, [(0, "stent", ""), (.5, "1 year", ""), (1, "2 years", "today")]))

save(72, "Antiplatelets before CABG", "72", [
 Q("The question. A man on aspirin three hundred and twenty-five milligrams and clopidogrel, with a drug-eluting stent placed two years ago, will have elective bypass surgery in a few weeks. What should he do with his antiplatelet drugs?",
   "Elective CABG in a few weeks. A drug-eluting stent **2 years ago**. Aspirin **325 mg** and clopidogrel **75 mg** daily.", ask="What about his antiplatelet drugs?"),
 A("The answer is {reveal}C. {state}Stop clopidogrel five days before surgery and lower aspirin to eighty-one milligrams.",
   ["Stop both aspirin and clopidogrel 5 days before", "Stop clopidogrel 3 days before, continue aspirin", "Stop clopidogrel 5 days before, aspirin down to 81 mg", "Take both until the day of surgery"], 2,
   "Stop clopidogrel **5 days** before; lower aspirin to **81 mg**."),
 DIV,
 D("The week before surgery",
   "{c}Clopidogrel within five days of surgery means more bleeding, more transfusion and more re-exploration: stop it five days ahead. {a}Aspirin goes on, because it protects the stent and the new grafts, {l}but at a low dose, which bleeds less.",
   tl,
   [drw("#s-clo", "c", dur=1.0), show("#s-clo-x"), to("#tl-m", x=round(w * 2 / 7), dur=1.3), to("#p-clo", opacity=.25, at=1.3, note="Within 5 days: more bleeding and re-exploration."),
    drw("#s-asp", "a", dur=.8), show("#s-asp-x"),
    drw("#s-asp2", "l", dur=1.3), show("#s-asp2-x"), to("#p-asp .pl", scale=.62, transformOrigin="50% 50%", dur=.9), to("#tl-m", x=w, dur=1.4, note="Low-dose aspirin protects the stent and the grafts.")]),
 D("Is the stent safe without clopidogrel?",
   "{s}His stent is two years old, {h}long healed. {k}Pausing clopidogrel no longer risks stent thrombosis.",
   st,
   [flow("#f-al", "s", count=6, dur=2.0, r=8, color="#D9584A"), show("#l-st", "s"), drw("#s-need", "s", dur=1.0, at=.3), show("#s-need-x"),
    to("#t2-m", "h", x=780, dur=1.4), pulse("#al-stent", at=1.2, times=2), note("Two years on: no stent thrombosis from a pause.", "k")]),
 WN("{a}Stopping both invites ischaemia. {b}Three days is too short. {c}Taking both to the day of surgery means bleeding.",
    [W("a", 0, "No aspirin: **ischaemic** events."), W("b", 1, "Three days is **too short**."), W("c", 3, "Clopidogrel on board: **bleeding**.")]),
 R("Take home. {a}Clopidogrel: stop five days before. {b}Aspirin: continue, eighty-one milligrams. {answer}Stop clopidogrel five days ahead and keep low-dose aspirin.",
   [("a", "Clopidogrel: stop **5 days** before"), ("b", "Aspirin: continue at **81 mg**")],
   "Stop clopidogrel **5 days** before, aspirin **81 mg**"),
])
