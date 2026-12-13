from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="fv" d="M640 620 C600 600 560 570 500 560 C440 560 380 600 340 660" fill="none" stroke="none"/>
  <path id="ta" d="M120 200 C200 260 260 330 300 420 C330 480 380 520 470 556" fill="none" stroke="#2F7D5B" stroke-width="7" stroke-dasharray="14 10" stroke-linecap="round"/>
  {lab("l-r", 870, 160, ["Qp/Qs 2, RV pressure half", "systemic: a restrictive", "defect, in the book's terms"], (500, 558), "")}
  {lab("l-t", 130, 160, ["closed through the right", "atrium and tricuspid", "valve: no ventriculotomy"], (180, 240), "good", anchor="end")}
""")

save(120, "Reading the VSD catheter data", "120", [
 Q("The question. Catheterization shows a VSD with Qp/Qs of two and right ventricular pressure half systemic. Which statements are true?", "**VSD**, Qp/Qs 2, RV half systemic: which are true?"),
 A("The answers are {reveal}A, C, D and E. {state}Subpulmonic if the aortic valve leaks, restrictive, safe to close if resistance falls, and no ventriculotomy.",
   ["AI: likely subpulmonic", "Aortic stenosis highly unlikely", "Restrictive VSD", "PVR falls with tolazoline: safe to close", "Closure without ventriculotomy"], [0, 2, 3, 4], "**A, C, D, E**."),
 DIV,
 D("Restrictive, and closed from the atrium",
   "{r}A shunt of two to one, with right ventricular pressure half of systemic, describes a restrictive defect, in the book's terms. {t}Most ventricular septal defects are closed through the right atrium and the tricuspid valve, or through the pulmonary artery, without opening the ventricle.",
   svg,
   [show("#h-vsd", "r", pop=True), flow("#fv", at=0.3, count=6, dur=1.6, color="#C0392B", r=8, note="Restrictive VSD."), show("#l-r", at=0.6),
    drw("#ta", "t", dur=1.4, note="Transatrial closure: no ventriculotomy."), show("#l-t", at=0.8)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#ta", "#l-r", "#l-t"]),
 TB("The other clues",
   "{a}Aortic regurgitation with a VSD suggests a subpulmonic defect, which lets an aortic cusp prolapse. {d}If resistance falls with tolazoline, the lung vessels are still reactive, and closure is safe. {b}And aortic stenosis, often subaortic, is not rare with a VSD.",
   ["Finding", "Meaning"],
   [ROW(["Aortic insufficiency", "Subpulmonic VSD, cusp prolapse"], "a"), ROW(["PVR falls with tolazoline", "Reactive: safe to close"], "d"), ROW(["Aortic stenosis", "Not rare: often subaortic"], "b", hi=True)]),
 R("Take home. {a}Restrictive, reactive, closed from the atrium. {answer}A, C, D and E.",
   [("a", "VSD: **transatrial** closure")],
   "A, C, D, E"),
])
