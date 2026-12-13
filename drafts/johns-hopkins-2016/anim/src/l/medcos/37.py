from sb import *
from atlas import *

PA = ("M566 326 C480 290 300 310 152 332", "M566 326 C680 300 800 312 872 338")
fr = tube("M474 352 C510 346 540 338 566 326", 46, "ven", "mpa", cap="round") + tube(PA[0], 42, "ven", "rpa", cap="round") + tube(PA[1], 42, "ven", "lpa", cap="round")
svg = SVG("-110 30 1300 900", ext("truncus", front=fr) + f"""
  {lab("l-v", 860, 620, ["1 · a VSD under the", "truncal valve"], (500, 500), "bad")}
  {lab("l-p", 860, 120, ["2 · the pulmonary", "arteries arise from", "the trunk"], (520, 336), "bad")}
  {lab("l-s", -90, 130, ["3 · one outflow valve", "for both ventricles"], (450, 420), "bad", frm=(250, 150))}
""")

save(37, "The parts of truncus", "37", [
 Q("The question. Which are anatomic components of truncus arteriosus?", "**Truncus arteriosus**: which components?"),
 A("The answers are {reveal}A, B and D. {state}A VSD, pulmonary arteries arising from the trunk, and a single outflow valve.",
   ["VSD", "Abnormal origin of the pulmonary arteries", "Subaortic stenosis", "Single ventricular outflow valve"], [0, 1, 3], "**A, B, D**."),
 DIV,
 D("Three parts",
   "{v}First, a ventricular septal defect, usually large, right under the truncal valve. {p}Second, the pulmonary arteries arise from the trunk itself. {s}Third, a single semilunar valve, the truncal valve, through which both ventricles eject. These three together make the diagnosis.",
   svg,
   [show("#l-v", "v", at=0.2, note="1. A large subtruncal VSD."), pulse("#vent", at=0.3, times=2, scale=1.02),
    show("#l-p", "p", at=0.2, note="2. Pulmonary arteries from the common trunk."), pulse("#mpa", at=0.4, times=2, scale=1.08),
    show("#l-s", "s", at=0.2, note="3. One truncal valve for both ventricles."), pulse("#ao", at=0.4, times=2, scale=1.02)],
   hidden=["#l-v", "#l-p", "#l-s"]),
 WN("{c}Subaortic stenosis is not a part of it: the outflow under the truncal valve is usually free.",
    [W("c", "Subaortic stenosis", "**Not** a component.")]),
 R("Take home. {a}A defect, pulmonary arteries from the trunk, one valve. {answer}A, B and D.",
   [("a", "VSD, **PAs from the trunk**, one valve")],
   "A, B, D"),
])
