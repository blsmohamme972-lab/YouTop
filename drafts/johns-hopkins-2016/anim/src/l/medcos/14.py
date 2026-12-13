from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-200 30 1480 900", h4() + f"""
  {lab("l-r", 130, 600, ["thin right ventricle:", "compliant, fills easily"], (300, 650), "good", anchor="end")}
  {lab("l-l", 870, 600, ["thick left ventricle:", "stiff"], (700, 650), "")}
  {badge("b-s", 40, 880, "stiff RV (pulmonary hypertension): shunt reverses", "#2D6CB0")}
""")

save(14, "Which way an ASD shunts", "14", [
 Q("The question. What controls the direction of a shunt at the atrial level?", "What controls the **direction** of an atrial shunt?"),
 A("The answer is {reveal}B. {state}The compliance of the right and left ventricles.",
   ["Size of the defect", "Compliance of the right and left ventricles", "Systemic oxygen saturation", "Right atrial pressure", "An associated VSD"], 1,
   "Ventricular **compliance**."),
 DIV,
 D("The easier path",
   "{d}Across the defect, flow is set in diastole, when both atria empty into their ventricles. {r}Blood takes the easier path, into the ventricle that fills more readily. The thin right ventricle is more compliant, so the shunt runs left to right. {s}If the right ventricle stiffens, from pulmonary hypertension, the shunt can reverse.",
   svg,
   [show("#h-sec", "d", pop=True),
    show("#l-r", "r", at=0.1, note="The compliant RV fills easily: left-to-right shunt."), show("#l-l", at=0.5), to("#rv", at=0.4, scale=1.05, svgOrigin="340 640", dur=0.8, repeat=3, yoyo=True),
    flow("#f-lr", at=0.4, count=8, dur=2.2, color="#C0392B", r=8),
    hide("#l-r", "s", dur=0.2), show("#b-s", at=0.2, pop=True, note="Stiff RV: the shunt reverses, right to left."), flow("#f-rl", at=0.6, count=6, dur=2.0, color="#2D6CB0", r=8)],
   hidden=["#h-sv", "#h-pri", "#h-vsd", "#h-sec", "#l-r", "#l-l", "#b-s"]),
 WN("{a}The size of the defect decides how much flows, not which way. {d}Across a large defect the two atrial pressures are almost equal.",
    [W("a", "Size of the defect", "How **much**, not which way."), W("d", "Right atrial pressure", "Nearly **equal** across a large defect.")]),
 R("Take home. {a}Blood goes where it is easiest to fill. {answer}Ventricular compliance sets the direction.",
   [("a", "Thin RV fills easily: **left to right**")],
   "B · **Compliance**"),
])
