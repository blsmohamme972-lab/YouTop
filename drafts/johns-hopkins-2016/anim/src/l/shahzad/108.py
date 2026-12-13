from sb import *
from atlas import *

SP = "".join(f'<path id="sp{i}" d="M720 485 C{760 + i * 30} {420 - i * 40} {820 + i * 40} {380 - i * 20} {880 + i * 30} {440 + i * 30}" fill="none" stroke="none"/>' for i in range(4))
svg = SVG("-60 40 1080 900", coarct() + SP + f"""
  <path id="tear" d="M690 480 L720 470 L705 495 L735 490" fill="none" stroke="#25282D" stroke-width="7" stroke-linecap="round"/>
  <ellipse id="pool" cx="760" cy="760" rx="60" ry="24" fill="#9B2C22" opacity=".85"/>
  <g id="c1"><rect x="650" y="372" width="180" height="22" rx="10" fill="#4E545B"/></g>
  <g id="c2"><rect x="650" y="552" width="180" height="22" rx="10" fill="#4E545B"/></g>
  <path id="sew" d="M690 470 L700 500 M712 466 L722 498 M734 468 L742 498" {STITCH} style="stroke-width:5"/>
  {lab("l-b", -40, 120, ["Torrential bleeding:", "minutes to live"], cls="bad")}
  {lab("l-c", -40, 120, ["Clamp above and below,", "and sew the tear"], cls="good")}
  {lab("l-t", -40, 120, ["keep the clamp time", "as short as possible"], cls="hl")}
""")

save(108, "Traumatic aortic transection", "108", [
 Q("The question. The chest is opened over a traumatic aortic transection, and there is torrential bleeding. What is the next step?",
   "Chest open over a **transected aorta**: **torrential bleeding**. Next step?"),
 A("The correct answer is {reveal}B. {state}Clamp and sew.",
   ["Immediate fem-fem bypass", "Clamp and sew", "Partial left atrial-femoral bypass", "Gott shunt", "Pack and transfuse"], 1,
   "**Clamp and sew**."),
 DIV,
 D("No time for protection",
   "{b}With a free rupture, the patient will die within minutes. {c}There is only one option: cross-clamp the aorta, and sew the tear. {t}Every minute counts. The best one can do for the spinal cord is to keep the clamp time as short as possible.",
   svg,
   [hide("#co", dur=0.01), show("#tear", "b", pop=True, note="Free rupture: exsanguinating haemorrhage."), flow("#sp0", at=0.2, until="c", count=6, dur=0.9, color="#9B2C22", r=11), flow("#sp1", at=0.3, until="c", count=6, dur=1.0, color="#9B2C22", r=11), flow("#sp2", at=0.4, until="c", count=6, dur=1.1, color="#9B2C22", r=11), flow("#sp3", at=0.5, until="c", count=6, dur=1.2, color="#9B2C22", r=11), show("#pool", at=0.6), to("#pool", at=0.8, attr={"rx": 140, "ry": 50}, dur=2.4), show("#l-b", at=0.3),
    show("#c1", "c", pop=True, note="Clamp and sew."), show("#c2", at=0.3, pop=True), drw("#sew", at=0.8, dur=1.2), hide("#l-b", dur=0.2), show("#l-c", at=0.3),
    hide("#l-c", "t", dur=0.2, note="Minimise the cross-clamp time."), show("#l-t", at=0.3)],
   hidden=["#tear", "#pool", "#c1", "#c2", "#l-b", "#l-c", "#l-t"]),
 WN("Why not the others? {a}Femoral bypass, {c}left atrial-femoral bypass, {d}and a Gott shunt would protect the cord, but each takes time this patient does not have. {e}Packing and transfusing cannot control a free aortic rupture.",
    [W("a", "A · fem-fem bypass", "takes **time**"), W("c", "C · LA-femoral bypass", "takes **time**"), W("d", "D · Gott shunt", "also needs **time**"), W("e", "E · pack and transfuse", "cannot control a **free rupture**")]),
 R("Take home. {a}With torrential bleeding, saving the life comes first. {answer}Clamp and sew.",
   [("a", "Free rupture: **clamp and sew**, fast")],
   "B · **Clamp and sew**"),
])
