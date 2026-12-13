from sb import *
from atlas import *

CAL = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F4EFD9" stroke="#9A8F6A" stroke-width="3"/>' for x, y, r in ((400, 600, 14), (420, 580, 10), (500, 600, 14), (480, 582, 10)))
svg = SVG("60 60 1180 900", DEFS + root() + f"""
  <g id="cal">{CAL}</g>
  <path id="jet" d="M450 840 L450 700 L452 560 L450 300" fill="none" stroke="none"/>
  <g id="g1">{gauge("gg", 900, 240, 100, 420, "#C0392B", "gradient", 0.2)}</g>
  <text id="t50" x="950" y="220" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">&gt; 50 mm Hg</text>
  {lab("l-s", 640, 760, ["angina and syncope are", "symptoms of the stenosis", "itself: replace the valve"], cls="bad")}
""")

save(124, "Symptoms of aortic stenosis", "124", [
 Q("The question. A fifty-two-year-old with aortic stenosis develops angina and has one syncope. Which statement is true?", "**Aortic stenosis** with angina and syncope: which is true?"),
 A("The answer is {reveal}D. {state}A gradient over fifty millimetres of mercury is an indication to operate.",
   ["Angina means coronary disease", "Balloon valvuloplasty works well", "Not a candidate without failure", "Gradient > 50 mm Hg: operate"], 3, "**Gradient > 50**."),
 DIV,
 D("The valve is the cause",
   "{c}A stiff, calcified aortic valve narrows the outflow. {g}The gradient across it rises; above fifty millimetres of mercury is an indication to operate. {s}Angina and syncope are themselves symptoms of severe stenosis: the thick muscle outgrows its blood supply, and the output cannot rise with effort.",
   svg,
   [show("#cal", "c", dur=0.8, note="Calcific aortic stenosis."), flow("#jet", at=0.6, count=6, dur=1.4, color="#C0392B", r=9),
    show("#g1", "g", dur=0.3), to("#ggf", at=0.3, attr=gset(240, 420, 0.75), dur=1.4, note="Gradient above 50 mm Hg: operate."), show("#t50", at=1.2, pop=True),
    show("#l-s", "s", at=0.2, note="Angina and syncope: symptoms of AS.")],
   hidden=["#cal", "#g1", "#t50", "#l-s"]),
 WN("{a}Angina in aortic stenosis can occur with normal coronaries. {b}Balloon valvuloplasty gives poor, short-lived results in adults. {c}The operation is not deferred until heart failure appears.",
    [W("a", "Angina: coronary disease", "Can occur **without** it."), W("b", "Balloon valvuloplasty", "**Poor**, short-lived in adults."), W("c", "Wait for failure", "**No**: operate now.")]),
 R("Take home. {a}Angina or syncope in aortic stenosis: replace the valve. {answer}A gradient over fifty is an indication.",
   [("a", "AS symptoms: **operate**")],
   "D · **Gradient > 50**"),
])
