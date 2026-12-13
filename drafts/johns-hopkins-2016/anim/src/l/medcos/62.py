from sb import *
from atlas import *
from parts import lv_long, LVD, SCAR

SCAR_A = "M262 610 C320 760 400 862 450 866 C500 862 580 760 638 610 C690 640 584 900 450 904 C316 900 210 640 262 610 Z"
svg = SVG("100 40 1240 1000", DEFS + lv_long(LVD) + f"""
  <path id="scar" class="neutral" d="{SCAR_A}"/>
  <g id="pt"><path {PATCH} d="M300 640 C360 700 540 700 600 640 L600 670 C540 730 360 730 300 670 Z"/><path {STITCH} d="M304 650 C360 708 540 708 596 650"/></g>
  {lab("l-r", 820, 200, ["what matters: the", "remaining ventricle,", "and full revascularization"], (450, 500), "good")}
""")

save(62, "Risk in aneurysm repair", "62", [
 Q("The question. Which factors do not increase early mortality after repair of a left ventricular aneurysm?", "Aneurysm repair: which do **not** raise early mortality?"),
 A("The answers are {reveal}B and E. {state}The size of the aneurysm, and its location.",
   ["Class IV status", "Size of the aneurysm", "Left main disease", "Emergency operation", "Location of the aneurysm"], [1, 4], "**Size** and **location**."),
 DIV,
 D("The ventricle left behind",
   "{p}At repair, the thin scar is excluded, and the ventricle is closed, often with a patch. {r}Early risk depends on what is left behind: the function of the remaining ventricle, and how completely the heart can be revascularized.",
   svg,
   [pulse("#scar", "p", times=2, scale=1.04), show("#pt", at=0.6, dur=0.8, note="Aneurysm resection and patch repair."), hide("#scar", at=1.2, dur=0.6),
    show("#l-r", "r", at=0.2, note="Residual LV function and revascularization decide the risk.")],
   hidden=["#pt", "#l-r"]),
 TB("What raises the risk",
   "{a}Class four heart failure, left main disease, and an emergency operation all raise early mortality. {b}The size and the location of the aneurysm do not.",
   ["Factor", "Early mortality"],
   [ROW(["Class IV failure", "Raised"], "a"), ROW(["Left main disease", "Raised"]), ROW(["Emergency operation", "Raised"]), ROW(["Size of the aneurysm", "Not raised"], "b", hi=True), ROW(["Location", "Not raised"], hi=True)]),
 R("Take home. {a}The patient, not the aneurysm. {answer}Size and location do not raise it.",
   [("a", "Risk lies in the **patient**, not the bulge")],
   "B, E"),
])
