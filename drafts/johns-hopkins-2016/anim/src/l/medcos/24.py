from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="rt" d="M300 340 C320 400 340 450 360 500 C390 540 430 556 470 558" fill="none" stroke="#2F7D5B" stroke-width="8" stroke-dasharray="18 14" stroke-linecap="round"/>
  <path id="hb" d="M404 520 C420 570 450 600 500 604 C540 606 560 600 580 590" fill="none" stroke="#E0A92C" stroke-width="9" stroke-linecap="round"/>
  <g id="vp"><path {PATCH} d="M454 524 L476 524 L476 592 L454 592 Z"/><path {STITCH} d="M450 526 L450 590"/></g>
  {lab("l-r", 130, 300, ["through the right", "atrium and the", "tricuspid valve"], (300, 340), "good", anchor="end")}
  {lab("l-b", 130, 700, ["sutures away from", "the bundle: block", "is uncommon"], (480, 603), "hl", anchor="end", frm=(150, 690))}
  {badge("b-1", 860, 120, "intractable symptoms", "#C0392B")}
  {badge("b-2", 860, 190, "rising pulmonary resistance", "#C0392B")}
  {badge("b-m", 860, 820, "infant mortality: a few %", "#2F7D5B")}
""")

save(24, "Repairing a VSD", "24", [
 Q("The question. Which is true of the surgical treatment of ventricular septal defects?", "**VSD repair**: which is true?"),
 A("The answer is {reveal}B. {state}Repair is advised for intractable symptoms, and for infants with rising pulmonary vascular resistance.",
   ["A right ventricular approach for most perimembranous VSDs", "Repair for intractable symptoms or rising PVR", "Complete heart block is common", "Infant mortality approaches 20%"], 1,
   "**Intractable symptoms** or **rising PVR**."),
 DIV,
 D("When and how",
   "{i}Repair is advised for intractable symptoms, and for infants whose pulmonary resistance is rising, before the lung vessels are damaged for good. {r}Most perimembranous defects are reached through the right atrium and the tricuspid valve, not the right ventricle. {b}The patch sutures stay away from the conduction bundle, so heart block is uncommon. {m}Hospital mortality in infants is low: a few percent.",
   svg,
   [show("#b-1", "i", pop=True, note="Indications: intractable symptoms, rising PVR."), show("#b-2", at=0.8, pop=True), show("#h-vsd", at=0.6, pop=True),
    drw("#rt", "r", dur=1.4, note="Transatrial approach through the tricuspid valve."), show("#l-r", at=0.6),
    show("#hb", "b", dur=0.4), show("#vp", at=0.4, dur=0.6, note="Sutures away from the bundle: heart block is uncommon."), show("#l-b", at=0.6),
    show("#b-m", "m", pop=True, note="Low hospital mortality.")],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#rt", "#hb", "#vp", "#l-r", "#l-b", "#b-1", "#b-2", "#b-m"]),
 WN("{a}Most perimembranous defects are closed through the right atrium, not the ventricle. {c}Complete heart block is uncommon. {d}Mortality is a few percent, not twenty.",
    [W("a", "Right ventricular approach", "Through the **right atrium**."), W("c", "Heart block common", "**Uncommon**."), W("d", "Mortality near 20%", "A **few percent**.")]),
 R("Take home. {a}Operate for symptoms or rising resistance, through the atrium. {answer}B.",
   [("a", "Symptoms or **rising PVR**: repair")],
   "B · **Symptoms or rising PVR**"),
])
