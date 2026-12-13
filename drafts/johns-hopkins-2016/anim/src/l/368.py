from sb import *
from atlas import *

GY, GH = 600, 260
svg = SVG("-200 30 1110 920", ext(glenn=True) + f"""
  <path id="f1" d="M300 80 L300 300 C260 318 180 322 112 338" fill="none" stroke="none"/><path id="f2" d="M300 80 L300 300 C380 312 600 300 828 345" fill="none" stroke="none"/>
  <path id="f3" d="M300 940 L300 720 C292 650 262 600 244 540" fill="none" stroke="none"/>
  {gauge("gv", 800, GY, 84, GH, "#C97868", "volume load", 0.95)}
  {lab("l-g", -180, 110, ["Bidirectional Glenn:", "the upper vein joins", "the pulmonary artery"], cls="hl")}
  {lab("l-b", -180, 110, ["Venous blood runs", "to both lungs,", "not through the heart"], cls="hl")}
  {lab("l-v", -180, 470, ["the ventricle", "pumps less"], cls="good", lh=34)}
  {lab("l-h", -180, 800, ["Hepatic blood still", "misses the lungs:", "malformations can form"], cls="bad")}
""")

save(368, "Single ventricle", "77.4", [
 Q("The question. Which is correct regarding bidirectional cavopulmonary shunting?",
   "Which is correct regarding **bidirectional cavopulmonary shunting**?"),
 A("The correct answer is {reveal}B. {state}Systemic venous blood is diverted to the lungs, reducing the volume load on the single ventricle.",
   ["The venous blood that enters the pulmonary artery is less desaturated", "Systemic venous blood is diverted to the lungs, reducing the volume load on the ventricle",
    "Creation of the shunt does not require occlusion of the SVC", "The shunt reduces the formation of pulmonary arteriovenous malformations", "Aortopulmonary collateral vessels reduce the volume load on the heart"], 1,
   "Venous blood goes **straight to the lungs**: less **volume load**."),
 DIV,
 D("Past the heart",
   "{g}In a bidirectional Glenn, the superior vena cava is divided and sewn to the right pulmonary artery. {b}Venous blood from the head and arms runs straight into both lungs, bypassing the heart. {v}The single ventricle no longer pumps the pulmonary flow as well, so its volume load falls, and oxygenation improves. {h}Blood from the inferior vena cava and the liver still misses the lungs. Without it, pulmonary arteriovenous malformations can form.",
   svg,
   [pulse("#gst", "g", times=3, scale=1.1, note="The superior vena cava, end to side on the right pulmonary artery."), show("#l-g", at=0.2),
    flow("#f1", "b", count=4, dur=1.8, color="#3F4D94", r=9, note="Bidirectional: the blood reaches both lungs."), flow("#f2", at=0.2, count=5, dur=2.2, color="#3F4D94", r=9), hide("#l-g", dur=0.2), show("#l-b", at=0.3),
    to("#gvf", "v", attr=gset(GY, GH, 0.55), dur=1.6, note="The ventricle pumps the systemic flow only: its volume load falls."), show("#l-v", at=0.4), pulse("#vent", at=0.4, times=2, scale=0.97),
    flow("#f3", "h", count=4, dur=1.8, color="#3F4D94", r=9, note="No hepatic venous blood in the lungs: arteriovenous malformations."), show("#l-h", at=0.3), hide("#l-b", dur=0.2)],
   hidden=["#l-g", "#l-b", "#l-v", "#l-h"]),
 WN("Why not the others? {a}Blood from the upper vein is the most desaturated. {c}The vein must be clamped or shunted while it is joined. {d}Malformations are a risk, not a benefit. {e}And collaterals add to the volume load.",
    [W("a", "A · less desaturated", "the **most** desaturated"), W("c", "C · no occlusion of the SVC", "it is **clamped** or shunted"), W("d", "D · fewer malformations", "they can **form**"), W("e", "E · collaterals reduce load", "they **add** to it")]),
 R("Take home. {a}The Glenn feeds the lungs without the pump. {answer}Systemic venous blood is diverted to the lungs, reducing the volume load on the single ventricle.",
   [("a", "SVC to the lungs: the ventricle is **unloaded**")],
   "B · **Less volume load** on the ventricle"),
])
