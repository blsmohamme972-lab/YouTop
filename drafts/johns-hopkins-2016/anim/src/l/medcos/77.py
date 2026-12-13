from sb import *
from atlas import *
from parts import axes, badge

CUR = "M220 700 C300 640 420 520 560 420 C700 330 860 280 1000 260"
svg = SVG("60 100 1180 820", axes(200, 760, 1040, 180, "age at operation", "years a tissue valve lasts") + f"""
  <path id="cur" d="{CUR}" fill="none" stroke="#2F7D5B" stroke-width="8" stroke-linecap="round"/>
  <rect id="yz" x="200" y="180" width="200" height="580" fill="#C0392B" fill-opacity=".12"/>
  {badge("b-y", 220, 200, "under 30: mechanical", "#C0392B")}
  {badge("b-o", 720, 200, "elderly: tissue", "#2F7D5B")}
  {lab("l-y", 420, 640, ["in the young, a tissue", "valve wears out fast"], (300, 650), "bad")}
""")

save(77, "Who gets a mechanical valve", "77", [
 Q("The question. Which is a relative indication for a mechanical rather than a tissue valve?", "**Mechanical** rather than **tissue** valve?"),
 A("The answer is {reveal}A. {state}A patient younger than thirty.", ["Patient younger than 30", "Young woman wanting children", "Elderly patient", "Tricuspid replacement"], 0, "**Younger than 30**."),
 DIV,
 D("Age decides the wear",
   "{c}A tissue valve wears out, and it wears out faster the younger the patient. {y}So in a patient younger than thirty, a mechanical valve, which lasts for decades, is the usual choice, with lifelong warfarin. {o}In the elderly, a tissue valve outlasts the patient.",
   svg,
   [drw("#cur", "c", dur=1.6, note="Tissue valve durability rises with age."), show("#yz", "y", dur=0.6), show("#b-y", at=0.3, pop=True, note="Young: mechanical, lasts decades."), show("#l-y", at=0.6),
    show("#b-o", "o", pop=True, note="Elderly: tissue valve.")],
   hidden=["#cur", "#yz", "#b-y", "#b-o", "#l-y"]),
 TB("Which valve",
   "{w}A young woman who wants children: tissue, because warfarin harms the foetus. {e}An elderly patient: tissue. {t}Tricuspid replacement: tissue. {y}Under thirty: mechanical.",
   ["Patient", "Valve"],
   [ROW(["Wants children", "Tissue: warfarin harms the foetus"], "w"), ROW(["Elderly", "Tissue"], "e"), ROW(["Tricuspid position", "Tissue"], "t"), ROW(["Younger than 30", "Mechanical"], "y", hi=True)]),
 R("Take home. {a}Young patients wear tissue valves out. {answer}Younger than thirty.",
   [("a", "**Under 30**: mechanical")],
   "A · **Under 30**"),
])
