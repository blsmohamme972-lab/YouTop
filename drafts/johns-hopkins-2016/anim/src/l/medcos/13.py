from sb import *
from atlas import *
from h4 import h4

svg1 = SVG("-200 30 1480 900", h4() + f"""
  {lab("l-sv", 130, 150, ["sinus venosus:", "high, at the SVC"], (488, 280), "", anchor="end")}
  {lab("l-sec", 870, 150, ["secundum: the middle,", "the fossa ovalis"], (510, 356), "")}
  {lab("l-pri", 870, 560, ["ostium primum: low,", "above the valves"], (512, 430), "")}
""")
svg2 = SVG("-200 30 1480 900", h4() + tube("M-60 186 C80 190 200 190 296 186", 40, "art", "apv") + f"""
  <path id="fa" d="M-60 186 C80 190 200 190 296 186 C320 196 330 230 334 270 C360 290 430 282 486 280" fill="none" stroke="none"/>
  <g id="baf"><path {PATCH} d="M296 252 C380 252 450 258 516 258 L516 304 C450 304 380 300 296 296 Z"/><path {STITCH} d="M300 256 C380 256 450 262 512 262"/></g>
  {lab("l-v", 130, 300, ["right upper pulmonary", "vein drains into", "the SVC"], (40, 190), "bad", anchor="end", frm=(60, 270))}
  {lab("l-p", 870, 120, ["repair: a patch closes", "the hole and baffles", "the veins to the left", "atrium"], (470, 278), "good")}
""")

save(13, "Sinus venosus and PAPVR", "13", [
 Q("The question. Which atrial septal defect goes most often with partial anomalous pulmonary venous return?", "Which **ASD** goes with **PAPVR**?"),
 A("The answer is {reveal}B. {state}The sinus venosus defect.",
   ["Secundum defect", "Sinus venosus defect", "Ostium primum defect", "Complete AV canal defect", "Coronary sinus defect"], 1, "**Sinus venosus** defect."),
 DIV,
 D("Where the hole lies",
   "{s}Atrial septal defects are named by where they lie. The secundum defect is in the middle, at the fossa ovalis. {p}The ostium primum defect is low, just above the valves. {v}The sinus venosus defect is high, where the superior vena cava enters.",
   svg1,
   [show("#h-sec", "s", pop=True, note="Secundum: fossa ovalis."), show("#l-sec", at=0.3),
    hide("#h-sec", "p", dur=0.3), show("#h-pri", at=0.3, pop=True, note="Ostium primum: low, above the AV valves."), show("#l-pri", at=0.5),
    hide("#h-pri", "v", dur=0.3), show("#h-sv", at=0.3, pop=True, note="Sinus venosus: high, at the SVC entry."), show("#l-sv", at=0.5)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#l-sv", "#l-sec", "#l-pri"]),
 D("The veins that come with it",
   "{v}Beside a sinus venosus defect, the right upper pulmonary vein drains into the superior vena cava. {p}The repair is a patch that closes the hole and baffles these veins into the left atrium.",
   svg2,
   [show("#apv", "v", dur=0.6), flow("#fa", at=0.4, count=6, dur=2.2, color="#C0392B", r=8, note="PAPVR: right upper pulmonary vein into the SVC."), show("#l-v", at=0.6),
    show("#baf", "p", dur=0.8, note="Patch closes the defect and baffles the veins to the LA."), show("#l-p", at=0.5)],
   hidden=["#h-sec", "#h-pri", "#h-vsd", "#apv", "#baf", "#l-v", "#l-p"]),
 R("Take home. {a}High defect, wrong veins. {answer}The sinus venosus defect goes with partial anomalous veins.",
   [("a", "High at the SVC, **veins drain wrongly**")],
   "B · **Sinus venosus**"),
])
