from sb import *
from atlas import *

LSVC = tube("M840 0 L840 380 C840 440 800 470 760 486", 60, "ven", "lsvc", cap="round")
svg = SVG("-190 -40 1160 1000", ext(back=LSVC) + f"""
  <g id="cn">{tube("M120 60 C200 80 260 120 290 160", 18, "gold", cap="round")}{tube("M110 820 C200 800 260 760 290 720", 18, "gold", cap="round")}
    <path d="M266 150 L334 150 M266 730 L334 730" stroke="#25282D" stroke-width="9" stroke-linecap="round"/></g>
  <path id="fl" d="M840 0 L840 380 C840 440 800 470 760 486 C740 520 720 540 700 560" fill="none" stroke="none"/>
  <ellipse id="pool" cx="700" cy="600" rx="90" ry="40" fill="#3F4D94" opacity=".75"/>
  {lab("l-c", -170, 120, ["Both venae cavae are", "cannulated and snared:", "the heart should be dry"], (290, 160), "", frm=(100, 210))}
  {lab("l-l", -170, 120, ["Yet blood keeps welling", "into the left atrium"], (700, 600), "bad", frm=(100, 150))}
  {lab("l-u", -170, 120, ["a left SVC drains into", "it, through an", "unroofed coronary sinus"], (840, 220), "hl", frm=(100, 150))}
""")

save(95, "Unroofed coronary sinus", "95", [
 Q("The question. During repair of a partial AV canal in a 3-year-old, despite bicaval cannulation, blood keeps filling the left atrial field. What is the most likely diagnosis?",
   "**Bicaval cannulation**, yet blood keeps filling the **left atrium**. Most likely?"),
 A("The correct answer is {reveal}B. {state}An unroofed coronary sinus.",
   ["Persistent systemic venous return", "Unroofed coronary sinus", "A second ASD", "Absent coronary sinus", "Persistent ductus venosus"], 1,
   "An **unroofed coronary sinus**."),
 DIV,
 D("A vein the cannulas miss",
   "{c}Both venae cavae are cannulated, so the systemic venous blood should be drained away from the heart. {l}If blood still wells into the left atrium, a systemic vein must be draining straight into it. {u}That is the classic picture of an unroofed coronary sinus: a persistent left superior vena cava reaches the left atrium through it. A left superior vena cava is more common with atrioventricular canal defects.",
   svg,
   [show("#cn", "c", dur=0.6, note="Bicaval cannulation with snares."), show("#l-c", at=0.3),
    show("#pool", "l", dur=0.6, note="Persistent return into the left atrial field."), to("#pool", at=0.6, attr={"rx": 140, "ry": 60}, dur=2.0), hide("#l-c", dur=0.2), show("#l-l", at=0.3),
    pulse("#lsvc", "u", times=2, scale=1.02, note="LSVC to the LA via an unroofed coronary sinus (right-to-left shunt)."), flow("#fl", at=0.4, count=6, dur=2.0, color="#3F4D94", r=10), hide("#l-l", dur=0.2), show("#l-u", at=0.3)],
   hidden=["#cn", "#pool", "#l-c", "#l-l", "#l-u"]),
 WN("Why not the others? {c}A second atrial defect would not bring blood once both cavae are drained. {d}An absent coronary sinus, {e}or a ductus venosus, would not explain blood in the left atrium.",
    [W("c", "C · a second ASD", "both cavae are **drained**"), W("d", "D · absent sinus", "no **source**"), W("e", "E · ductus venosus", "below the **diaphragm**, drained by the IVC")]),
 R("Take home. {a}Blood in the left atrium despite both cavae drained: a vein enters it directly. {answer}Suspect an unroofed coronary sinus.",
   [("a", "AV canal + LA filling: **left SVC, unroofed sinus**")],
   "B · **Unroofed coronary sinus**"),
])
