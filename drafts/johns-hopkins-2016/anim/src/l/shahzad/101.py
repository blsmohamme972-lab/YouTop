from sb import *
from parts import *
from atlas import lab

svg = SVG("-60 30 1200 960", f"""
  {heart4(lvad=True)}
  <g id="mvv"><ellipse cx="456" cy="232" rx="34" ry="10" fill="#9AA0A8" stroke="#4E545B" stroke-width="5"/></g>
  <ellipse id="clot" cx="456" cy="244" rx="30" ry="18" fill="#6E1E1E"/>
  <path id="thin" fill="none" stroke="none" d="M600 560 C560 480 500 400 470 300 L456 230 L420 120"/>
  {badge("b-e", 560, 880, "TOE: look at the valve", "#2F7D5B")}
  {lab("l-d", 790, 420, ["The pump carries the", "circulation: little blood", "crosses the new valve"], (520, 846), "", frm=(780, 410))}
  {lab("l-c", 790, 420, ["a still valve can clot,", "despite anticoagulation"], (456, 244), "bad", frm=(780, 410))}
  {lab("l-w", 790, 420, ["Failure to wean after", "a valve replacement:", "suspect the valve"], cls="hl")}
""")

save(101, "Weaning from an LVAD", "101", [
 Q("The question. After a mechanical aortic valve replacement, a patient needed a balloon pump and then a left ventricular assist device. Five days later he cannot be weaned. What is the next step?",
   "Mechanical **AVR**, then **IABP** and **LVAD**; cannot wean at day 5. Next step?"),
 A("The correct answer is {reveal}C. {state}Transoesophageal echocardiography.",
   ["Cardiac transplant", "Place an RVAD", "TOE", "Catheterization for coronary disease", "Consider ECMO"], 2,
   "**TOE**: look at the new valve."),
 DIV,
 D("A valve that stopped moving",
   "{d}While the device carries the circulation, very little blood passes through the ventricle, and across the new valve. {c}A mechanical valve can therefore thrombose, in spite of anticoagulation. {w}So a patient who fails to wean after a valve replacement must be suspected of it. The next step is a transoesophageal echo, to look at the valve.",
   svg,
   [flow("#lvadpath", "d", until="w", count=7, dur=2.6, color="#C0392B", r=9, note="LVAD support: little transvalvular flow."), show("#mvv", at=0.2, pop=True), show("#l-d", at=0.3),
    show("#clot", "c", dur=0.4, note="Prosthetic valve thrombosis despite anticoagulation."), to("#clot", at=0.4, attr={"rx": 44, "ry": 26}, dur=1.6), hide("#l-d", dur=0.2), show("#l-c", at=0.3),
    show("#b-e", "w", pop=True, note="TOE before escalating support."), hide("#l-c", dur=0.2), show("#l-w", at=0.3)],
   hidden=["#mvv", "#clot", "#b-e", "#l-d", "#l-c", "#l-w"]),
 WN("Why not the others? {b}A right-sided device, {e}ECMO {a}or a transplant are the tempting escalations, but a correctable cause must be excluded first. {d}Catheterization looks for coronary disease, which is not the likely problem.",
    [W("b", "B · RVAD", "exclude a **correctable** cause first"), W("e", "E · ECMO", "escalation, not **diagnosis**"), W("a", "A · transplant", "too early"), W("d", "D · catheterization", "coronaries **unlikely**")]),
 R("Take home. {a}Little flow across a new valve can let it clot. {answer}Get a TOE before escalating.",
   [("a", "Can't wean after AVR: **check the valve**")],
   "C · **TOE**"),
])
