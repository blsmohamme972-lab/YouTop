from sb import *
from atlas import *
from parts import badge

svg = SVG("-110 30 1520 900", ext("pavsd", cor=False, glenn=True) + f"""
  <path id="fa" fill="none" stroke="none" d="M300 96 L300 290 C270 322 210 328 156 332"/><path id="fb" fill="none" stroke="none" d="M300 96 L300 290 C360 312 560 296 650 318 C720 302 800 312 868 338"/>
  {lab("l-g", -90, 130, ["the superior vena", "cava sewn to the", "pulmonary artery"], (290, 300), "good", frm=(150, 150))}
  {badge("b-1", 880, 600, "1 · less volume load on the RV", "#2F7D5B")}
  {badge("b-2", 880, 670, "2 · fix PA or arch narrowings", "#2F7D5B")}
  {badge("b-3", 880, 740, "3 · a safer Fontan later", "#2F7D5B")}
""")

save(35, "The Glenn as stage two", "35", [
 Q("The question. A bidirectional Glenn as the second stage for hypoplastic left heart syndrome does which?", "**Glenn** as stage II for HLHS: which?"),
 A("The answers are {reveal}A, C and D. {state}It relieves the volume load on the right ventricle, allows narrowings to be repaired, and makes the later Fontan safer.",
   ["Early relief of volume load on the RV", "Saturations above 90%", "Repair of PA or arch stenoses at the same time", "Better Fontan outcomes later"], [0, 2, 3],
   "**A, C, D**."),
 DIV,
 D("Blood straight to the lungs",
   "{g}At three to six months, the superior vena cava is sewn to the pulmonary artery. {f}Its blood now goes straight to the lungs. {v}So the single right ventricle no longer pumps the shunt flow, and its volume load falls. {n}Narrowings of the pulmonary arteries or the arch can be repaired at the same time, {s}and the later Fontan is safer.",
   svg,
   [show("#l-g", "g", at=0.2, note="Bidirectional superior cavopulmonary anastomosis."),
    flow("#fa", "f", count=6, dur=1.8, color="#2D6CB0", r=8), flow("#fb", at=0.3, count=6, dur=2.2, color="#2D6CB0", r=8),
    show("#b-1", "v", pop=True, note="Volume unloading of the single RV."), show("#b-2", "n", pop=True, note="Concomitant PA or arch repair."), show("#b-3", "s", pop=True, note="Lower Fontan mortality and morbidity.")],
   hidden=["#l-g", "#b-1", "#b-2", "#b-3"]),
 WN("{b}Saturations stay around seventy-five to eighty-five percent: the blood from the lower body still bypasses the lungs.",
    [W("b", "Saturations above 90%", "About **75–85%**: the IVC blood still bypasses the lungs.")]),
 R("Take home. {a}Upper body blood straight to the lungs. {answer}Less load, a chance to repair, a safer Fontan.",
   [("a", "Unloads the RV, **stages the Fontan**")],
   "A, C, D"),
])
