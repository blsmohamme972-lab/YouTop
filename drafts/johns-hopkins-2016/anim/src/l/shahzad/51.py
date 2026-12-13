from sb import *
from atlas import *

GY, GH = 300, 300
svg = SVG("-200 40 1240 900", coarct() + artery("M672 170 C800 260 840 520 760 660", 10, "art", "col") + f"""
  <path id="up" d="M300 900 C290 640 300 400 420 300 C470 270 520 250 540 236 L540 90" fill="none" stroke="none"/>
  <path id="dn" d="M300 900 C290 640 300 400 420 300 C520 230 660 250 710 340 C750 420 740 600 740 900" fill="none" stroke="none"/>
  {gauge("gp", -160, GY, 80, GH, "#C0392B", "arm BP", 0.6)}{gauge("gf", 900, GY + 260, 80, GH, "#2F7D5B", "leg flow", 0.8)}
  {lab("l-c", 820, 150, ["coarctation"], (740, 480), "bad", frm=(830, 160))}
  {lab("l-u", -180, 120, ["above: high", "pressure"], cls="bad")}
  {lab("l-d", 860, 470, ["below: less", "flow"], cls="hl")}
  {lab("l-x", -180, 760, ["collaterals: intercostal", "and internal mammary"], cls="good")}
""")

save(51, "Coarctation of the aorta", "51", [
 Q("The question. A healthy two-year-old has uncomplicated coarctation just beyond the left subclavian artery. Which is decreased?",
   "Coarctation just distal to the **left subclavian**, a well child. Which is **decreased**?"),
 A("The correct answer is {reveal}A. {state}Blood flow in the lower body.",
   ["Blood flow in the lower body", "Blood flow in the upper body", "Blood pressure in the upper body", "Vascular resistance in the lower body", "Vascular resistance in the upper body"], 0,
   "Beyond the narrowing, **lower-body flow** falls."),
 DIV,
 D("Above and below",
   "{c}The narrowing lies just beyond the left subclavian artery. {u}Everything above it, the head and arms, is under high pressure. {d}Beyond it, the lower body receives less blood. {x}Collaterals grow, through the intercostal and internal mammary arteries, and carry blood around the narrowing. That is why the child can grow normally.",
   svg,
   [show("#l-c", "c", note="Coarctation distal to the left subclavian artery."), pulse("#co", at=0.4, times=2, scale=1.02),
    flow("#up", "u", count=6, dur=1.6, color="#C0392B", r=9, note="Upper-body hypertension."), to("#gpf", at=0.4, attr=gset(GY, GH, 0.92), dur=1.2), show("#l-u", at=0.4),
    flow("#dn", "d", count=3, dur=2.6, color="#C0392B", r=7, note="Reduced flow to the lower body."), to("#gff", at=0.4, attr=gset(GY + 260, GH, 0.4), dur=1.2), show("#l-d", at=0.4),
    drw("#col path", "x", dur=1.6, note="Intercostal and internal mammary collaterals."), to("#gff", at=1.4, attr=gset(GY + 260, GH, 0.6), dur=1.0), show("#l-x", at=0.6)],
   hidden=["#l-c", "#l-u", "#l-d", "#l-x"]),
 WN("Why not the others? {b}Upper-body flow is not reduced. {c}Upper-body pressure is raised. {d}And resistance falls in the lower body, not the reverse, as it opens to take what flow it can.",
    [W("b", "B · upper flow down", "**not** decreased"), W("c", "C · upper BP down", "**raised**"), W("d", "D, E · resistance", "not the **answer**")]),
 R("Take home. {a}High above, short below. {answer}Blood flow in the lower body is decreased.",
   [("a", "Arms **hypertensive**, legs **underperfused**")],
   "A · **Lower-body blood flow**"),
])
