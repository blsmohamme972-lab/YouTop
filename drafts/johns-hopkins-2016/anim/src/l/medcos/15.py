from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4("cleft") + f"""
  <g id="pp"><path {PATCH} d="M480 404 L520 404 L520 452 L480 452 Z"/><path {STITCH} d="M480 408 L480 448 M520 408 L520 448"/></g>
  <path id="cs" d="M612 476 L614 580" {STITCH} style="stroke-width:5"/>
  {lab("l-p", 130, 150, ["ostium primum:", "low, above the valves"], (496, 430), "", anchor="end")}
  {lab("l-c", 870, 560, ["cleft in the anterior", "mitral leaflet: it", "leaks back"], (612, 520), "bad")}
  {lab("l-r", 870, 120, ["repair: sutures close", "the cleft, a patch", "the defect"], (500, 420), "good")}
""")

save(15, "Ostium primum and the cleft mitral", "15", [
 Q("The question. Which atrial septal defect goes most often with mitral insufficiency?", "Which **ASD** goes with **mitral insufficiency**?"),
 A("The answer is {reveal}C. {state}The ostium primum defect.", ["Secundum defect", "Sinus venosus defect", "Ostium primum defect", "Coronary sinus defect"], 2,
   "**Ostium primum** defect."),
 DIV,
 D("A split leaflet",
   "{p}The ostium primum defect lies at the very bottom of the atrial septum, right above the valves. {c}Its anterior mitral leaflet is almost always cleft, split in two. Blood leaks back through the cleft into the left atrium. {r}At repair, sutures close the cleft, and a patch closes the defect, away from the conduction tissue.",
   svg,
   [show("#h-pri", "p", pop=True, note="Ostium primum: partial AV septal defect."), show("#l-p", at=0.3),
    pulse("#mva1", "c", times=2, scale=1.04), pulse("#mva2", at=0.0, times=2, scale=1.04), show("#l-c", at=0.4),
    flow("#f-mr", at=0.6, count=7, dur=1.6, color="#C0392B", r=8, note="Cleft anterior mitral leaflet: mitral regurgitation."),
    hide("#l-p", "r", dur=0.2), show("#cs", at=0.2, dur=0.6, note="Cleft sutured, patch on the defect."), show("#pp", at=0.8, dur=0.6), show("#l-r", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#pp", "#cs", "#l-p", "#l-c", "#l-r"]),
 WN("{a}Secundum and sinus venosus defects lie higher in the septum, and leave the mitral valve normal.",
    [W("a", "Secundum, sinus venosus", "Higher; mitral valve **normal**.")]),
 R("Take home. {a}Low defect, cleft mitral leaflet. {answer}The ostium primum defect goes with mitral insufficiency.",
   [("a", "Low hole, **cleft leaflet**, leak")],
   "C · **Ostium primum**"),
])
