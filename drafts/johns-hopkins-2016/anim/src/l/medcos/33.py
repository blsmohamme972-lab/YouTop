from sb import *
from atlas import *

svg = SVG("-110 30 1260 900", ext("pavsd", cor=False, glenn=True) + f"""
  <g id="cond">{tube("M300 744 C300 650 204 640 204 500 C204 420 236 364 264 338", 54, "graft")}</g>
  <path id="fc" fill="none" stroke="none" d="M300 766 L300 744 C300 650 204 640 204 500 C204 420 236 364 264 338 C230 334 190 330 156 332"/>
  <g id="g1">{gauge("g1", 900, 200, 90, 420, "#C0392B", "LVEDP", 0.75)}</g>
  <g id="g2">{gauge("g2", 1060, 200, 90, 420, "#C0392B", "PVR", 0.75)}</g>
  <text id="t1" x="945" y="180" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">18 mmHg</text>
  <text id="t2" x="1105" y="180" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">6 WU</text>
  {lab("l-n", -90, 840, ["no pump to the lungs:", "venous pressure alone"], cls="hl")}
""")

save(33, "Who cannot have a Fontan", "33", [
 Q("The question. Which of these should contraindicate a Fontan operation?", "Which **contraindicate a Fontan**?"),
 A("The answers are {reveal}C and E. {state}A left ventricular end-diastolic pressure of 18, and a pulmonary resistance of 6 Wood units.",
   ["Age 25 years", "Severe mitral insufficiency", "LVEDP 18 mmHg", "Right pulmonary artery stenosis", "PVR 6 Wood units"], [2, 4],
   "**LVEDP 18** and **PVR 6**."),
 DIV,
 D("No pump to the lungs",
   "{n}In a Fontan, venous blood flows to the lungs with no pump behind it. {p}So it needs a low resistance in the lungs: above about four Wood units, it is contraindicated. Six is too high. {e}And it needs a low filling pressure in the ventricle: eighteen is too high.",
   svg,
   [show("#l-n", "n", at=0.2), flow("#fc", at=0.4, count=7, dur=2.4, color="#2D6CB0", r=8, note="Passive flow from the veins to the lungs."),
    show("#g2", "p", pop=True, note="PVR above about 4 WU: no Fontan."), show("#t2", at=0.4, pop=True),
    show("#g1", "e", pop=True, note="A high LVEDP blocks the passive flow."), show("#t1", at=0.4, pop=True)],
   hidden=["#g1", "#g2", "#t1", "#t2", "#l-n"]),
 WN("{a}Age twenty-five is no bar. {b}Mitral insufficiency and a right pulmonary artery stenosis can be repaired at the same operation.",
    [W("a", "Age 25", "**Not** a contraindication."), W("b", "Mitral insufficiency, RPA stenosis", "**Repaired** at the same operation.")]),
 R("Take home. {a}Passive flow needs low resistance and a low ventricular pressure. {answer}LVEDP 18 and PVR 6 forbid it.",
   [("a", "PVR **> 4 WU** or high LVEDP: no Fontan")],
   "C, E"),
])
