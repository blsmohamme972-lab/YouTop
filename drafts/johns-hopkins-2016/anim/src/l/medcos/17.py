from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="st" d="M500 322 L500 392" {STITCH} style="stroke-width:6"/>
  <path id="sx" d="M486 330 L514 340 M486 350 L514 360 M486 370 L514 380" fill="none" stroke="#25282D" stroke-width="4" stroke-linecap="round"/>
  {lab("l-r", 870, 150, ["a secundum defect:", "septal rims all round"], (510, 356), "")}
  {lab("l-c", 870, 560, ["small or moderate:", "the edges meet without", "tension: direct suture"], (504, 360), "good")}
""")

save(17, "Closing a secundum ASD", "17", [
 Q("The question. Every atrial septal defect can be closed with a patch. Which can also be closed safely without one?", "Which **ASD** can be closed **without a patch**?"),
 A("The answer is {reveal}A. {state}The secundum defect.", ["Secundum ASD", "Sinus venosus ASD with PAPVR", "Ostium primum ASD", "Complete AV canal"], 0,
   "**Secundum** ASD."),
 DIV,
 D("Edges that meet",
   "{r}A secundum defect sits in the middle of the septum, with septal rims all round it. {c}When it is small or moderate, the edges come together without tension, and it can be closed by direct suture. Many are now closed with a catheter device instead.",
   svg,
   [show("#h-sec", "r", pop=True), show("#l-r", at=0.3),
    to("#h-sec", "c", scaleY=0.08, svgOrigin="500 356", dur=1.4, note="Primary closure: direct suture of a secundum ASD."), show("#sx", at=0.6, dur=0.6), show("#st", at=1.0, dur=0.6), show("#l-c", at=0.8)],
   hidden=["#h-sv", "#h-pri", "#h-vsd", "#h-sec", "#st", "#sx", "#l-r", "#l-c"]),
 TB("Who needs a patch",
   "{a}A sinus venosus defect needs a patch that also baffles the veins. {b}Primum and A V canal defects lie by the valves and the conduction tissue, and need a patch sewn away from it.",
   ["Defect", "Closure"],
   [ROW(["Secundum", "Direct suture, patch, or device"], hi=True), ROW(["Sinus venosus + PAPVR", "Patch that baffles the veins"], "a"), ROW(["Primum, AV canal", "Patch, away from the conduction tissue"], "b")]),
 R("Take home. {a}Rims all round, edges that meet. {answer}The secundum defect can be sewn shut directly.",
   [("a", "Rims all round: **direct suture**")],
   "A · **Secundum ASD**"),
])
