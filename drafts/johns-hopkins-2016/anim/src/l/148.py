from sb import *
from atlas import *
from parts import staged, STAGED_TABLE

GY, GH = 560, 300
svg = SVG("-130 -210 1090 1140", staged("CABG", "CEA") + f"""
  {lab("l-h", -112, 380, ["Grafted first:", "the heart", "is safe"], cls="good", lh=34)}
  {lab("l-b", -112, -120, ["the brain waits", "behind a tight", "carotid"], cls="bad")}
  {lab("l-m", -112, 400, ["lowest", "infarction rate"], cls="good", lh=34)}
""")
save(148, "Carotid disease and CABG", "30.3", [
 Q("The question. Which procedure has the lowest incidence of myocardial infarction?",
   "Which has the **lowest incidence of myocardial infarction**?"),
 A("The correct answer is {reveal}C. {state}Coronary bypass first, then carotid endarterectomy.",
   ["Synchronous CEA-CABG", "CEA, then CABG", "CABG, then CEA", "CAS-CABG"], 2,
   "**CABG first, then CEA**: the lowest infarction rate."),
 DIV,
 D("The heart first",
   "{b}The same patient, the other order. Graft the coronary arteries first, and the heart is protected. {w}But the bypass operation is done behind a tight carotid artery. So the risk of stroke is the highest of the three strategies. {c}Then the carotid is opened, with the heart already revascularized. {m}The result: the lowest rate of myocardial infarction.",
   svg,
   [show("#b1", "b", pop=True, note="Stage one: coronary bypass."), drw("#lima path", at=0.6, dur=1.4), show("#ph", at=2.0, dur=0.6), show("#l-h", at=2.0),
    pulse("#cp", "w", times=3, scale=1.4, note="The carotid disease is still untreated: the highest stroke rate."), to("#gsf", attr=gset(GY, GH, 0.86), dur=1.4), show("#l-b", at=0.3),
    show("#b2", "c", pop=True, note="Stage two: carotid endarterectomy."), hide("#cp", at=0.6, dur=0.6), hide("#l-b", dur=0.2), hide("#l-h", dur=0.2),
    to("#gmf", "m", attr=gset(GY, GH, 0.18), dur=1.4, note="Bypass first, then endarterectomy: the lowest incidence of infarction."), show("#l-m", at=0.4)],
   hidden=["#b1", "#b2", "#pb", "#ph", "#emb .em", "#l-b", "#l-h", "#l-m"]),
 TB("Three strategies",
    "{a}Endarterectomy first: lowest stroke, highest infarction. {b}Bypass first: the reverse. {c}Both at once: in between.",
    ["Strategy", "Stroke", "Infarction"],
    [ROW(list(STAGED_TABLE[0]), "a"), ROW(list(STAGED_TABLE[1]), "b", True), ROW(list(STAGED_TABLE[2]), "c")]),
 R("Take home. {a}It mirrors the stroke question: the organ treated first is protected best. {answer}Bypass first, then endarterectomy, has the lowest incidence of infarction.",
   [("a", "Treated first: **protected best**")],
   "C · **CABG, then CEA**"),
])
