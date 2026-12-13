from sb import *
from atlas import *
from h4 import h4

UV = "M204 496 L786 496 C774 646 664 800 528 852 C470 830 300 760 204 496 Z"
svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="uv" d="{UV}" fill="{MIX}" stroke="#A9574A" stroke-width="3"/>
  <g id="rud"><path d="M260 560 C280 640 300 700 330 740 L360 730 C330 690 310 640 300 560 Z" fill="#F3D3C4" stroke="#A9574A" stroke-width="3"/></g>
  <path id="fin1" d="M330 420 C360 520 420 600 480 680" fill="none" stroke="none"/>
  <path id="fin2" d="M670 420 C640 520 580 600 520 680" fill="none" stroke="none"/>
  {lab("l-u", 870, 560, ["both inlet valves open", "into one ventricle,", "usually a left one"], (600, 640), "")}
  {lab("l-h", 130, 400, ["a chamber is a ventricle", "only if it receives at", "least half an inlet valve"], (300, 600), "hl", anchor="end")}
""")

save(109, "The univentricular heart", "109", [
 Q("The question. A cyanotic infant has a univentricular heart on echocardiography. Which statements are true?", "**Univentricular heart**, cyanotic infant: which are true?"),
 A("The answers are {reveal}B, C, D and E. {state}The half-valve rule, a Blalock-Taussig shunt, the Fontan as the final repair, and heart failure without pulmonary stenosis.",
   ["Commonest: double-inlet right ventricle", "A ventricle receives at least half an inlet valve", "Good candidate for a BT shunt", "Fontan: caval blood to the lungs", "No pulmonary stenosis: heart failure"], [1, 2, 3, 4],
   "**B, C, D, E**."),
 DIV,
 D("One pumping chamber",
   "{u}In a univentricular heart, both inlet valves open into one ventricle, most often a left one. {h}A chamber counts as a ventricle only if it receives at least half of an inlet valve.",
   svg,
   [show("#uv", "u", dur=0.8), flow("#fin1", at=0.6, count=4, dur=1.2, color="#2D6CB0", r=8), flow("#fin2", at=0.6, count=4, dur=1.2, color="#C0392B", r=8, note="Double inlet: both AV valves into one ventricle."), show("#l-u", at=0.8),
    show("#rud", "h", dur=0.6, note="The 50% rule."), show("#l-h", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#uv", "#rud", "#l-u", "#l-h"]),
 CMP("It depends on the lungs",
   "{c}With pulmonary stenosis, the infant is blue, and a Blalock-Taussig shunt helps. {f}Without it, the lungs are flooded, and the infant presents in heart failure. Either way, the final repair is the Fontan.",
   SIDE("c", "Pulmonary stenosis", "", ["Cyanosis", "Blalock-Taussig shunt", "Later: Fontan"]),
   SIDE("f", "No stenosis", "bad", ["Heart failure", "Too much lung flow", "Later: Fontan"])),
 WN("{a}The commonest form is a double-inlet left ventricle, so statement A is false.",
    [W("a", "Double-inlet right ventricle", "**Left** is commonest.")]),
 R("Take home. {a}Half a valve makes a ventricle; the lungs decide the first step; Fontan at the end. {answer}B, C, D and E.",
   [("a", "UVH: **shunt**, then **Fontan**")],
   "B, C, D, E"),
])
