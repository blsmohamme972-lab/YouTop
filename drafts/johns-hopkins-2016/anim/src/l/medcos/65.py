from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="atr" d="M206 496 L466 496 L470 600 C380 610 290 600 236 580 Z" fill="#C9D3EC" opacity=".9"/>
  <g id="sl"><path {LEAF} d="M466 600 C452 640 430 670 404 690 C410 660 420 630 418 600 Z"/></g>
  <g id="ant"><path {LEAF} d="M214 470 C300 520 380 600 440 700 C400 640 320 560 262 470 Z"/></g>
  <path id="ftr" d="M360 700 C350 640 340 560 320 480 C300 400 300 340 320 300" fill="none" stroke="none"/>
  {lab("l-d", 130, 600, ["the septal leaflet sits", "low: part of the right", "ventricle is atrialized"], (440, 600), "bad", anchor="end")}
  {lab("l-t", 130, 150, ["the valve leaks"], (330, 400), "bad", anchor="end")}
  {lab("l-a", 870, 560, ["a large, sail-like", "anterior leaflet can", "block the outflow"], (440, 690), "bad")}
  {lab("l-n", 870, 120, ["newborn: high lung", "resistance, more leak,", "right-to-left shunt"], (510, 356), "bad")}
""")

save(65, "Ebstein's anomaly", "65", [
 Q("The question. Which statements about the pathophysiology of Ebstein's anomaly are true?", "**Ebstein's anomaly**: which are true?"),
 A("The answers are {reveal}A, C and E. {state}The tricuspid valve leaks, the sail-like anterior leaflet can block the outflow, and high newborn lung resistance makes it worse.",
   ["The tricuspid valve is usually insufficient", "Typically a left-to-right ASD shunt", "The anterior leaflet may obstruct the RVOT", "Pulmonary hypertension is a common late complication", "High neonatal PVR worsens TR and cyanosis"], [0, 2, 4],
   "**A, C, E**."),
 DIV,
 D("A valve set too low",
   "{d}The septal and posterior leaflets are displaced down into the right ventricle, so part of it becomes atrium. {t}The valve leaks. {a}The large, sail-like anterior leaflet can obstruct the right ventricular outflow. {n}In the newborn, high lung resistance worsens the leak, and blue blood crosses the atrial septum: deep cyanosis, until the resistance falls.",
   svg,
   [show("#atr", "d", dur=0.8), show("#sl", at=0.4, dur=0.6, note="Displaced septal leaflet: an atrialized RV."), show("#l-d", at=0.6),
    flow("#ftr", "t", count=7, dur=1.6, color="#2D6CB0", r=8, note="Tricuspid regurgitation."), show("#l-t", at=0.3),
    show("#ant", "a", dur=0.6, note="The sail-like anterior leaflet can obstruct the RVOT."), show("#l-a", at=0.4),
    show("#h-sec", "n", pop=True), flow("#f-rl", at=0.4, count=7, dur=1.8, color="#2D6CB0", r=8, note="Neonate: high PVR, right-to-left shunt, cyanosis."), show("#l-n", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#tv", "#atr", "#sl", "#ant", "#l-d", "#l-t", "#l-a", "#l-n"]),
 WN("{b}The atrial shunt is typically right to left, not left to right. {d}Pulmonary hypertension is not a common late complication.",
    [W("b", "Left-to-right ASD shunt", "Typically **right to left**."), W("d", "Late pulmonary hypertension", "**Not** common.")]),
 R("Take home. {a}A low, leaking valve, a sail in the outflow, and a blue newborn. {answer}A, C and E.",
   [("a", "Atrialized RV, **TR**, sail leaflet")],
   "A, C, E"),
])
