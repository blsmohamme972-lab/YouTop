from sb import *
from atlas import *
from parts import blob, badge

BG = "#F3F0EA"
svg = SVG("60 40 1120 900", DEFS + tube("M150 360 C300 340 420 330 520 320", 46, "ven", "pa")
  + vol(blob(640, 330, 150, 120), "art", "la") + tube("M490 560 L790 560", 60, "art", "conf") + tube("M420 500 L500 545 M420 620 L500 575 M860 500 L780 545 M860 620 L780 575", 30, "art", "pvs")
  + f"""
  <path id="anas" d="M560 452 C600 440 680 440 720 452 L720 530 L560 530 Z" fill="#E7A193"/><path d="M560 458 C600 446 680 446 720 458" {STITCH}/><path d="M560 528 L720 528" {STITCH}/>
  <g id="nar"><path d="M540 470 L590 492 L540 514 Z" fill="{BG}"/><path d="M740 470 L690 492 L740 514 Z" fill="{BG}"/></g>
  {gauge("pg", 980, 200, 90, 420, "#C0392B", "PA pressure", 0.3)}
  <text class="s" x="200" y="300">pulmonary artery</text><text class="s" x="580" y="190">left atrium</text><text class="s" x="560" y="660">confluence</text>
  {badge("b-c", 120, 760, "early: pulmonary hypertensive crisis", "#C0392B")}
  {badge("b-t", 120, 820, "sedation · ventilation · nitric oxide", "#2F7D5B")}
  {badge("b-o", 120, 760, "late: pulmonary venous obstruction, ~1 in 10", "#C0392B")}
""")

save(19, "After TAPVC repair", "19", [
 Q("The question. Which complications follow repair of total anomalous pulmonary venous connection?", "Complications after **TAPVC repair**?"),
 A("The answers are {reveal}B and D. {state}An acute pulmonary hypertensive crisis, and pulmonary venous obstruction.",
   ["Complete heart block", "Acute pulmonary hypertensive crisis", "Pleural effusions", "Pulmonary venous obstruction"], [1, 3], "**Crisis** and **venous obstruction**."),
 DIV,
 D("The new connection",
   "{j}At repair, the confluence behind the heart is joined to the left atrium. {c}Early on, the small muscular pulmonary arteries of these infants react violently: a pulmonary hypertensive crisis. It is treated with sedation, ventilation and nitric oxide. {o}Later, the anastomosis or the veins themselves can narrow, in about one patient in ten.",
   svg,
   [show("#anas", "j", dur=0.8, note="The confluence anastomosed to the left atrium."),
    to("#pgf", "c", attr=gset(200, 420, 1.0), dur=1.0, note="Acute pulmonary hypertensive crisis."), pulse("#pa", at=0.3, times=3, scale=1.04), show("#b-c", at=0.4, pop=True), show("#b-t", at=1.6, pop=True),
    to("#pgf", "o", attr=gset(200, 420, 0.3), dur=0.6), hide("#b-c", at=0.0, dur=0.2), hide("#b-t", at=0.0, dur=0.2), show("#nar", at=0.4, pop=True, note="Late pulmonary venous obstruction."), show("#b-o", at=0.6, pop=True)],
   hidden=["#anas", "#nar", "#b-c", "#b-t", "#b-o"]),
 WN("{a}Complete heart block is not typical: the repair is away from the conduction tissue. {c}Pleural effusions are not a characteristic complication of this repair.",
    [W("a", "Complete heart block", "Repair is **away** from the conduction tissue."), W("c", "Pleural effusions", "**Not characteristic**.")]),
 R("Take home. {a}Reactive lung arteries early, a narrowing late. {answer}A hypertensive crisis, and venous obstruction.",
   [("a", "Early **crisis**, late **obstruction**")],
   "B, D"),
])
