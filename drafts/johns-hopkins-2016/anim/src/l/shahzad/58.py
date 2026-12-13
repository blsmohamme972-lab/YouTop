from sb import *
from atlas import *
from parts import badge

svg = SVG("-190 40 1120 920", heart() + f"""
  <ellipse id="nec" cx="500" cy="740" rx="56" ry="96" fill="#7C3A30" opacity=".55"/>
  <ellipse id="hole" cx="500" cy="740" rx="20" ry="30" fill="{MIX}" stroke="#6B4160" stroke-width="3"/>
  <path id="sh" d="M600 700 C560 720 530 734 500 740 C470 746 440 740 400 720" fill="none" stroke="none"/>
  <g id="patch"><ellipse cx="500" cy="740" rx="44" ry="110" fill="#FBF9F4" stroke="#6F6A60" stroke-width="4"/><ellipse cx="500" cy="740" rx="34" ry="96" {STITCH}/></g>
  {badge("b-i", -170, 640, "IABP early", "#2F7D5B")}
  {lab("l-a", -170, 130, ["Anterior infarct:", "the septum near", "the apex dies"], (480, 720), "bad", frm=(60, 230))}
  {lab("l-h", -170, 130, ["It ruptures:", "blood crosses", "left to right"], cls="bad")}
  {lab("l-p", -170, 130, ["The patch covers", "the hole and the", "dead septum around it"], cls="good")}
  {lab("l-i", -170, 720, ["before inotropes fail"], cls="s", lh=30)}
""")

save(58, "Post-infarction VSD", "58", [
 Q("The question. Within a day of a heart attack, a woman has a new loud pansystolic murmur and low blood pressure. Echo shows a ventricular septal defect. Which is true?",
   "A new **VSD** a day after an infarct, BP 90/65. Which is true?", facts=["Acute MI < 24 h", "New pansystolic murmur", "BP 90/65, oliguria"]),
 A("The correct answer is {reveal}E. {state}Hospital mortality despite repair is thirty to forty percent.",
   ["Coronary angiography should be the next step", "The IABP waits until maximal inotropes fail", "The defect is usually posterior, after an inferior MI",
    "The patch is sutured to the edges of the defect", "Hospital mortality despite VSD repair is 30-40%"], 4,
   "Even after repair, **30-40%** die in hospital."),
 DIV,
 D("A hole in dead muscle",
   "{a}Usually it follows an anterior infarct: the septum near the apex dies. {h}The dead septum tears, and blood crosses from left to right. Shock follows. {i}A balloon pump is an early support, not a last resort. {p}At surgery, the patch is not sewn to the friable edges. It covers the hole and the dead septum around it.",
   svg,
   [show("#nec", "a", opacity=0.55, dur=1.0, note="Most often antero-apical, after LAD occlusion."), show("#l-a", at=0.3),
    show("#hole", "h", pop=True, note="Septal rupture: left-to-right shunt, cardiogenic shock."), flow("#sh", at=0.3, until="p", count=5, dur=1.4, color="#8E5C80", r=8), hide("#l-a", dur=0.2), show("#l-h", at=0.3),
    show("#b-i", "i", pop=True, note="IABP early: it lowers afterload and the shunt."), show("#l-i", at=0.3),
    show("#patch", "p", pop=True, note="The patch covers the defect and a wide area of necrotic septum."), hide("#l-h", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#nec", "#hole", "#patch", "#b-i", "#l-a", "#l-h", "#l-p", "#l-i"]),
 NUM("Hospital mortality", "{n}Despite repair, thirty to forty percent die in hospital. Without surgery, almost all.", "n", "30-40", unit="%", caption="die in hospital, despite repair", sub="without surgery: nearly 100%"),
 R("Take home. {a}Support early, operate, patch widely. {answer}Hospital mortality despite repair is thirty to forty percent.",
   [("a", "Post-MI VSD: **operate**, patch wide")],
   "E · **30-40%** mortality"),
])
