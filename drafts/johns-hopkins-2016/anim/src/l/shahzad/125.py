from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD, axes

svg = SVG("-190 20 1320 900", lv_long() + axes(780, 800, 1090, 440, "years", "survival", "ax2") + f"""
  <path id="good" d="M780 470 C880 480 990 510 1090 540" fill="none" stroke="#2F7D5B" stroke-width="7"/>
  <path id="poor" d="M780 470 C860 540 970 640 1090 720" fill="none" stroke="#C0392B" stroke-width="7"/>
  <text id="t-g" class="s" x="1090" y="500" text-anchor="end" style="fill:#2F7D5B">good LV</text><text id="t-p" class="s" x="1000" y="720" text-anchor="end" style="fill:#C0392B">poor LV</text>
  {lab("l-l", -170, 110, ["After bypass, the left", "ventricle decides the", "long-term survival"], cls="")}
  {lab("l-p", -170, 110, ["a low ejection fraction,", "or heart failure, raises", "the risk of late death"], cls="bad")}
""")

save(125, "Late survival after CABG", "125", [
 Q("The question. Which is a recognised risk factor for late death after coronary bypass grafting?",
   "A recognised risk factor for **late mortality** after CABG?"),
 A("The correct answer is {reveal}E. {state}Impaired ventricular function.",
   ["Acute non-Q infarction", "Bilateral IMA grafting", "Unstable angina", "Multivessel disease", "Impaired ventricular function"], 4,
   "**Impaired ventricular function**."),
 DIV,
 D("The ventricle decides",
   "{l}After coronary bypass, the state of the left ventricle is a major determinant of long-term survival. {p}A depressed ejection fraction, or heart failure, raises the risk of death over the years.",
   svg,
   [show("#l-l", "l", note="LV function: a major determinant of long-term survival."), drw("#good", at=0.6, dur=1.6), show("#t-g", at=2.0)] +
   lv_morph(to, LVD, 2.0, "p", "Impaired LV function: higher late mortality.") +
   [drw("#poor", at=0.8, dur=1.6), show("#t-p", at=2.2), hide("#l-l", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#t-g", "#t-p", "#l-l", "#l-p"]),
 WN("Why not the others? {c}Unstable angina {a}and non-Q infarction before surgery have little effect on long-term survival. {b}Two mammary grafts may improve survival. {d}And multivessel disease is the usual reason for the operation.",
    [W("c", "C · unstable angina", "little **long-term** effect"), W("a", "A · non-Q infarction", "little **long-term** effect"), W("b", "B · bilateral IMA", "may **improve** survival"), W("d", "D · multivessel disease", "the usual **indication**")]),
 R("Take home. {a}The heart muscle left behind sets the long-term course. {answer}Impaired ventricular function predicts late death.",
   [("a", "Late death after CABG: **poor LV**")],
   "E · **Impaired ventricular function**"),
])
