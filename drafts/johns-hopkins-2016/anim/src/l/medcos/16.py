from sb import *
from atlas import *
from h4 import h4
from parts import badge

def v1(x0, y):
    return (f"M{x0} {y} L{x0 + 60} {y} C{x0 + 70} {y} {x0 + 72} {y - 30} {x0 + 78} {y - 30} L{x0 + 90} {y + 40} L{x0 + 106} {y - 120} L{x0 + 120} {y} "
            f"L{x0 + 170} {y} C{x0 + 196} {y} {x0 + 206} {y - 36} {x0 + 236} {y - 36} C{x0 + 266} {y - 36} {x0 + 276} {y} {x0 + 300} {y}")
svg1 = SVG("-200 30 1480 900", h4() + f"""
  {lab("l-s", 870, 150, ["secundum defect:", "left-to-right shunt"], (510, 356), "")}
  {lab("l-r", 130, 600, ["the right ventricle", "stretches"], (300, 660), "bad", anchor="end")}
  {lab("l-m", 870, 560, ["extra flow across the", "pulmonary valve: a soft", "ejection murmur"], cls="hl")}
""")
svg2 = SVG("60 80 1100 800", f"""
  <text class="s" x="120" y="200">V1</text>
  <path id="ek" d="{v1(160, 420)} {v1(460, 420).replace("M", "L", 1)} {v1(760, 420).replace("M", "L", 1)}" fill="none" stroke="#25282D" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
  {lab("l-q", 340, 200, ["rSR′: incomplete right", "bundle branch block"], (266, 300), "bad", frm=(336, 194))}
  {badge("b-r", 160, 600, "secundum: RIGHT axis deviation", "#2F7D5B")}
  {badge("b-l", 160, 680, "primum, AV canal: LEFT axis deviation", "#8F8A80")}
""")

save(16, "Secundum ASD on the ECG", "16", [
 Q("The question. A systolic ejection murmur, and an ECG with incomplete right bundle branch block in the precordial leads. What is it most consistent with?",
   "Ejection murmur + **incomplete RBBB**: most consistent with?"),
 A("The answer is {reveal}A. {state}A secundum atrial septal defect.", ["Secundum ASD", "Sinus venosus ASD with PAPVR", "Ostium primum ASD", "Complete AV canal"], 0,
   "**Secundum ASD**."),
 DIV,
 D("The right heart loaded",
   "{s}A secundum defect in the middle of the septum shunts left to right. {r}The right ventricle carries the extra volume and stretches. {m}The extra flow across the pulmonary valve gives a soft systolic ejection murmur.",
   svg1,
   [show("#h-sec", "s", pop=True), show("#l-s", at=0.3), flow("#f-lr", at=0.4, count=8, dur=2.2, color="#C0392B", r=8, note="Secundum ASD: left-to-right shunt."),
    to("#rv", "r", scale=1.06, svgOrigin="340 640", dur=1.0, note="RV volume load."), show("#l-r", at=0.4),
    show("#l-m", "m", at=0.2, note="Flow murmur across the pulmonary valve.")],
   hidden=["#h-sv", "#h-pri", "#h-vsd", "#h-sec", "#l-s", "#l-r", "#l-m"]),
 D("Right bundle, right axis",
   "{q}The stretched right ventricle slows conduction in the right bundle. Lead V1 shows r S R prime: an incomplete right bundle branch block. {a}With a secundum defect the axis is to the right. {l}Primum and A V canal defects show a left axis instead.",
   svg2,
   [drw("#ek", "q", dur=2.0, note="rSR′ in V1: incomplete RBBB."), show("#l-q", at=1.2),
    show("#b-r", "a", pop=True, note="Secundum: right axis deviation."), show("#b-l", "l", pop=True, note="Primum and AV canal: left axis deviation.")],
   hidden=["#ek", "#l-q", "#b-r", "#b-l"]),
 R("Take home. {a}Ejection murmur, incomplete right bundle, right axis. {answer}A secundum atrial septal defect.",
   [("a", "rSR′ with a **right** axis: secundum")],
   "A · **Secundum ASD**"),
])
