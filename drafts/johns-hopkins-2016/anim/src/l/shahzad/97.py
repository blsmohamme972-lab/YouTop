from sb import *
from atlas import *
from parts import badge

svg = SVG("-190 0 1120 980", ext() + f"""
  <g id="rs">{tube("M480 66 C400 90 300 150 240 330", 22, "gold", cap="round")}</g>
  <path id="drop" d="M220 360 C200 500 150 650 120 820" fill="none" stroke="none"/>
  <g id="drain"><rect x="40" y="840" width="160" height="90" rx="12" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><rect id="fill" x="46" y="922" width="148" height="4" fill="#E8D48A"/></g>
  <g id="ls">{tube("M690 70 C780 120 840 220 860 336", 26, "art", cap="round")}</g>
  {badge("b-t", 240, 880, "no triglycerides: not chyle", "#2D6CB0")}
  {lab("l-s", -170, 110, ["A right shunt: the", "subclavian artery to", "the pulmonary artery"], (300, 150), "", frm=(100, 200))}
  {lab("l-l", -170, 110, ["Plasma-like fluid", "keeps draining"], cls="bad")}
  {lab("l-n", -170, 110, ["Take the right shunt", "down; make a classic", "shunt on the left"], (800, 200), "good", frm=(100, 150))}
""")

save(97, "Blalock-Taussig shunt", "97", [
 Q("The question. Two days after a right Blalock-Taussig shunt for tricuspid atresia, a child drains plasma-like fluid free of triglycerides, and keeps draining. What is the next step?",
   "After a right **BT shunt**: persistent **plasma-like drainage**, no triglycerides. Next step?"),
 A("The correct answer is {reveal}A. {state}A classic BT shunt on the other side, and removal of the right shunt.",
   ["Contralateral classic BT shunt, remove the right one", "Percutaneous drainage", "Remove the shunt", "Revise the shunt", "Start TPN"], 0,
   "Move the shunt to the **other side**."),
 DIV,
 D("A shunt that weeps",
   "{s}A Blalock-Taussig shunt carries blood from the subclavian artery to the pulmonary artery. {l}Very rarely, serous, plasma-like fluid leaks after it, and keeps draining from the chest. {t}It contains no triglycerides, so it is not chyle. {n}The treatment is to remove the shunt, and place a classic Blalock-Taussig shunt on the other side, using the child's own subclavian artery.",
   svg,
   [drw("#rs path", "s", dur=1.0, note="Modified right BT shunt."), show("#l-s", at=0.3),
    flow("#drop", "l", until="n", count=8, dur=1.6, color="#E8D48A", r=9, note="Serous (plasma-like) leak through the graft."), to("#fill", at=0.4, attr={"y": 860, "height": 66}, dur=3.0), hide("#l-s", dur=0.2), show("#l-l", at=0.3),
    show("#b-t", "t", pop=True, note="Triglycerides absent: chylothorax excluded."),
    hide("#rs", "n", dur=0.6, note="Remove the shunt; contralateral classic BT shunt."), drw("#ls path", at=0.6, dur=1.0), hide("#l-l", dur=0.2), show("#l-n", at=0.3)],
   hidden=["#b-t", "#l-s", "#l-l", "#l-n"]),
 WN("Why not the others? {b}Draining {d}or revising the same shunt does not stop the leak. {c}Removing it alone leaves a child with tricuspid atresia without lung blood flow. {e}And it is not chyle, so nutrition is not the treatment.",
    [W("b", "B · drainage", "does not stop the **leak**"), W("d", "D · revise", "the same **graft** keeps weeping"), W("c", "C · remove only", "no **lung blood flow**"), W("e", "E · TPN", "**not chyle**")]),
 R("Take home. {a}A weeping graft is replaced by the child's own artery, on the other side. {answer}Remove the right shunt and make a classic left one.",
   [("a", "Serous leak after BT: **classic shunt, other side**")],
   "A · **Contralateral classic BT shunt**"),
])
