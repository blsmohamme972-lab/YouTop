from sb import *
from atlas import *
from h4 import h4
from parts import badge

FL = "M-170 880 " + " ".join(f"L{-170 + k * 40 + 30} 840 L{-170 + (k + 1) * 40} 880" for k in range(9))
svg = SVG("-200 30 1480 920", h4() + f"""
  <g id="baf"><path {PATCH} d="M300 262 C380 300 420 360 470 420 L500 448 L476 448 C420 400 360 330 290 300 Z"/><path {STITCH} d="M304 268 C380 306 424 364 470 424"/></g>
  <circle id="sn" cx="350" cy="262" r="16" fill="#E0A92C" stroke="#9A7420" stroke-width="4"/>
  <path id="fl" d="{FL}" fill="none" stroke="#25282D" stroke-width="5" stroke-linejoin="round"/>
  <g id="nar"><path d="M400 330 L430 360 L392 372 Z" fill="#7C3A30"/></g>
  {lab("l-b", 130, 150, ["baffles inside the", "atria redirect the", "venous blood"], (380, 320), "", anchor="end")}
  {lab("l-a", 130, 480, ["long suture lines:", "sinus node damage,", "atrial flutter"], (350, 262), "bad", anchor="end")}
  {lab("l-n", 870, 120, ["a baffle can narrow:", "venous obstruction"], (412, 350), "bad")}
  {badge("b-r", 320, 880, "the right ventricle stays systemic: it fails", "#C0392B")}
""")

save(40, "After a Senning or Mustard", "40", [
 Q("The question. Which complications are common after the atrial switch, Senning or Mustard, for transposition?", "After a **Senning or Mustard**: common complications?"),
 A("The answers are {reveal}A, B and D. {state}Atrial arrhythmias, venous obstruction, and failure of the systemic ventricle.",
   ["Atrial arrhythmias", "Systemic or pulmonary venous obstruction", "RV outflow obstruction", "Systemic ventricular failure", "Rising pulmonary resistance"], [0, 1, 3],
   "**A, B, D**."),
 DIV,
 D("Baffles in the atria",
   "{b}The atrial switch redirects venous blood with baffles inside the atria. {a}The long suture lines injure the sinus node and the atrial muscle: late arrhythmias, especially atrial flutter. {n}The baffles can narrow, and obstruct the veins. {r}And the right ventricle stays the systemic ventricle for life, and often fails.",
   svg,
   [show("#baf", "b", dur=0.8, note="Atrial baffles redirect venous return."), show("#l-b", at=0.6),
    pulse("#sn", "a", times=2, scale=1.3, note="Sinus node dysfunction and atrial flutter."), show("#l-a", at=0.3), drw("#fl", at=0.5, dur=1.6),
    show("#nar", "n", pop=True, note="Baffle obstruction."), show("#l-n", at=0.3),
    to("#rv", "r", scale=1.08, svgOrigin="340 640", dur=1.2, note="Failure of the systemic RV."), show("#b-r", at=0.6, pop=True)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#baf", "#sn", "#fl", "#nar", "#l-b", "#l-a", "#l-n", "#b-r"]),
 WN("{c}Right ventricular outflow obstruction is not typical. {e}Nor is a progressive rise in pulmonary resistance.",
    [W("c", "RVOT obstruction", "**Not** typical."), W("e", "Rising PVR", "**Not** typical.")]),
 R("Take home. {a}Scarred atria, narrow baffles, a tired right ventricle. {answer}A, B and D.",
   [("a", "Flutter, **baffle obstruction**, RV failure")],
   "A, B, D"),
])
