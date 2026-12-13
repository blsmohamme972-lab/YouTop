from sb import *
from atlas import *
from apot import ap, P0S, P2L, P3L

svg = SVG("60 160 1180 560", ap() + f"""
  <path id="c1" d="{P0S}" fill="none" stroke="#C0392B" stroke-width="6" stroke-dasharray="12 10"/>
  <path id="c3" d="{P2L} {P3L[0:0]}" fill="none" stroke="#2F7D5B" stroke-width="6" stroke-dasharray="12 10"/>
  <path id="c3b" d="{P3L}" fill="none" stroke="#2F7D5B" stroke-width="6" stroke-dasharray="12 10"/>
  {lab("l-1", 400, 210, ["class 1: blocks sodium,", "a slower upstroke"], (334, 300), "bad")}
  {lab("l-3", 760, 300, ["class 3: blocks potassium,", "a longer action potential"], (720, 380), "good")}
""")

save(156, "The four drug classes", "156", [
 Q("The question. In the drug treatment of cardiac arrhythmias, which statements are true?", "**Antiarrhythmic classes**: which are true?"),
 A("The answers are {reveal}A, D and E. {state}Class one blocks sodium channels, class three blocks the outward potassium current, and class four acts directly on the SA and AV nodes.",
   ["Class 1: sodium channel block", "Class 1 shortens refractory period", "Class 2: nerves, not circulating catecholamines", "Class 3: blocks potassium efflux", "Class 4: acts on SA and AV nodes"], [0, 3, 4], "**A, D, E**."),
 DIV,
 D("Where the drugs act",
   "{n}Here is the normal action potential. {a}Class one drugs block the fast sodium channels, so the upstroke is slower. {d}Class three drugs, such as bretylium, block the potassium current that repolarizes the cell, so the action potential and the refractory period grow longer.",
   svg,
   [show("#ax", "n", dur=0.3), drw("#p4", at=0.2, dur=0.4), drw("#p0", at=0.6, dur=0.3), drw("#p2", at=0.9, dur=0.8), drw("#p3", at=1.7, dur=0.8),
    drw("#c1", "a", dur=0.8, note="Class 1: a slower upstroke."), show("#l-1", at=0.6),
    drw("#c3", "d", dur=1.0), drw("#c3b", at=1.0, dur=0.8, note="Class 3: a longer action potential."), show("#l-3", at=1.0)],
   hidden=["#ax", "#p4", "#p0", "#p2", "#p3", "#c1", "#c3", "#c3b", "#l-1", "#l-3"]),
 TB("Four classes",
   "{a}Class one: sodium channels. {c}Class two, the beta-blockers: they block sympathetic nerves and circulating catecholamines alike. {d}Class three: the potassium current. {e}Class four, calcium channel blockers: directly on the sinus and AV nodes.",
   ["Class", "Acts on"],
   [ROW(["1", "Fast sodium channels"], "a"), ROW(["2", "Beta-receptors: nerves and circulating catecholamines"], "c", hi=True), ROW(["3", "Outward potassium current"], "d"), ROW(["4", "Calcium channels: SA and AV nodes"], "e")]),
 WN("{b}Class one drugs do not shorten the refractory period.",
    [W("b", "Class 1 shortens refractory", "It does **not**.")]),
 R("Take home. {a}Sodium, beta, potassium, calcium: one to four. {answer}A, D and E.",
   [("a", "**Na**, **β**, **K**, **Ca**: classes 1 to 4")],
   "A, D, E"),
])
