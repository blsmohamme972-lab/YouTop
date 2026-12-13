from sb import *
from atlas import *

svg = SVG("-60 30 1420 900", ext("tga") + f"""
  {lab("l-a", 910, 160, ["the aorta arises in front,", "from the right ventricle"], (500, 300), "bad")}
  {lab("l-p", 910, 380, ["the vessel behind, from", "the left ventricle, is the", "pulmonary artery"], (640, 380), "")}
  {lab("l-e", 910, 640, ["on the film: an egg", "on its side"], cls="hl")}
""")

save(114, "Blue within hours of birth", "114", [
 Q("The question. A baby is cyanotic within two hours of birth, and the heart looks like an egg on its side. Which statements are true?", "Cyanotic in **hours**, **egg on its side**: which are true?"),
 A("The answers are {reveal}A and B. {state}Transposition is the commonest cause, and the posterior vessel from the left ventricle is the pulmonary artery.",
   ["Commonest cause: transposition", "Posterior vessel from the LV: pulmonary artery", "Catheterization adds little", "ECG shows reversed dominance", "Prostaglandin raises PVR"], [0, 1], "**A** and **B**."),
 DIV,
 D("Swapped arteries",
   "{a}A baby clearly blue within hours of birth most often has transposition of the great arteries. The aorta arises in front, from the right ventricle. {p}The vessel behind it, leaving the left ventricle, is the pulmonary artery, as echocardiography shows. {e}On the chest film, the narrow pedicle gives the heart the look of an egg on its side.",
   svg,
   [pulse("#ao", "a", times=2, scale=1.03, note="TGA: the aorta from the right ventricle."), show("#l-a", at=0.4),
    pulse("#pa", "p", times=2, scale=1.04, note="The posterior vessel from the LV is the pulmonary artery."), show("#l-p", at=0.4),
    show("#l-e", "e", at=0.2, note="Egg on its side.")],
   hidden=["#l-a", "#l-p", "#l-e"]),
 WN("{c}Catheterization still adds information, and is often used for balloon septostomy. {d}The ECG is not diagnostic. {e}Prostaglandin keeps the duct open; it does not raise pulmonary resistance.",
    [W("c", "Catheter adds little", "Adds, and allows **septostomy**."), W("d", "ECG diagnostic", "**Not** diagnostic."), W("e", "PGE raises PVR", "It keeps the **duct** open.")]),
 R("Take home. {a}Blue in hours: think transposition. {answer}A and B.",
   [("a", "Early cyanosis: **TGA**")],
   "A, B"),
])
