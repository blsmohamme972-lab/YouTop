from sb import *
from atlas import *
from parts import badge, LIMA, SVG_RCA

svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}{tube(SVG_RCA, 14, "ven", cap="round")}</g>
  <path id="mi" d="M380 640 C400 690 440 730 470 760 C440 770 400 740 370 690 Z" fill="#7C3A30" opacity=".7"/>
  {badge("b-1", 900, 520, "incomplete revascularization", "#8F8A80")}
  {badge("b-2", 900, 590, "poor myocardial protection", "#8F8A80")}
  {badge("b-3", 900, 660, "graft problems", "#8F8A80")}
  {lab("l-d", 910, 160, ["new Q waves, a big", "enzyme or troponin rise,", "a new wall motion fault"], (420, 700), "bad")}
""")

save(53, "Infarction around bypass", "53", [
 Q("The question. About how often does a perioperative myocardial infarction follow coronary bypass?", "Perioperative **MI** after CABG: how often?"),
 A("The answer is {reveal}D. {state}Less than five percent.", ["15%", "10%", "7%", "Less than 5%"], 3, "**Less than 5%**."),
 DIV,
 D("When it happens",
   "{d}A perioperative infarction shows as new Q waves, a large rise in enzymes or troponin, or a new wall motion abnormality. {c}Its main causes are incomplete revascularization, poor myocardial protection, and problems with the grafts.",
   svg,
   [show("#gr", "d", dur=0.6), show("#mi", at=0.6, dur=1.0, note="Perioperative myocardial infarction."), show("#l-d", at=1.0),
    show("#b-1", "c", pop=True, note="Its main causes."), show("#b-2", at=0.6, pop=True), show("#b-3", at=1.2, pop=True)],
   hidden=["#gr", "#mi", "#l-d", "#b-1", "#b-2", "#b-3"]),
 NUM("Uncommon",
   "{n}In most series, a perioperative infarction occurs in fewer than five patients in a hundred.",
   "n", "5", "%", "<", "perioperative infarction", "in most series"),
 WN("{a}Fifteen, ten or seven percent are far above what most series report. With good protection and complete grafting, it stays under five.",
    [W("a", "15%, 10%, 7%", "Too **high** for most series.")]),
 R("Take home. {a}Uncommon, and mostly preventable. {answer}Less than five percent.",
   [("a", "Protect the heart, **graft completely**")],
   "D · **< 5%**"),
])
