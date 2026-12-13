from sb import *
from atlas import *
from parts import lv_long, LVN

LVT = dict(LVN); LVT.update(wall="M282 300 C284 540 370 750 450 790 C530 750 616 540 618 300 Z")
svg = SVG("100 40 1160 940", lv_long(LVN) + f"""
  <g id="gl">{gauge("g", 860, 240, 90, 420, "#2D6CB0", "LV / systemic", 0.9)}</g>
  <text id="t50" x="905" y="220" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">&lt; 50%</text>
  {lab("l-w", 760, 760, ["after 6 weeks against low", "pressure, the left ventricle", "loses muscle"], cls="bad")}
""")

save(39, "When a one-stage switch is ruled out", "39", [
 Q("The question. Which factors preclude a single-stage arterial switch for transposition?", "What rules out a **one-stage arterial switch**?"),
 A("The answers are {reveal}A and D. {state}Age over six weeks with a left ventricular pressure under half systemic, and valvar pulmonary stenosis.",
   ["Over 6 weeks, LV pressure under 50% systemic", "Dynamic LVOT obstruction", "Intramural coronary", "Valvar pulmonary stenosis", "Subpulmonary VSD"], [0, 3],
   "**A** and **D**."),
 DIV,
 D("A ventricle out of training",
   "{w}After birth, the left ventricle pumps only into the low-pressure lungs, and within weeks it loses muscle. {p}After about six weeks, with a pressure under half of systemic, it may fail after a switch. It is first retrained with a band and a shunt.",
   svg,
   [to("#lw", "w", attr={"d": LVT["wall"]}, dur=1.8, note="Deconditioning of the LV against low pulmonary pressure."), show("#l-w", at=0.8),
    to("#gf", "p", attr=gset(240, 420, 0.4), dur=1.2, note="LV pressure under 50% of systemic: two-stage approach."), show("#t50", at=0.8, pop=True)],
   hidden=["#t50", "#l-w"]),
 CMP("The valve that becomes aortic",
   "{v}In a switch, the pulmonary valve becomes the new aortic valve. {n}So a stenotic pulmonary valve rules the switch out. Dynamic outflow obstruction, intramural coronaries and a subpulmonary defect can all be dealt with.",
   SIDE("v", "Valvar pulmonary stenosis", "bad", ["Becomes the **neo-aortic** valve", "**Rules out** the switch"]),
   SIDE("n", "Can be managed", "good", ["Dynamic LVOT obstruction", "Intramural coronary", "Subpulmonary VSD"])),
 R("Take home. {a}A detrained ventricle, or a bad future aortic valve. {answer}A and D.",
   [("a", "**Detrained LV**, stenotic pulmonary valve")],
   "A, D"),
])
