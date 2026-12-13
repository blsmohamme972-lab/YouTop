from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="fv" d="M680 650 C620 600 560 570 500 560 C440 556 380 600 340 680" fill="none" stroke="none"/>
  <path id="fp" d="M1060 300 L800 318 L700 340" fill="none" stroke="none"/>
  {lab("l-b", 870, 120, ["more blood back to", "the left atrium: it", "enlarges on the x-ray"], (700, 330), "bad")}
  {lab("l-r", 130, 600, ["small, restrictive:", "normal RV and PA", "pressures"], (480, 558), "good", anchor="end")}
""")

save(22, "Large and small VSDs", "22", [
 Q("The question. Which statements about ventricular septal defects are correct?", "**VSDs**: which statements are correct?"),
 A("The answers are {reveal}B, C and D. {state}A large shunt enlarges the left atrium; a small defect keeps pressures normal; and resistance above ten to twelve units forbids repair.",
   ["Large VSD: about the size of the pulmonary valve orifice", "High flow: enlarged left atrium on x-ray", "Small VSD: normal pressures and resistance", "PVR above 10-12 units/m²: no operation"], [1, 2, 3],
   "**B, C, D**."),
 DIV,
 D("Where the extra blood goes",
   "{v}Through a large defect, blood runs from the left ventricle to the right, and on to the lungs. {b}It all comes back to the left atrium, which enlarges, and shows on the chest x-ray. {r}A small, restrictive defect lets little across: the right ventricular and pulmonary pressures stay normal.",
   svg,
   [show("#h-vsd", "v", pop=True), flow("#fv", at=0.3, count=8, dur=2.0, color="#C0392B", r=8, note="Large VSD: left-to-right shunt."),
    flow("#fp", "b", count=6, dur=1.6, color="#C0392B", r=8), to("#la", at=0.3, scale=1.08, svgOrigin="650 440", dur=1.2, note="Pulmonary overcirculation: the left atrium enlarges."), show("#l-b", at=0.6),
    hide("#l-b", "r", dur=0.2), to("#la", at=0.0, scale=1.0, svgOrigin="650 440", dur=0.8), to("#h-vsd", at=0.2, scaleY=0.3, svgOrigin="501 558", dur=1.0, note="Restrictive VSD: normal pressures."), show("#l-r", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#l-b", "#l-r"]),
 NUM("Too late to close",
   "{n}When the pulmonary vascular resistance is above ten to twelve units per square metre, the lung vessels are damaged for good. Closing the defect no longer helps, so operation is contraindicated.",
   "n", "10–12", "units", ">", "PVR per m² above this: no operation", "the lung vessels are damaged for good"),
 WN("{a}A large defect is about the size of the aortic valve orifice or larger, not the pulmonary.",
    [W("a", "Size of the pulmonary valve orifice", "The **aortic** valve orifice.")]),
 R("Take home. {a}Big shunt, big left atrium; small defect, normal pressures; resistance too high, no operation. {answer}B, C and D.",
   [("a", "**PVR above 10–12**: too late")],
   "B, C, D"),
])
