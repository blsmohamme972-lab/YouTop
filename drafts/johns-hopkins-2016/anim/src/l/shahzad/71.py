from sb import *
from atlas import *

svg = SVG("-60 40 1080 900", coarct() + f"""
  <path id="t1" d="M266 760 L334 752" stroke="#25282D" stroke-width="9" stroke-linecap="round"/>
  <path id="fl1" d="M318 760 C316 640 320 500 380 380 C430 320 480 290 540 270" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="12 8"/>
  <path id="t2" d="M700 470 L780 466" stroke="#25282D" stroke-width="9" stroke-linecap="round"/>
  <path id="fl2" d="M760 470 L760 900" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="12 8"/>
  <path id="vlv" d="M240 900 L360 900" stroke="#C9B67E" stroke-width="12"/>
  {lab("l-1", -40, 840, ["1st: a few cm", "above the valve"], (300, 760), "bad", frm=(150, 846))}
  {lab("l-2", 820, 380, ["2nd: just past", "the left", "subclavian"], (740, 468), "hl", frm=(816, 390))}
  {lab("l-x", -40, 120, ["95% start at", "one of these two"], cls="")}
""")

save(71, "Aortic dissection", "71", [
 Q("The question. What is the most common site of the intimal tear in aortic dissection?",
   "The **most common site** of the intimal tear in aortic dissection?"),
 A("The correct answer is {reveal}B. {state}Within a few centimetres of the proximal ascending aorta.",
   ["Just distal to the left subclavian artery", "Within a few cm of the proximal ascending aorta", "Proximal arch", "Distal descending aorta", "Just proximal to the left subclavian artery"], 1,
   "Most tears start **just above the aortic valve**."),
 DIV,
 D("Two favourite places",
   "{a}The commonest site of the tear is the ascending aorta, a few centimetres above the aortic valve. From there the dissection can spread forwards or backwards. {b}The second is in the descending aorta, just past the left subclavian artery, near the ligamentum. {x}Together, these two account for ninety-five percent.",
   svg,
   [hide("#co", at=0.0, dur=0.1), show("#vlv", "a", dur=0.4, note="Most common: proximal ascending aorta, within a few cm of the valve."), drw("#t1", at=0.4, dur=0.5), show("#fl1", at=1.0, dur=1.2), show("#l-1", at=0.6),
    drw("#t2", "b", dur=0.5, note="Second: just distal to the left subclavian artery."), show("#fl2", at=0.6, dur=1.2), show("#l-2", at=0.4),
    show("#l-x", "x", note="95% of dissections begin at one of these two sites.")],
   hidden=["#t1", "#fl1", "#t2", "#fl2", "#vlv", "#l-1", "#l-2", "#l-x"]),
 P("Behind it",
   "{a}Cystic medial degeneration underlies dissection of the ascending aorta. {b}Hypertension, Marfan syndrome, a bicuspid valve, pregnancy and cannulation also play a part.",
   [I("a", "**Cystic medial** degeneration"), I("b", "Hypertension, Marfan, bicuspid valve, pregnancy, cannulation")]),
 R("Take home. {a}First just above the valve, then just past the subclavian. {answer}The most common site is within a few centimetres of the proximal ascending aorta.",
   [("a", "Tear no. 1: **proximal ascending**")],
   "B · **Proximal ascending aorta**"),
])
