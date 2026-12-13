from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD

svg = SVG("100 40 1200 960", lv_long(LVD) + f"""
  <g id="g1">{gauge("ga", 820, 240, 90, 420, "#C0392B", "afterload", 0.85)}</g>
  <g id="g2">{gauge("gc", 980, 240, 90, 420, "#2F7D5B", "output", 0.3)}</g>
  {lab("l-n", 760, 780, ["nitroprusside unloads;", "dopamine or milrinone", "strengthens the squeeze"], cls="good")}
""")

save(99, "Heart failure after major surgery", "99", [
 Q("The question. Which plans suit a sixty-eight-year-old with moderate to severe heart failure after major abdominal surgery?", "Severe **post-op heart failure**: appropriate plans?"),
 A("The answers are {reveal}C and D. {state}Nitroprusside with dopamine, or close monitoring with milrinone.",
   ["Aggressive epinephrine", "Aggressive furosemide + dopamine", "Nitroprusside + dopamine", "Close monitoring + milrinone", "IV digitalis + furosemide"], [2, 3], "**C** and **D**."),
 DIV,
 D("Unload and support",
   "{a}A failing ventricle struggles against a high afterload, and its output is low. {n}Nitroprusside lowers the afterload, and dopamine strengthens the contraction. {m}Milrinone does both at once: it is an inotrope that also dilates the vessels. The output rises, under close monitoring.",
   svg,
   [show("#g1", "a", dur=0.3), show("#g2", at=0.2, dur=0.3, note="High afterload, low output."),
    to("#gaf", "n", attr=gset(240, 420, 0.4), dur=1.2, note="Nitroprusside: afterload reduction."), to("#gcf", at=0.6, attr=gset(240, 420, 0.7), dur=1.2)] + lv_morph(to, LVN, 1.4, at=0.6) +
   [show("#l-n", "m", at=0.2, note="Milrinone: inotrope and vasodilator."), pulse("#g2", at=0.6, times=2, scale=1.04)],
   hidden=["#g1", "#g2", "#l-n"]),
 CMP("Appropriate or not",
   "{y}Nitroprusside with dopamine, or milrinone, with close monitoring. {x}Epinephrine alone raises afterload and oxygen demand; aggressive diuresis can drop the output; intravenous digitalis is weak and risky after surgery.",
   SIDE("y", "Appropriate", "good", ["Nitroprusside + dopamine", "Milrinone, monitored"]),
   SIDE("x", "Not", "bad", ["Epinephrine alone", "Aggressive diuresis", "IV digitalis"])),
 R("Take home. {a}Lower the load, support the pump, watch closely. {answer}C and D.",
   [("a", "**Unload** and **support**")],
   "C, D"),
])
