from sb import *
from atlas import *
from parts import badge

svg = SVG("-170 40 1560 920", heart("hlhs") + f"""
  <path id="ff" d="M480 380 C500 320 540 290 566 270 L642 262 L652 200 C700 190 745 290 742 396" fill="none" stroke="none"/>
  <path id="fl" d="M480 380 C500 320 540 290 566 270 C480 262 360 258 186 264" fill="none" stroke="none"/>
  <path id="fr" d="M480 380 C500 320 540 290 566 270 C640 266 720 256 796 244" fill="none" stroke="none"/>
  {lab("l-d", -150, 130, ["the right ventricle", "feeds the body", "through the duct"], (650, 230), "", frm=(200, 150))}
  {badge("b-p", 880, 520, "IV prostaglandin E1: keep it open", "#2F7D5B")}
  {badge("b-o", 880, 600, "oxygen, hyperventilation: avoid", "#C0392B")}
  {lab("l-o", 880, 700, ["lung resistance falls:", "the lungs flood, the", "body starves: acidosis,", "shock"], cls="bad")}
""")

save(34, "Hypoplastic left heart at birth", "34", [
 Q("The question. Initial management of a newborn with hypoplastic left heart syndrome should include which?", "Newborn **HLHS**: first management?"),
 A("The answer is {reveal}A. {state}Intravenous prostaglandin E1.",
   ["IV PGE1", "Supplemental oxygen", "Routine intubation, PCO2 30-35", "Catheterization and balloon septostomy"], 0, "**IV PGE1**."),
 DIV,
 D("The duct is the lifeline",
   "{d}The right ventricle supplies the lungs, and through the duct, the whole body. {p}So the first step is intravenous prostaglandin E1, to keep the duct open. {o}Oxygen and hyperventilation lower the lung resistance. Blood floods the lungs, the body is starved, and acidosis and shock follow.",
   svg,
   [show("#l-d", "d", at=0.2), flow("#ff", at=0.3, count=8, dur=2.2, color="#8E6FB0", r=8, note="Duct-dependent systemic flow."),
    show("#b-p", "p", pop=True, note="IV PGE1 keeps the duct open."), pulse("#pda", at=0.3, times=2, scale=1.08),
    show("#b-o", "o", pop=True, note="Oxygen lowers PVR: pulmonary overcirculation, systemic hypoperfusion."), flow("#fl", at=0.4, count=7, dur=1.8, color="#8E6FB0", r=8), flow("#fr", at=0.5, count=7, dur=1.8, color="#8E6FB0", r=8), show("#l-o", at=1.0)],
   hidden=["#l-d", "#b-p", "#b-o", "#l-o"]),
 WN("{c}Routine intubation is not needed. {d}Balloon septostomy is kept for the few with a restrictive atrial septum.",
    [W("c", "Routine intubation", "**Not** needed."), W("d", "Balloon septostomy", "Only for a **restrictive** septum.")]),
 R("Take home. {a}Keep the duct open, and keep the lung resistance up. {answer}Intravenous prostaglandin E1.",
   [("a", "PGE1 yes, **oxygen no**")],
   "A · **IV PGE1**"),
])
