from sb import *
from atlas import *

svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="rm">{tube("M588 470 C548 496 500 494 456 482", 16, "ven", cap="round")}</g>
  <path id="fl" d="M648 494 C672 582 676 722 628 872" fill="none" stroke="none"/>
  {lab("l-o", 910, 180, ["only the right coronary", "arises from the", "pulmonary artery"], (520, 492), "")}
  {lab("l-l", 910, 440, ["the left coronary feeds", "most of the muscle,", "at aortic pressure"], (660, 640), "good")}
  {lab("l-n", 910, 680, ["few or no symptoms;", "a near-normal life"], cls="good")}
""")

save(69, "The quiet coronary anomaly", "69", [
 Q("The question. Which congenital coronary lesion has minimal or absent symptoms and a nearly normal life expectancy?", "Coronary anomaly with **few symptoms** and a **near-normal life**?"),
 A("The answer is {reveal}D. {state}Origin of the right coronary artery from the pulmonary artery.",
   ["Both coronaries from the pulmonary artery", "Coronary artery fistula", "Membrane over the left main ostium", "Right coronary from the pulmonary artery"], 3,
   "**Right coronary from the PA**."),
 DIV,
 D("The left side carries it",
   "{o}When only the right coronary artery arises from the pulmonary artery, {l}the left coronary still comes from the aorta, and supplies most of the muscle at full pressure. {n}So there are few or no symptoms, and life expectancy is nearly normal.",
   svg,
   [show("#rm", "o", dur=0.6, note="ARCAPA: the right coronary from the pulmonary artery."), show("#l-o", at=0.4),
    flow("#fl", "l", count=7, dur=1.8, color="#C0392B", r=8, note="The left coronary perfuses most of the LV."), pulse("#lad", at=0.4, times=2, scale=1.03), show("#l-l", at=0.6),
    show("#l-n", "n", at=0.2, note="Minimal symptoms, near-normal survival.")],
   hidden=["#rm", "#l-o", "#l-l", "#l-n"]),
 TB("Four coronary anomalies",
   "{a}Both coronaries from the pulmonary artery: usually fatal early. {l}The left alone: death in infancy without repair. {f}A fistula, or a membrane over the left main: can cause symptoms. {r}The right alone: mostly silent.",
   ["Lesion", "Course"],
   [ROW(["Both from the PA", "Usually fatal early"], "a"), ROW(["Left from the PA", "Death in infancy"], "l"), ROW(["Fistula, ostial membrane", "Can cause symptoms"], "f"), ROW(["Right from the PA", "Few symptoms, near-normal life"], "r", hi=True)]),
 R("Take home. {a}The left coronary does the work, so the right can be spared. {answer}The right coronary from the pulmonary artery.",
   [("a", "**ARCAPA**: mostly silent")],
   "D · **ARCAPA**"),
])
