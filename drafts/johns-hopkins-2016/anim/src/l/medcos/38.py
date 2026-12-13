from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="bal"><path d="M650 360 L1000 360" stroke="#8F8A80" stroke-width="6"/><ellipse cx="640" cy="360" rx="40" ry="32" fill="#F2CB5C" stroke="#9A7420" stroke-width="4"/></g>
  <path id="fx" d="M700 340 C620 350 560 356 500 356 C420 356 360 340 300 330 M300 380 C380 380 440 370 500 366 C580 366 640 380 700 390" fill="none" stroke="none"/>
  {lab("l-p", 130, 150, ["two circuits side by", "side: life depends", "on mixing"], cls="bad", anchor="end")}
  {badge("b-1", -180, 700, "PGE1: keep the duct open", "#2F7D5B")}
  {badge("b-2", -180, 770, "IV fluid: fuller atria", "#2F7D5B")}
  {badge("b-3", -180, 840, "balloon septostomy: mix", "#2F7D5B")}
""")

save(38, "Newborn transposition, intact septum", "38", [
 Q("The question. What is optimal treatment for a newborn with transposition and an intact ventricular septum?", "Newborn **TGA, intact septum**: best treatment?"),
 A("The answers are {reveal}A, B and E. {state}Prostaglandin E1, intravenous fluid, and balloon atrial septostomy.",
   ["PGE1 to keep the duct open", "IV fluid for volume", "Hyperventilation", "Oxygen", "Balloon atrial septostomy"], [0, 1, 4], "**A, B, E**."),
 DIV,
 D("Make them mix",
   "{p}In transposition, the two circulations run side by side, and the baby lives only on the mixing between them. {d}Prostaglandin keeps the duct open, for more mixing and lung flow. {f}Fluid fills the atria. {s}And balloon septostomy tears the atrial septum wider: the best way to mix.",
   svg,
   [show("#l-p", "p", at=0.2, note="Parallel circulations: survival depends on mixing."),
    show("#b-1", "d", pop=True, note="PGE1: ductal patency."), show("#b-2", "f", pop=True, note="Volume: better atrial filling and mixing."),
    show("#bal", "s", dur=0.4, note="Balloon atrial septostomy."), to("#bal", at=0.5, x=-260, dur=1.0, ease="power3.in"), show("#h-sec", at=1.2, pop=True), hide("#bal", at=1.6, dur=0.3), show("#b-3", at=1.4, pop=True),
    flow("#fx", at=1.8, count=8, dur=2.0, color="#8E6FB0", r=8)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#bal", "#l-p", "#b-1", "#b-2", "#b-3"]),
 WN("{c}Hyperventilation and extra oxygen raise lung flow, but not mixing; they barely help, and may harm.",
    [W("c", "Hyperventilation, oxygen", "Do **not** improve mixing.")]),
 R("Take home. {a}Two circuits must mix. {answer}Prostaglandin, fluid, and a balloon septostomy.",
   [("a", "Duct, volume, **septostomy**")],
   "A, B, E"),
])
