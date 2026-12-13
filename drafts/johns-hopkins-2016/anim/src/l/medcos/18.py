from sb import *
from atlas import *
from h4 import h4
from parts import blob

BG = "#F3F0EA"
def pinch(ident, x, y, w):
    return (f'<g id="{ident}"><path d="M{x - w / 2 - 14} {y - 22} L{x - w / 2 + 12} {y} L{x - w / 2 - 14} {y + 22} Z" fill="{BG}"/>'
            f'<path d="M{x + w / 2 + 14} {y - 22} L{x + w / 2 - 12} {y} L{x + w / 2 + 14} {y + 22} Z" fill="{BG}"/></g>')
svg1 = SVG("-200 60 1540 880", DEFS
  + tube("M780 130 C660 118 520 118 400 128", 44, "ven", "inn") + tube("M400 110 L400 470", 60, "ven", "svc") + vol(blob(400, 560, 92), "ven", "ra")
  + tube("M690 330 L930 330", 40, "ven", "lpa") + tube("M690 400 L930 400", 40, "neu", "br")
  + tube("M790 520 C840 420 836 250 780 132", 36, "art", "vv") + pinch("pv1", 818, 366, 36)
  + tube("M650 540 L650 780", 36, "art", "dv") + pinch("pv3", 650, 650, 36)
  + '<path id="dia" d="M300 690 C500 610 800 610 1000 690" fill="none" stroke="#C97868" stroke-width="18" stroke-linecap="round"/>'
  + vol(blob(650, 830, 160, 70), "mus", "liver")
  + tube("M540 520 L800 520", 54, "art", "conf") + tube("M480 470 L560 508 M480 580 L560 532 M860 470 L780 508 M860 580 L780 532", 30, "art", "pvs")
  + f"""
  <text class="s" x="560" y="470">confluence</text><text class="s" x="960" y="336">left pulmonary artery</text><text class="s" x="960" y="406">left bronchus</text>
  <text class="s" x="830" y="850">to the portal system</text>
  {lab("l-1", 1000, 200, ["type I, supracardiac:", "the vertical vein", "can be squeezed"], (836, 366), "bad")}
  {lab("l-3", 290, 640, ["type III, infracardiac:", "through the diaphragm,", "almost always", "obstructed"], (630, 650), "bad", anchor="end")}
""")
svg2 = SVG("-200 30 1480 900", h4() + pinch("ps", 880, 318, 34) + f"""
  <g id="mem"><path d="M540 380 C600 300 700 300 770 350" fill="none" stroke="#7C3A30" stroke-width="16" stroke-linecap="round" stroke-dasharray="120 30 400"/></g>
  {lab("l-s", 870, 150, ["pulmonary vein", "stenosis"], (880, 318), "bad")}
  {lab("l-m", 870, 560, ["cor triatriatum: a", "membrane with a small", "hole divides the left", "atrium"], (700, 318), "bad")}
""")

save(18, "Obstructed pulmonary venous return", "18", [
 Q("The question. Obstruction to pulmonary venous return goes with which of these anomalies?", "Which anomalies **obstruct pulmonary venous return**?"),
 A("The answers are {reveal}B, C, D and E. {state}Infracardiac and supracardiac total anomalous connection, pulmonary vein stenosis, and cor triatriatum.",
   ["PAPVC to the SVC", "Infracardiac (type III) TAPVC", "Pulmonary vein stenosis", "Cor triatriatum", "Supracardiac (type I) TAPVC"], [1, 2, 3, 4],
   "**B, C, D, E**."),
 DIV,
 D("Obstructed on the way",
   "{c}In total anomalous connection, the pulmonary veins join a confluence behind the heart. {u}In type one, a vertical vein rises to the innominate vein, and can be squeezed between the left pulmonary artery and the bronchus. {d}In type three, the vein runs down through the diaphragm to the portal system: almost always obstructed.",
   svg1,
   [show("#conf", "c", dur=0.6), show("#pvs", at=0.2, dur=0.6, note="TAPVC: the pulmonary veins drain to a confluence."),
    show("#vv", "u", dur=0.8, note="Type I: a vertical vein to the innominate vein."), show("#pv1", at=1.0, pop=True), show("#l-1", at=1.2),
    show("#dv", "d", dur=0.8, note="Type III: down through the diaphragm, almost always obstructed."), show("#pv3", at=1.0, pop=True), show("#l-3", at=1.2)],
   hidden=["#conf", "#pvs", "#vv", "#pv1", "#dv", "#pv3", "#l-1", "#l-3"]),
 D("Obstructed at the heart",
   "{s}The veins themselves can be narrowed: pulmonary vein stenosis. {m}In cor triatriatum, a membrane with a small hole divides the left atrium in two, and holds back the flow from the veins.",
   svg2,
   [show("#ps", "s", pop=True, note="Congenital pulmonary vein stenosis."), show("#l-s", at=0.3),
    drw("#mem path", "m", dur=1.2, note="Cor triatriatum: an obstructing membrane in the left atrium."), show("#l-m", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#ps", "#mem", "#l-s", "#l-m"]),
 WN("{a}A partial anomalous connection of one or two veins to the superior vena cava is usually not obstructed.",
    [W("a", "PAPVC to the SVC", "Usually **not obstructed**.")]),
 R("Take home. {a}Squeezed, through the diaphragm, narrow, or behind a membrane. {answer}B, C, D and E.",
   [("a", "Squeezed, **through the diaphragm**, narrow, membrane")],
   "B, C, D, E"),
])
