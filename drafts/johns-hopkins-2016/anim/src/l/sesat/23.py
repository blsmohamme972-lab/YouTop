from sb import *
from atlas import *
from aorta import aorta, INN
from parts import badge

svg = SVG("0 0 1360 1000", DEFS + tube("M220 700 L220 190", 64, "ven", "svc") + aorta() + f"""
  <path id="flap" d="M374 640 L374 320 C380 150 660 150 666 320 L666 940" fill="none" stroke="#2C2F34" stroke-width="5" stroke-dasharray="14 8"/>
  <path id="x1" d="M150 50 L190 90 M190 50 L150 90" stroke="#2C2F34" stroke-width="9" stroke-linecap="round"/>
  <path id="x2" d="M380 120 L420 160 M420 120 L380 160" stroke="#2C2F34" stroke-width="9" stroke-linecap="round"/>
  <g id="fem">{tube("M760 990 C720 970 700 960 690 945", 14, "gold", cap="round")}</g>
  <path id="up" d="M680 940 L680 320 C680 160 380 160 370 320 L366 620" fill="none" stroke="none"/>
  <path id="rcp" d="M220 700 L220 200" fill="none" stroke="none"/>
  {badge("dhca", 900, 820, "deep hypothermic arrest", "#2D6CB0", 380)}
  {lab("l-x", 900, 140, ["right axillary dissected,", "innominate from the", "false lumen"], (410, 140), "bad")}
  {lab("l-f", 900, 620, ["femoral artery:", "quick inflow"], (720, 960), "good")}
  {lab("l-r", 900, 400, ["retrograde cerebral", "perfusion through the SVC"], (230, 300), "good")}
""")

save(23, "When the usual route is dissected", "23", [
 Q("The question. A sixty-one-year-old with an acute type A dissection, tamponade and a cool right arm goes to theatre. The innominate artery arises from the false lumen, and the axillary artery is dissected. What is the best management?", "Type A, **axillary and innominate dissected**: cannulation?"),
 A("The answer is {reveal}B. {state}Femoral cannulation, deep hypothermic arrest, and retrograde cerebral perfusion.", ["Central cannulation, DHCA, RCP", "Femoral cannulation, DHCA, RCP", "Left axillary, moderate cooling, ACP", "Right axillary, DHCA, RCP"], 1, "**B**."),
 DIV,
 D("Another way in, another way to the brain",
   "{x}The usual first choice, the right axillary artery, is dissected, and the innominate artery arises from the false lumen. {f}So arterial inflow comes from the femoral artery, quick to reach in a patient with tamponade. {c}The body is cooled deeply for circulatory arrest. {r}And the brain is protected by retrograde perfusion through the superior vena cava, without touching the dissected head vessels.",
   svg,
   [drw("#flap", "x", dur=1.2), show("#x1", at=0.8, pop=True), show("#x2", at=1.0, pop=True), show("#l-x", at=1.0),
    show("#fem", "f", dur=0.6), flow("#up", at=0.6, count=4, dur=2.2, color="#C0392B", r=10), show("#l-f", at=0.6, note="Femoral inflow."),
    show("#dhca", "c", pop=True, note="Deep hypothermic arrest."),
    flow("#rcp", "r", count=4, dur=2.0, color="#2D6CB0", r=10, note="Retrograde cerebral perfusion."), show("#l-r", at=0.4)],
   hidden=["#flap", "#x1", "#x2", "#fem", "#dhca", "#l-x", "#l-f", "#l-r"]),
 WN("{a}Cannulating a leaking, dissected aorta with tamponade is dangerous. {d}The right axillary is itself dissected. {c}And the left axillary would not reliably reach the brain through a dissected innominate.",
    [W("a", "Central cannulation", "**Dangerous** here."), W("d", "Right axillary", "**Dissected**."), W("c", "Left axillary, ACP", "Brain **not reliably** reached.")]),
 R("Take home. {a}Axillary dissected: femoral inflow, deep cooling, retrograde brain perfusion. {answer}B.",
   [("a", "Axillary dissected: **femoral + DHCA + RCP**")],
   "B"),
])
