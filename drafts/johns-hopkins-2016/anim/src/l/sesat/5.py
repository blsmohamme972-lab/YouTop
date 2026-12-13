from sb import *
from atlas import *
from parts import axes, badge

AO = "M140 520 C220 520 250 300 330 296 C410 296 460 420 520 440 C600 470 700 500 860 520"
LV = "M140 620 C200 620 236 270 320 266 C400 266 450 560 500 620 L860 620"
svg = SVG("60 140 1240 620", axes(120, 660, 900, 200, "time", "mmHg") + f"""
  <path id="ao" d="{AO}" fill="none" stroke="#C0392B" stroke-width="6"/>
  <path id="lv" d="{LV}" fill="none" stroke="#2D6CB0" stroke-width="6"/>
  <path id="gap" d="M320 266 L320 296" stroke="#2C2F34" stroke-width="5"/>
  {badge("b-10", 360, 200, "10 mmHg, provoked", "#2F7D5B", 320)}
  {lab("l-a", 940, 360, ["needle in the aorta"], (520, 440), "bad")}
  {lab("l-v", 940, 560, ["needle in the ventricle"], (480, 590), "")}
  {lab("l-ok", 940, 240, ["a good result:", "protamine, and close"], cls="good")}
""")

save(5, "Is the resection enough?", "5", [
 Q("The question. After a standard septal myectomy, with no mitral regurgitation, needle pressures in the ventricle and aorta show a residual gradient of ten under provocation. What is the best next step?", "Provoked gradient **10** after myectomy: next step?"),
 A("The answer is {reveal}A. {state}Give protamine and complete the operation.", ["Protamine and finish", "Volume, slow the rate, remeasure", "Back on bypass, resect more", "Back on bypass, replace the mitral"], 0, "**A**."),
 DIV,
 D("Two needles, one gradient",
   "{v}With one needle in the left ventricle {a}and one in the ascending aorta, the two pressures are recorded together, under provocation. {g}Here the ventricular peak is only ten above the aortic: the outflow tract is open. {k}That is an excellent result. Give protamine and close.",
   svg,
   [show("#ax", "v", dur=0.4), drw("#lv", at=0.3, dur=1.4), show("#l-v", at=1.0),
    drw("#ao", "a", dur=1.4), show("#l-a", at=1.0),
    show("#gap", "g", pop=True), show("#b-10", at=0.4, pop=True, note="A gradient of 10, provoked."),
    show("#l-ok", "k", dur=0.5, note="Protamine, and close.")],
   hidden=["#ax", "#lv", "#ao", "#gap", "#b-10", "#l-a", "#l-v", "#l-ok"]),
 WN("{c}Going back on bypass to resect more risks a ventricular septal defect and heart block, for no gain. {d}With no regurgitation and no systolic anterior motion, the mitral valve is left alone. {b}And the provoked measurement has already been made.",
    [W("c", "Resect more", "Risks **VSD** and **heart block**."), W("d", "Replace the mitral", "**No** MR, no SAM."), W("b", "Remeasure", "Already **provoked**.")]),
 R("Take home. {a}A small provoked gradient and no regurgitation: finish. {answer}A.",
   [("a", "Provoked gradient **10**: done")],
   "A"),
])
