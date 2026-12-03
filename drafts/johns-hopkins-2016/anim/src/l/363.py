from sb import *
from atlas import *

gl = SVG("-110 30 1030 900", ext("pavsd", cor=False, glenn=True) + """
  <path id="fa" fill="none" stroke="none" d="M300 96 L300 290 C270 322 210 328 156 332"/><path id="fb" fill="none" stroke="none" d="M300 96 L300 290 C360 312 560 296 650 318 C720 302 800 312 868 338"/>
  <g id="l-g"><path class="lead" d="M262 300 L110 230"/><circle class="dot" cx="110" cy="230" r="5"/><text class="s" x="-96" y="130">superior vena cava</text><text class="s" x="-96" y="162">sewn to the</text><text class="s" x="-96" y="194">pulmonary artery</text></g>
  <g id="l-f"><text class="big" x="-96" y="836">No pump behind it</text><text class="s" x="-96" y="876">venous pressure alone</text></g>
  <g id="l-r"><text class="good big" x="-96" y="836">Needs a low resistance</text><text class="s" x="-96" y="876">in the lungs</text></g>
""")
C = (330, 470)
txt = lambda i, cls, big, a, b: f'<g id="{i}"><text class="{cls} big" x="630" y="330">{big}</text><text class="s" x="630" y="372">{a}</text><text class="s" x="630" y="404">{b}</text></g>'
ar = SVG("30 150 1000 760", f"""
  {DEFS}{ground(330, 748, 250)}{arteriole(*C, r=62)}
  <g id="l-m"><path class="lead" d="M500 380 L620 250"/><circle class="dot" cx="620" cy="250" r="5"/><text class="s" x="630" y="230">thick muscle,</text><text class="s" x="630" y="262">narrow lumen</text></g>
  {txt("l-h", "bad", "Before 3 months", "passive flow cannot pass:", "more hypoxia")}{txt("l-o", "good", "3 to 6 months", "resistance has fallen:", "time for stage two")}
  <text class="mono" x="330" y="820" text-anchor="middle">A SMALL PULMONARY ARTERY</text>
""")

save(363, "Hypoplastic left heart syndrome", "76.4", [
 Q("The question. Which is correct regarding stage two reconstruction for hypoplastic left heart syndrome?",
   "Which is correct regarding **stage II reconstruction for HLHS**?"),
 A("The correct answer is {reveal}B. {state}A cavopulmonary anastomosis before three months of age is associated with increased hypoxia.",
   ["A Glenn shunt is preferred for patients eventually requiring a lateral tunnel operation", "A cavopulmonary anastomosis before 3 months of age is associated with increased hypoxia",
    "The hemi-Fontan procedure sets the patient up for an extracardiac conduit", "The SVC is anastomosed as far laterally as possible during the Glenn procedure", "Partial bypass is required for the hemi-Fontan procedure"], 1,
   "Cavopulmonary anastomosis **before 3 months**: more **hypoxia**."),
 DIV,
 D("A connection with no pump",
   "{g}In the Glenn operation, the superior vena cava is sewn to the pulmonary artery. {f}No ventricle pushes this blood: it drains through the lungs by venous pressure alone. {r}So it only works when the lung resistance is low.",
   gl,
   [show("#l-g", "g", note="Bidirectional Glenn: superior vena cava to the right pulmonary artery."), pulse("#gst", at=0.3), flow("#fa", at=0.6, until="r", count=4, dur=2.6, color="#2C3670", r=8), flow("#fb", at=0.9, until="r", count=6, dur=3.4, color="#2C3670", r=8),
    show("#l-f", "f", note="Passive flow: no ventricle drives blood through the lungs."),
    hide("#l-f", "r", dur=0.3), show("#l-r", note="It depends on a low pulmonary vascular resistance."), flow("#fa", count=3, dur=2.6, color="#2C3670", r=8), flow("#fb", count=4, dur=3.4, color="#2C3670", r=8)],
   hidden=["#l-g", "#l-f", "#l-r"]),
 D("The newborn lung is not ready",
   "{n}At birth, the small pulmonary arteries have thick muscle and a narrow lumen. {h}Before three months, passive flow cannot get through, and the baby turns more hypoxic. {o}By three to six months the resistance has fallen: that is the time for stage two.",
   ar,
   [show("#l-m", "n", note="Neonatal pulmonary arteries: thick media, high resistance."),
    hide("#l-m", "h", dur=0.3), show("#l-h", note="Before 3 months: a cavopulmonary anastomosis gives more hypoxia."), pulse("#lumen", at=0.3),
    hide("#l-h", "o", dur=0.3), to("#lumen", attr={"d": ring(*C, 150)}, dur=1.8, note="By 3 to 6 months the resistance has fallen: stage II."), to("#endo", attr={"d": ring(*C, 162)}, dur=1.8), show("#l-o", at=0.8)],
   hidden=["#l-m", "#l-h", "#l-o"]),
 WN("{a}The Glenn suits a later extracardiac conduit, {c}while the hemi Fontan sets up a lateral tunnel. {e}And the hemi Fontan needs full bypass, often with a short arrest.",
    [W("a", 0, "Glenn: leads to an **extracardiac conduit**"), W("c", 2, "Hemi-Fontan: sets up a **lateral tunnel**"), W("e", 4, "Hemi-Fontan: **full** bypass")]),
 R("Take home. {a}Passive flow needs a lung with low resistance. {answer}A cavopulmonary anastomosis before three months of age brings more hypoxia.",
   [("a", "Stage II at **3 to 6 months**")],
   "B · **Before 3 months: more hypoxia**"),
])
