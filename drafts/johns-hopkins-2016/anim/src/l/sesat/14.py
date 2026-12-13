from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-40 0 1560 960", h4() + f"""
  <path id="shunt" d="M640 640 C580 600 540 570 500 558 C460 548 420 560 360 600" fill="none" stroke="none"/>
  <g id="ecmo"><rect x="1100" y="420" width="140" height="110" rx="20" fill="#E9E4DA" stroke="#565A61" stroke-width="5"/><text class="s" x="1170" y="486" text-anchor="middle">oxygenator</text>
    <path d="M1170 530 C1170 700 1100 820 1000 860" fill="none" stroke="#7F92D6" stroke-width="14" stroke-linecap="round"/>
    <path d="M1170 420 C1170 300 1100 200 1000 170" fill="none" stroke="#C0392B" stroke-width="14" stroke-linecap="round"/>
    <text class="s" x="960" y="910">from the femoral vein</text><text class="s" x="900" y="140">to the femoral artery</text></g>
  {badge("shk", -20, 880, "shock: two pressors, Cr 2.3", "#C0392B", 420)}
  {lab("l-v", -20, 760, ["a 2.5 cm septal rupture:", "left-to-right shunt"], (500, 560), "bad")}
  {lab("l-w", 1270, 440, ["VA-ECMO:", "organs perfused", "while the septum", "firms up"], cls="good")}
""")

save(14, "Septal rupture in shock", "14", [
 Q("The question. Four days after an anterior infarction, a sixty-five-year-old is intubated, on two pressors, with a rising creatinine. Echo shows a large post-infarction VSD. What is the best next step?", "Post-MI **VSD** in shock: next step?"),
 A("The answer is {reveal}D. {state}Veno-arterial ECMO.", ["Catheter device closure", "Immediate surgical repair", "Temporary LVAD", "Veno-arterial ECMO"], 3, "**D**."),
 DIV,
 D("Support first, repair later",
   "{v}The infarcted septum has ruptured, and blood pours from the left ventricle into the right. {s}She is in cardiogenic shock, and her organs are failing. {e}Veno-arterial ECMO restores flow to the organs at once. {w}Meanwhile the necrotic septum firms up, so the later repair holds.",
   svg,
   [hide("#h-vsd", dur=0.01), show("#h-vsd", "v", dur=0.5), flow("#shunt", at=0.5, count=4, dur=1.6, color="#C0392B", r=11), show("#l-v", at=0.6),
    show("#shk", "s", pop=True, note="Cardiogenic shock."),
    show("#ecmo", "e", dur=0.8, note="VA-ECMO restores flow."), show("#l-w", at=0.6),
    pulse("#h-vsd", "w", times=1, scale=1.0, note="Repair once the septum is firm.")],
   hidden=["#h-vsd", "#ecmo", "#shk", "#l-v", "#l-w"]),
 WN("{b}Repair in the first days of shock, through friable necrotic muscle, carries a very high mortality and leaves residual defects. {c}A left ventricular assist device alone does not support the right side, and can pull blood across the defect. {a}And a catheter device often fails in a large, fresh defect.",
    [W("b", "Immediate repair", "Friable muscle: **high mortality**."), W("c", "Temporary LVAD", "Can **reverse** the shunt."), W("a", "Catheter device", "Fails in **fresh** necrosis.")]),
 R("Take home. {a}Post-infarction VSD in shock with failing organs: ECMO first, repair later. {answer}D.",
   [("a", "Post-MI VSD in shock: **VA-ECMO** first")],
   "D"),
])
