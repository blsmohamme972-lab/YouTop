from sb import *
from atlas import *

svg = SVG("-60 40 1300 920", coarct() + tube("M330 900 C400 800 500 690 604 622", 90, "ven", "pa") + f"""
  <path id="fd" d="M714 494 C688 534 650 574 616 606 C540 680 440 780 360 880" fill="none" stroke="none"/>
  {lab("l-d", 860, 300, ["an open duct: aorta to", "pulmonary artery, in", "systole and diastole"], (680, 540), "")}
  {lab("l-p", 860, 560, ["the pulmonary arteries", "grow large with the", "extra flow"], (480, 760), "bad")}
  {lab("l-o", 860, 780, ["rising oxygen closes", "the duct after birth"], (660, 560), "good")}
""")

save(121, "A machinery murmur in a premature baby", "121", [
 Q("The question. A premature infant in respiratory distress has a continuous machinery murmur. Which statements are true?", "Premature infant, **machinery murmur**: which are true?"),
 A("The answers are {reveal}B and E. {state}Large pulmonary arteries suggest a ductus, and the duct normally closes as oxygen rises.",
   ["Most likely coarctation", "Large pulmonary arteries: PDA likely", "Prostaglandin constricts the duct", "Delay repair until breathing improves", "Closure depends on rising oxygen"], [1, 4], "**B** and **E**."),
 DIV,
 D("An open duct",
   "{d}In a premature infant, a continuous machinery murmur most likely comes from a patent ductus arteriosus, with flow from the aorta to the pulmonary artery in systole and in diastole. {p}The extra flow enlarges the pulmonary arteries. {o}Normally, the rise in oxygen after birth, and the fall in prostaglandins, close the duct.",
   svg,
   [flow("#fd", "d", count=7, dur=1.8, color="#C0392B", r=9, note="PDA: continuous left-to-right flow."), show("#l-d", at=0.6),
    pulse("#pa", "p", times=2, scale=1.04, note="Large pulmonary arteries."), show("#l-p", at=0.4),
    to("#duct", "o", attr={"opacity": 0.2}, dur=1.4, note="Oxygen closes the duct."), show("#l-o", at=0.6)],
   hidden=["#co", "#l-d", "#l-p", "#l-o"]),
 WN("{a}Coarctation is not the likely cause. {c}Prostaglandin keeps the duct open; it does not constrict it. {d}A significant duct in a ventilated premature baby is closed early, not delayed.",
    [W("a", "Coarctation", "**PDA** is likelier."), W("c", "Prostaglandin constricts", "It keeps it **open**."), W("d", "Delay repair", "Close it **early**.")]),
 R("Take home. {a}Big pulmonary arteries, an open duct; oxygen shuts it. {answer}B and E.",
   [("a", "PDA: **oxygen** closes the duct")],
   "B, E"),
])
