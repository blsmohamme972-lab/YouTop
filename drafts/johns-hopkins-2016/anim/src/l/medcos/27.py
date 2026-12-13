from sb import *
from atlas import *

svg = SVG("-110 30 1380 900", ext() + f"""
  <g id="al">{tube("M462 488 C520 540 590 540 649 495", 24, "art", cap="round")}</g>
  <path id="cut" d="M560 360 L560 640" fill="none" stroke="#C0392B" stroke-width="7" stroke-dasharray="20 14" stroke-linecap="round"/>
  {lab("l-a", 820, 120, ["the LAD from the right", "coronary, across the", "outflow tract"], (590, 534), "bad")}
  {lab("l-c", 820, 700, ["an incision across the", "outflow could cut it"], (560, 620), "bad")}
""")

save(27, "What goes with tetralogy", "27", [
 Q("The question. Which anomaly is not associated with tetralogy of Fallot?", "Which is **not** associated with tetralogy?"),
 A("The answer is {reveal}E. {state}Primary pulmonary hypertension.",
   ["Absent left pulmonary artery", "Right aortic arch", "Retro-oesophageal subclavian artery", "LAD from the right coronary", "Primary pulmonary hypertension"], 4,
   "**Primary pulmonary hypertension**."),
 DIV,
 D("A coronary in the way",
   "{a}In some children, the left anterior descending artery arises from the right coronary, and crosses the right ventricular outflow tract. {c}An incision across the outflow tract could cut it, so the surgeon looks for it first.",
   svg,
   [show("#al", "a", dur=0.8, note="Anomalous LAD from the RCA crossing the RVOT."), pulse("#al", at=0.9, times=2, scale=1.04), show("#l-a", at=0.6),
    drw("#cut", "c", dur=1.0, note="A transannular incision could divide it."), show("#l-c", at=0.6)],
   hidden=["#al", "#cut", "#l-a", "#l-c"]),
 TB("Its companions",
   "{r}A right aortic arch, in about a quarter. {l}Absence of the left pulmonary artery. {s}An aberrant, retro-oesophageal subclavian artery.",
   ["Association", "Note"],
   [ROW(["Right aortic arch", "About 1 in 4"], "r"), ROW(["Absent left pulmonary artery", "Recognised"], "l"), ROW(["Retro-oesophageal subclavian", "Recognised"], "s"), ROW(["LAD from the RCA", "Crosses the outflow"])]),
 WN("{e}Primary pulmonary hypertension is not one: the outflow obstruction keeps the pulmonary artery pressure low.",
    [W("e", "Primary pulmonary hypertension", "Outflow obstruction keeps PA pressure **low**.")]),
 R("Take home. {a}Right arch, missing left pulmonary artery, odd subclavian, a crossing coronary. {answer}Not primary pulmonary hypertension.",
   [("a", "Watch the **crossing coronary**")],
   "E · **Primary pulmonary hypertension**"),
])
