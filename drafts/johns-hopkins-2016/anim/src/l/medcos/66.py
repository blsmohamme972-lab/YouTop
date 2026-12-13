from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="atr" d="M206 496 L466 496 L470 600 C380 610 290 600 236 580 Z" fill="#C9D3EC" opacity=".9"/>
  <g id="pt"><path {PATCH} d="M210 452 L470 452 L470 488 L210 488 Z"/><path {STITCH} d="M214 470 L466 470"/></g>
  <g id="cs"><ellipse cx="300" cy="420" rx="24" ry="16" fill="#3D4F8F" stroke="#25282D" stroke-width="3"/></g>
  <circle id="avn" cx="452" cy="430" r="13" fill="#E3A33B" stroke="#7A5418" stroke-width="3"/>
  <path id="sl" d="M214 460 L262 460 C270 380 330 372 350 396 C370 420 400 380 430 384 C460 388 476 420 470 462" fill="none" stroke="#2F7D5B" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round"/>
  {lab("l-p", 130, 560, ["newborn: the tricuspid", "orifice is closed with", "a patch, and a shunt", "feeds the lungs"], (300, 470), "good", anchor="end")}
  {lab("l-c", 130, 260, ["the coronary sinus;", "the AV node lies close", "to the septal leaflet"], (300, 420), "", anchor="end")}
  {lab("l-s", 870, 140, ["a replacement valve is", "sewn above the sinus,", "away from the node"], (430, 384), "good")}
""")

save(66, "Operating on Ebstein's anomaly", "66", [
 Q("The question. In the surgical treatment of Ebstein's anomaly, which statements are true?", "**Ebstein's anomaly**: surgery. Which are true?"),
 A("The answers are {reveal}A and D. {state}In a newborn the orifice may be closed with a shunt; a replacement valve is sewn above the coronary sinus.",
   ["Neonate: oversew the orifice, add a shunt", "Repairs do not plicate the atrialized RV", "ASD closure alone is enough", "Replacement valve above the coronary sinus", "Mechanical valves preferred"], [0, 3],
   "**A** and **D**."),
 DIV,
 D("Close it, or move the line",
   "{p}In a critically ill newborn, the tricuspid orifice may be closed with a patch, and a systemic to pulmonary shunt then feeds the lungs, on the way to a single ventricle repair. {c}In an older patient, mind the coronary sinus and the atrioventricular node beside it. {s}If the valve must be replaced, the sutures run above the coronary sinus, so they stay away from the conduction system.",
   svg,
   [show("#atr", "p", dur=0.5), show("#pt", at=0.4, dur=0.8, note="Neonate: orifice oversewn, systemic-pulmonary shunt."), show("#l-p", at=0.6),
    hide("#pt", "c", dur=0.5), show("#cs", at=0.2, pop=True), show("#avn", at=0.5, pop=True, note="The AV node lies near the coronary sinus."), pulse("#avn", at=0.9, times=2, scale=1.3), show("#l-c", at=0.6),
    drw("#sl", "s", dur=1.8, note="Suture line above the coronary sinus spares the conduction system."), show("#l-s", at=1.0)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#atr", "#pt", "#cs", "#avn", "#sl", "#l-p", "#l-c", "#l-s"]),
 WN("{b}Repairs often do plicate the atrialized ventricle. {c}Closing the atrial defect alone leaves the leaking valve. {e}Bioprostheses last well in the tricuspid position.",
    [W("b", "No plication", "Repairs often **plicate** it."), W("c", "ASD closure alone", "The **valve** still leaks."), W("e", "Mechanical preferred", "**Bioprostheses** last well here.")]),
 R("Take home. {a}A patch and a shunt in the newborn; above the sinus for a new valve. {answer}A and D.",
   [("a", "Sutures **above the coronary sinus**")],
   "A, D"),
])
