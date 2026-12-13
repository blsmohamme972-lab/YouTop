from sb import *
from atlas import *

svg = SVG("-60 40 1080 900", coarct() + f"""
  <g id="scar"><path d="M690 420 L790 420 M690 540 L790 540" stroke="#8F8A80" stroke-width="5" stroke-dasharray="8 8"/></g>
  <g id="wire"><path d="M740 900 L740 120" stroke="#4E545B" stroke-width="5"/></g>
  <ellipse id="bal" cx="740" cy="480" rx="16" ry="70" fill="#9FC3E6" stroke="#2D6CB0" stroke-width="5" opacity=".9"/>
  <g id="arm"><rect x="-40" y="130" width="230" height="56" rx="12" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><text x="75" y="168" text-anchor="middle" style="font-size:26px;font-weight:600;fill:#C0392B">arm: high</text>
   <rect x="-40" y="200" width="230" height="56" rx="12" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><text x="75" y="238" text-anchor="middle" style="font-size:26px;font-weight:600;fill:#2D6CB0">leg: low</text></g>
  {lab("l-r", -40, 340, ["The narrowing", "comes back after", "repair"], (720, 480), "bad", frm=(180, 360))}
  {lab("l-g", -40, 340, ["a pressure gradient,", "arms over legs"], cls="hl")}
  {lab("l-b", -40, 340, ["A balloon on a wire", "opens it from inside:", "no second operation"], cls="good")}
""")

save(98, "Recurrent coarctation", "98", [
 Q("The question. How is recurrent coarctation of the aorta best treated?",
   "**Recurrent coarctation** is best treated by"),
 A("The correct answer is {reveal}A. {state}Balloon dilatation.",
   ["Balloon dilatation", "Surgical revision", "Axillary-femoral bypass", "Subclavian flap turndown", "Antihypertensive medication"], 0,
   "**Balloon dilatation**."),
 DIV,
 D("Open it from the inside",
   "{r}Coarctation can recur after any repair, most often when the first operation was done in early infancy. {g}It shows as a pressure gradient between the arms and the legs. {b}A second operation is difficult: there are adhesions and large collaterals, and the spinal cord is at risk. So a balloon dilatation is the first choice.",
   svg,
   [show("#scar", "r", dur=0.6, note="Recoarctation after repair, commonest after infant repair."), pulse("#co", at=0.4, times=2, scale=1.0), show("#l-r", at=0.3),
    show("#arm", "g", pop=True, note="Arm-leg pressure gradient."), hide("#l-r", dur=0.2), show("#l-g", at=0.3),
    drw("#wire path", "b", dur=0.8, note="Balloon angioplasty: first-line for recurrent coarctation."), show("#bal", at=0.8, dur=0.3), to("#bal", at=1.1, attr={"rx": 58}, dur=1.2), hide("#co", at=1.6, dur=0.6), hide("#l-g", dur=0.2), show("#l-b", at=0.3)],
   hidden=["#scar", "#bal", "#arm", "#l-r", "#l-g", "#l-b"]),
 CH("If the balloon fails",
   "{a}Balloon dilatation comes first. {b}Surgical revision is the second choice, when dilatation fails. {c}Medicines treat the pressure, but leave the narrowing.",
   [I("a", "1 · **balloon** dilatation", tone="good", icon="check"), I("b", "2 · **surgical** revision"), I("c", "Medicines alone: the obstruction **stays**", tone="bad", icon="alert")]),
 R("Take home. {a}Re-operating on a coarctation means adhesions, collaterals and the spinal cord. {answer}Balloon dilatation first.",
   [("a", "Recoarctation: **balloon first**")],
   "A · **Balloon dilatation**"),
])
