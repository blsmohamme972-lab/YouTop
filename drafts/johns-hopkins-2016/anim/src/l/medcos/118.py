from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="fv" d="M640 620 C600 600 560 570 500 560 C440 560 380 600 340 660" fill="none" stroke="none"/>
  {badge("b-d", 880, 160, "digitalis", "#2F7D5B")}{badge("b-u", 880, 230, "diuretics", "#2F7D5B")}
  {lab("l-f", 870, 470, ["heart failure at two", "months: fast breathing,", "sweating, poor growth"], cls="bad")}
  {lab("l-r", 870, 660, ["a small, restrictive VSD", "may close by itself:", "wait while it thrives"], (500, 558), "good")}
""")

save(118, "A VSD in a failing infant", "118", [
 Q("The question. A two-month-old in heart failure probably has a ventricular septal defect. What should management include?", "**VSD**, 2-month-old in failure: management?"),
 A("The answers are {reveal}C and E. {state}Digitalis and diuretics first, and wait if the defect is restrictive.",
   ["Pulmonary artery banding", "Urgent closure", "Digitalis and diuretics only", "Repair impossible: high PVR", "Restrictive VSD: may close, delay repair"], [2, 4], "**C** and **E**."),
 DIV,
 D("Treat, then wait",
   "{f}At two months, a VSD can cause heart failure: fast breathing, sweating, poor weight gain. {m}The first treatment is medical, with digitalis and diuretics. {r}A small, restrictive defect may close on its own, so the operation is delayed while the infant thrives.",
   svg,
   [show("#h-vsd", "f", pop=True), flow("#fv", at=0.3, count=6, dur=1.6, color="#C0392B", r=8, note="Left-to-right shunt: failure."), show("#l-f", at=0.6),
    show("#b-d", "m", pop=True, note="Digitalis and diuretics."), show("#b-u", at=0.3, pop=True),
    to("#h-vsd", "r", scale=0.4, svgOrigin="501 558", dur=1.8, note="A restrictive VSD may close."), show("#l-r", at=0.8)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#b-d", "#b-u", "#l-f", "#l-r"]),
 WN("{a}Banding and urgent closure are not the first step. {d}At two months, pulmonary resistance is rarely too high for repair.",
    [W("a", "Banding, urgent closure", "Not **first**."), W("d", "Repair impossible", "PVR rarely that high **this early**.")]),
 R("Take home. {a}Medicines first; a small hole may close. {answer}C and E.",
   [("a", "VSD in infancy: **medical**, then wait")],
   "C, E"),
])
