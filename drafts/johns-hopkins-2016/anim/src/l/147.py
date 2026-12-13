from sb import *
from atlas import *
from parts import staged, STAGED_TABLE

GY, GH = 560, 300
svg = SVG("-130 -210 1090 1140", staged("CEA", "CABG") + f"""
  {lab("l-b", -112, -120, ["Carotid cleared:", "the brain is", "protected first"], cls="good")}
  {lab("l-h", -112, 400, ["the heart waits,", "untreated"], cls="bad", lh=34)}
  {lab("l-s", -112, 400, ["lowest", "stroke rate"], cls="good", lh=34)}
""")
save(147, "Carotid disease and CABG", "30.2", [
 Q("The question. Which procedure has the lowest incidence of stroke?",
   "Which has the **lowest incidence of stroke**?"),
 A("The correct answer is {reveal}B. {state}Carotid endarterectomy first, then coronary bypass.",
   ["Synchronous CEA-CABG", "CEA, then CABG", "CABG, then CEA", "CAS-CABG"], 1,
   "**CEA first, then CABG**: the lowest stroke rate."),
 DIV,
 D("The brain first",
   "{c}One patient, two diseases: a tight carotid artery, and coronary disease. Operate on the carotid first, and the brain is protected. {w}But through that first operation, the heart waits with its coronary disease untreated. So the risk of infarction is the highest of the three strategies. {b}Then the bypass is done, with the carotid already open. {s}The result: the lowest rate of stroke.",
   svg,
   [show("#b1", "c", pop=True, note="Stage one: carotid endarterectomy."), hide("#cp", at=1.6, dur=0.6), show("#pb", at=2.0, dur=0.6), show("#l-b", at=2.0),
    pulse("#lp", "w", times=3, scale=1.4, note="The coronary disease is still untreated: the highest infarction rate."), to("#gmf", attr=gset(GY, GH, 0.86), dur=1.4), show("#l-h", at=0.3),
    show("#b2", "b", pop=True, note="Stage two: coronary bypass."), drw("#lima path", at=0.4, dur=1.4), hide("#l-h", dur=0.2),
    to("#gsf", "s", attr=gset(GY, GH, 0.18), dur=1.4, note="Endarterectomy first, then bypass: the lowest incidence of stroke."), show("#l-s", at=0.4)],
   hidden=["#b1", "#b2", "#pb", "#ph", "#emb .em", "#l-b", "#l-h", "#l-s"]),
 TB("Three strategies",
    "{a}Endarterectomy first: lowest stroke, highest infarction. {b}Bypass first: the reverse. {c}Both at once: in between.",
    ["Strategy", "Stroke", "Infarction"],
    [ROW(list(STAGED_TABLE[0]), "a", True), ROW(list(STAGED_TABLE[1]), "b"), ROW(list(STAGED_TABLE[2]), "c")]),
 R("Take home. {a}The organ treated first is protected best. {answer}Endarterectomy first, then bypass, has the lowest incidence of stroke.",
   [("a", "Treated first: **protected best**")],
   "B · **CEA, then CABG**"),
])
