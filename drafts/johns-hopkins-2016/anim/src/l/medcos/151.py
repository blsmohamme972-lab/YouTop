from sb import *
from atlas import *
from apot import ap, ion, MEMB

svg = SVG("60 160 1180 800", ap() + MEMB + f"""
  {ion("na", 300, 730, "Na+", "#C0392B")}
  {ion("ca", 450, 730, "Ca++", "#2D6CB0")}
  {ion("k", 640, 730, "K+", "#2F7D5B", down=False)}
  {lab("l-0", 380, 220, ["fast sodium channels open:", "the upstroke"], (312, 270), "bad")}
  {lab("l-2", 620, 290, ["slow calcium channels:", "the plateau"], (500, 312), "")}
  {lab("l-3", 700, 440, ["potassium leaves:", "rapid repolarization"], (630, 470), "good")}
""")

save(151, "The ions of a heartbeat", "151", [
 Q("The question. Which statements about the physiology of arrhythmias are true?", "**Arrhythmia physiology**: which are true?"),
 A("The answers are {reveal}A, C and D. {state}A stimulus opens fast sodium and slow calcium channels; potassium leaving repolarizes the cell; and, in the book, low potassium outside raises automaticity.",
   ["Stimulus opens Na fast and Ca slow channels", "Refractory: only Ca channels closed", "K egress: rapid repolarization", "Hypokalaemia raises automaticity", "Catecholamines raise K outflow"], [0, 2, 3], "**A, C, D**."),
 DIV,
 D("One action potential",
   "{r}At rest the cell is at about minus ninety. {n}A stimulus opens the fast sodium channels, sodium rushes in, and the voltage shoots up. {c}Then slow calcium channels open, and calcium coming in holds a plateau. {k}Finally potassium leaves the cell, and that outflow brings the rapid repolarization.",
   svg,
   [show("#ax", "r", dur=0.4), show("#memb", at=0.2, dur=0.4), drw("#p4", at=0.4, dur=0.8),
    drw("#p0", "n", dur=0.5, note="Sodium in: the upstroke."), show("#na", at=0.3, pop=True), show("#l-0", at=0.6),
    drw("#p2", "c", dur=1.4, note="Calcium in: the plateau."), show("#ca", at=0.3, pop=True), show("#l-2", at=0.8),
    drw("#p3", "k", dur=1.4, note="Potassium out: repolarization."), show("#k", at=0.3, pop=True), show("#l-3", at=0.8)],
   hidden=["#ax", "#memb", "#p4", "#p0", "#p2", "#p3", "#na", "#ca", "#k", "#l-0", "#l-2", "#l-3"]),
 P("Potassium and automaticity",
   "{h}In the book, low potassium outside the cell makes it more excitable, and so raises automaticity. {c}So after heart surgery, potassium is kept up.",
   [I("h", "Hypokalaemia", "more automaticity", "bad"), I("c", "After surgery", "keep potassium up", "good")]),
 WN("{b}In the effective refractory period, the fast sodium channels are inactivated, not only the calcium channels. {e}And catecholamines do not act by pushing potassium out of the cell.",
    [W("b", "Only Ca channels closed", "The **sodium** channels are inactivated."), W("e", "Catecholamines raise K outflow", "**Not** their action.")]),
 R("Take home. {a}Sodium in, calcium holds, potassium out. {answer}A, C and D.",
   [("a", "**Na** in, **Ca** plateau, **K** out")],
   "A, C, D"),
])
