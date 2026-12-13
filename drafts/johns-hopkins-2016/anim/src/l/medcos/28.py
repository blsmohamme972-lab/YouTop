from sb import *
from atlas import *

svg1 = SVG("100 30 1200 940", heart("tof") + tube("M650 252 C652 232 654 214 656 196", 26, "mix", "pda") + f"""
  <g id="bt">{tube("M516 112 C440 130 360 190 326 256", 20, "graft", cap="round")}</g>
  {lab("l-p", 900, 120, ["prostaglandin E1 keeps", "the duct open while", "the baby is moved"], (656, 220), "good")}
  {lab("l-b", 900, 420, ["a subclavian-to-", "pulmonary shunt,", "opposite the arch"], (420, 160), "good")}
""")
svg2 = SVG("100 30 1200 940", heart("repaired") + f"""
  {lab("l-v", 900, 560, ["the VSD closed", "with a patch"], (462, 530), "good")}
  {lab("l-o", 900, 300, ["a transannular patch", "opens the outflow"], (490, 380), "good")}
""")

save(28, "Treating tetralogy", "28", [
 Q("The question. Surgical treatment of tetralogy of Fallot can include all of these, except which?", "Treatment of tetralogy: all **except**?"),
 A("The answer is {reveal}B. {state}Banding the pulmonary artery.",
   ["PGE1 to keep the duct open for transfer", "Pulmonary artery banding in an acyanotic patient", "A subclavian-to-pulmonary shunt opposite the arch", "VSD closure and transannular patch at 2 days"], 1,
   "**Pulmonary artery banding**."),
 DIV,
 D("Keeping the lungs supplied",
   "{p}A newborn with severe cyanosis is kept alive with prostaglandin E1, which keeps the duct open while the baby is moved. {b}A shunt from the subclavian to the pulmonary artery, on the side opposite the arch, is an accepted palliation.",
   svg1,
   [show("#pda", "p", dur=0.6, note="PGE1 maintains ductal patency."), show("#l-p", at=0.4),
    show("#bt", "b", dur=0.8, note="Blalock-Taussig shunt opposite the arch."), show("#l-b", at=0.6)],
   hidden=["#pda", "#bt", "#l-p", "#l-b"]),
 D("Complete repair",
   "{v}Complete repair closes the defect with a patch, {o}and opens the outflow with a transannular patch. It can be done even in the first days of life.",
   svg2,
   [pulse("#vpatch", "v", times=2, scale=1.06, note="VSD patch closure."), show("#l-v", at=0.3),
    pulse("#opatch", "o", times=2, scale=1.04, note="Transannular patch, even in the newborn."), show("#l-o", at=0.3)],
   hidden=["#l-v", "#l-o"]),
 WN("{b}Banding is never used in tetralogy: the outflow is already obstructed, and a band would only cut the lung flow further.",
    [W("b", "Pulmonary artery banding", "**Never**: the outflow is already narrow.")]),
 R("Take home. {a}Open the duct, add a shunt, or repair; never band. {answer}Banding is the exception.",
   [("a", "Duct, shunt, repair: **never a band**")],
   "B · **Banding**"),
])
