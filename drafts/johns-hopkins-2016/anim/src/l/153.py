from sb import *
from atlas import *
from parts import badge

SEPT = "M466 520 L512 500 C504 620 516 760 548 880 L476 850 C458 740 456 620 466 520 Z"
col = "".join(f'<path class="co" d="{d}" fill="none" stroke="#C0392B" stroke-width="5" stroke-linecap="round"/>' for d in ("M440 560 C470 540 500 560 530 548", "M448 640 C476 624 508 648 536 632", "M462 730 C488 712 520 738 548 722", "M476 810 C500 796 530 818 556 804"))
svg = SVG("-170 40 1100 920", heart() + f"""
  <path id="dead" d="{SEPT}" fill="#6C7186"/>
  <ellipse id="hole" cx="488" cy="668" rx="34" ry="26" fill="{MIX}" stroke="#25282D" stroke-width="4"/>
  <path id="sh" d="M650 640 C580 650 520 664 488 668 C440 674 380 690 330 720" fill="none" stroke="none"/>
  <g id="cols">{col}</g>
  {badge("b-a", -150, 110, "old age", "#B4452F")}{badge("b-f", -150, 176, "first infarction", "#B4452F")}{badge("b-s", -150, 242, "one vessel: LAD", "#B4452F")}
  {lab("l-d", -150, 620, ["no collaterals:", "the whole septum", "dies at once"], (486, 760), "bad", frm=(110, 640))}
  {lab("l-h", -150, 800, ["it tears: a shunt,", "left to right"], cls="bad")}
  {lab("l-c", -150, 620, ["Years of ischaemia:", "collaterals protect", "the septum"], cls="good")}
""")

save(153, "Complications of myocardial infarction", "31.3", [
 Q("The question. Which of the following patients would be most at risk for rupture of the ventricular septum following myocardial infarction?",
   "Who is **most at risk of septal rupture** after MI?"),
 A("The correct answer is {reveal}B. {state}The 85 year old with no past history and a single 90 percent LAD stenosis, 24 hours after the infarction.",
   ["40 years, angina, three-vessel disease, 1 week after MI", "85 years, no history, 90% LAD stenosis, 24 h after MI", "85 years, two previous MIs, multivessel disease, 72 h after MI",
    "60 years, no history, 90% LAD lesion, 2 weeks after MI", "85 years, no history, 95% RCA occlusion, 24 h after MI"], 1,
   "**Old, first infarct, single LAD lesion**: the septum is unprotected."),
 DIV,
 D("A septum with no back-up",
   "{r}Three things set the scene: old age, a first infarction, and disease of a single vessel, the LAD. {d}A heart that never knew ischaemia has grown no collaterals. So the whole territory dies at once, {h}and the dead septum tears. {c}A patient with years of angina and three diseased arteries has grown collaterals. They protect the septum.",
   svg,
   [show("#b-a", "r", pop=True, note="Risk factors: old age, a first infarction, single-vessel disease, an anterior infarct."), show("#b-f", at=1.2, pop=True), show("#b-s", at=2.6, pop=True),
    show("#dead", "d", opacity=0.6, dur=1.0, note="No collaterals: a full-thickness infarct of the septum."), show("#l-d", at=0.3),
    show("#hole", "h", pop=True, note="The septum ruptures, often within the first day in the reperfusion era."), flow("#sh", at=0.4, until="c", count=6, dur=1.2, color="#C0392B", r=9), show("#l-h", at=0.5),
    hide("#hole, #l-d, #l-h", "c", dur=0.4, note="Chronic multivessel ischaemia grows collaterals, which protect the septum."), hide("#dead", dur=0.8), show("#cols .co", at=0.8, stagger=0.25), show("#l-c", at=0.6)],
   hidden=["#dead", "#hole", "#cols .co", "#b-a", "#b-f", "#b-s", "#l-d", "#l-h", "#l-c"]),
 WN("Why not the others? {a}Three-vessel disease and old infarcts mean collaterals. {d}Two weeks is late, and 60 is younger. {e}A right coronary infarct can rupture the septum too, but less often than an anterior one.",
    [W("a", "A, C · multivessel disease", "collaterals **protect** the septum"), W("d", "D · 60 years, 2 weeks", "younger, and late"), W("e", "E · RCA", "less often than an **anterior** infarct")]),
 R("Take home. {a}No previous ischaemia means no collaterals. {answer}The old patient with a first infarct from a single LAD lesion is most at risk.",
   [("a", "No ischaemia before: **no collaterals**")],
   "B · **85 years, first MI, single LAD lesion**"),
])
