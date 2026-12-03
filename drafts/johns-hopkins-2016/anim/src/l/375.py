from sb import *
from atlas import *

svg = SVG("-60 40 1080 880", coarct() + f"""
  <path id="fa" fill="none" stroke="none" d="{AO_ARCH}"/><path id="fd" fill="none" stroke="none" d="M616 606 C650 574 682 534 712 500 C744 540 740 700 740 890"/>
  <g id="l-f"><path class="lead" d="M254 420 L196 420"/><circle class="dot" cx="196" cy="420" r="5"/><text class="s" x="-46" y="380">before birth,</text><text class="s" x="-46" y="412">little flow</text><text class="s" x="-46" y="444">takes this road</text></g>
  <g id="l-d"><path class="lead" d="M624 616 L560 690"/><circle class="dot" cx="560" cy="690" r="5"/><text class="s" x="380" y="730">the duct carries</text><text class="s" x="380" y="762">most of the flow</text></g>
  <g id="l-i"><path class="lead" d="M790 400 L840 350"/><circle class="dot" cx="840" cy="350" r="5"/><text class="s" x="812" y="290">the isthmus</text><text class="s" x="812" y="322">stays narrow</text></g>
  <g id="l-c"><text class="bad big" x="-46" y="700">Coarctation</text><text class="s" x="-46" y="740">just opposite</text><text class="s" x="-46" y="772">the duct</text></g>
""")

save(375, "Coarctation of the aorta", "79.1", [
 Q("The question. Which is not associated with coarctation of the aorta?",
   "Which is **not associated** with **coarctation of the aorta**?"),
 A("The answer is {reveal}C. {state}A partial atrioventricular septal defect is not associated with coarctation.",
   ["VSD", "Bicuspid aortic valve", "Partial atrioventricular septal defect", "Taussig-Bing anomaly", "Shone complex"], 2,
   "**Partial AV septal defect** is not an associate."),
 DIV,
 D("An arch starved of flow",
   "{f}Before birth, little blood passes through the left heart and the arch. {d}Most reaches the descending aorta through the duct. {i}Any lesion that cuts the flow through the left heart still further leaves the isthmus narrow: {c}a coarctation, just opposite the duct.",
   svg,
   [flow("#fa", "f", until="i", count=2, dur=4.0, color="#7A1810", r=7, note="Fetal circulation: little flow through the left heart and the aortic arch."), show("#l-f", at=0.4),
    flow("#fd", "d", until="i", count=7, dur=2.2, color="#4C2C44", r=8, note="Most of the flow to the descending aorta comes through the ductus."), show("#l-d", at=0.4),
    show("#l-i", "i", note="Reduced flow through the left heart: a narrow isthmus."), hide("#l-f", dur=0.3),
    show("#co", "c", dur=0.9, note="Coarctation: a narrowing opposite the ductus."), hide("#l-i", dur=0.3), show("#l-c", at=0.4)],
   hidden=["#co", "#l-f", "#l-d", "#l-i", "#l-c"]),
 P("The company it keeps",
   "{a}So coarctation travels with a bicuspid aortic valve, its most frequent partner. {b}With a ventricular septal defect. {c}With the Taussig Bing heart, and Shone complex, a chain of left sided obstructions. {d}And with Turner syndrome.",
   [I("a", "**Bicuspid aortic valve**: the most frequent"), I("b", "**Ventricular septal defect**"), I("c", "**Taussig-Bing** anomaly, **Shone** complex"), I("d", "**Turner** syndrome")]),
 R("Take home. {a}Coarctation keeps company with lesions that starve the left heart and arch of flow. {answer}A partial atrioventricular septal defect is not one of them.",
   [("a", "Less flow before birth, **a narrow isthmus**")],
   "C · **Partial AVSD: not associated**"),
])
