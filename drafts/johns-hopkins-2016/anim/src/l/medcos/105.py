from sb import *
from atlas import *

svg = SVG("-60 30 1500 900", ext() + f"""
  <g id="bal"><ellipse cx="760" cy="350" rx="22" ry="120" fill="#E9F0F6" stroke="#2D6CB0" stroke-width="5" opacity=".95"/></g>
  {lab("l-b", 910, 200, ["a bridge: to recovery,", "or to an operation"], (760, 300), "good")}
  {lab("l-s", 910, 420, ["it supports an ischaemic", "or failing ventricle"], (640, 640), "good")}
""")

save(105, "When to put in a balloon pump", "105", [
 Q("The question. Which are major indications for intra-aortic balloon pumping?", "Major indications for **IABP**?"),
 A("The answers are {reveal}A, B, D and E. {state}Refractory angina, papillary muscle rupture, failure after cardiac surgery, and failed PTCA.",
   ["Medically refractory angina", "Acute papillary muscle rupture", "Left main lesion", "Ventricular failure after cardiac surgery", "PTCA failure"], [0, 1, 3, 4], "**A, B, D, E**."),
 DIV,
 D("A bridge",
   "{b}The balloon pump is a bridge: it supports the heart until it recovers, or until an operation can fix the cause. {s}It helps an ischaemic or a failing ventricle.",
   svg,
   [show("#bal", "b", dur=0.4), to("#bal ellipse", at=0.3, attr={"rx": 44}, dur=0.5, repeat=5, yoyo=True, note="IABP: a bridge."), show("#l-b", at=0.6),
    show("#l-s", "s", at=0.2, note="Support for ischaemia or failure."), pulse("#vent", at=0.4, times=2, scale=1.02)],
   hidden=["#bal", "#l-b", "#l-s"]),
 TB("Major indications",
   "{a}Angina that drugs cannot control. {b}Acute rupture of a papillary muscle. {d}Ventricular failure after cardiac surgery. {e}A failed angioplasty. {c}A left main lesion alone, without instability, is not itself an indication in this book.",
   ["Situation", "IABP?"],
   [ROW(["Refractory angina", "Yes"], "a"), ROW(["Papillary muscle rupture", "Yes"], "b"), ROW(["Failure after heart surgery", "Yes"], "d"), ROW(["Failed PTCA", "Yes"], "e"), ROW(["Left main lesion alone", "Not by itself"], "c", hi=True)]),
 R("Take home. {a}Support until recovery or repair. {answer}A, B, D and E.",
   [("a", "IABP: a **bridge**")],
   "A, B, D, E"),
])
