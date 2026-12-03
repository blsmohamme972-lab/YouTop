from sb import *
from atlas import *

C = (470, 480)
svg = SVG("40 130 920 740", f"""
  {DEFS}{ground(470, 800, 260)}
  <g id="pas">{tube("M588 676 C660 730 780 730 950 706", 46, "ven", cap="round")}</g>
  {root_top(*C, 230, "mix")}
  <ellipse id="pao" cx="586" cy="672" rx="24" ry="16" transform="rotate(40 586 672)" fill="#2C3670" stroke="#3F4D94" stroke-width="3"/>
  <path id="cutl" d="M524 716 C548 636 624 620 668 664" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/>
  <text class="mono" x="470" y="172" text-anchor="middle">ANTERIOR</text><text class="mono" x="110" y="500" text-anchor="middle">RIGHT</text><text class="mono" x="900" y="300" text-anchor="middle">LEFT</text>
  <g id="l-l"><path class="lead" d="M800 540 L820 440"/><circle class="dot" cx="820" cy="440" r="5"/><text class="good" x="760" y="380">left coronary:</text><text class="good" x="760" y="416">from the left</text></g>
  <g id="l-r"><path class="lead" d="M290 232 L250 300"/><circle class="dot" cx="250" cy="300" r="5"/><text class="s" x="60" y="336">right coronary:</text><text class="s" x="60" y="368">right anterior</text></g>
  <g id="l-2"><text class="big" x="60" y="800">Two openings are the rule</text><text class="s" x="60" y="840">a single coronary: only 5 to 20 percent</text></g>
  <g id="l-p"><text class="bad big" x="60" y="800">Cut with care</text><text class="s" x="60" y="840">high, slit-like or intramural</text></g>
""")
H = ["#pas", "#pao", "#cutl", "#rtrc", "#rtlc", "#l-l", "#l-r", "#l-2", "#l-p"]

save(343, "Truncus arteriosus", "72.3", [
 Q("The question. Which is correct regarding coronary artery anatomy in truncus arteriosus?",
   "Which is correct regarding **coronary anatomy in truncus arteriosus**?"),
 A("The correct answer is {reveal}B. {state}The left coronary artery typically originates from the left portion of the truncus.",
   ["In up to 50 percent of cases, a single coronary artery is present", "The left coronary artery typically originates from the left portion of the truncus",
    "The right coronary artery typically arises from the right posterior portion of the truncus", "The anterior descending artery can arise from the right coronary artery", "Three coronary ostia are usually present"], 1,
   "The **left coronary** arises from the **left** of the truncus."),
 DIV,
 D("Looking down on the truncal root",
   "{t}This is the truncal root seen from above, the front at the top. {l}The left coronary artery usually arises from its left side. {r}The right coronary artery arises from the right anterior part. {o}Two openings are the rule. A single coronary artery is found only in a minority.",
   svg,
   [pulse("#rtc", "t", note="The truncal root from above."),
    show("#rtlc", "l", dur=0.8, note="Left coronary artery: from the left portion of the truncus."), show("#l-l", at=0.5),
    show("#rtrc", "r", dur=0.8, note="Right coronary artery: from the right anterior portion."), show("#l-r", at=0.5),
    show("#l-2", "o", note="Two ostia; a single coronary in roughly 5 to 20 percent.")],
   hidden=H),
 D("Why the surgeon looks first",
   "{p}At the repair, the pulmonary arteries are cut away from this same wall. {c}An opening that is high or slit like, or an artery running inside the wall, lies right in the path of the cut.",
   svg,
   [show("#pas", "p", dur=0.8, note="The pulmonary arteries are detached from the truncus."), show("#pao", at=0.3), show("#cutl", at=1.0),
    pulse("#rtlc", "c", note="Abnormal ostia and intramural courses are at risk."), show("#l-p", at=0.3)],
   hidden=["#pas", "#pao", "#cutl", "#l-2", "#l-p"]),
 WN("{a}A single coronary is seen in a minority, not in half. {c}The right coronary is right anterior, not posterior. {e}And two openings, not three, are the rule.",
    [W("a", 0, "Single coronary: **5 to 20 percent**"), W("c", 2, "Right coronary: right **anterior**"), W("e", 4, "**Two** ostia are the rule")]),
 R("Take home. {a}Left from the left, right from the right front. {answer}The left coronary artery arises from the left portion of the truncus.",
   [("a", "Know the ostia **before** detaching the pulmonary arteries")],
   "B · **Left coronary from the left of the truncus**"),
])
