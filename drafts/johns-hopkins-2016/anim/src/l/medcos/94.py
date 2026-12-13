from sb import *
from atlas import *
from pace import torso

svg = SVG("60 80 1220 860", torso() + f"""
  <g id="pk"><rect x="560" y="270" width="130" height="90" rx="30" fill="#B9BEC6" stroke="#565A61" stroke-width="4"/><path d="M600 270 C580 240 540 236 520 230" fill="none" stroke="#565A61" stroke-width="5"/></g>
  <path id="x1" d="M730 390 L780 440 M780 390 L730 440" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/>
  <path id="x2" d="M560 620 L610 670 M610 620 L560 670" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/>
  {lab("l-p", 840, 200, ["below the clavicle,", "anteromedial, on the", "non-dominant side"], (630, 300), "good")}
  {lab("l-l", 840, 440, ["lateral, towards the", "axilla: pain, migration,", "pull on the leads"], (760, 420), "bad")}
  {lab("l-i", 840, 660, ["inferior: the same,", "and longer leads"], (590, 650), "bad")}
""")

save(94, "Where the pacemaker pocket goes", "94", [
 Q("The question. Where should a transvenous pacemaker pocket be placed, on the non-dominant side?", "Pacemaker **pocket** goes over the?"),
 A("The answer is {reveal}A. {state}The anteromedial chest wall.", ["Anteromedial chest wall", "Anterolateral chest wall", "Inferomedial chest wall", "Inferolateral chest wall"], 0, "**Anteromedial**."),
 DIV,
 D("A quiet spot",
   "{p}The pocket is made on the non-dominant side, so the arm used most does not disturb the generator. It lies anteromedially, below the clavicle, on the pectoral fascia. {l}A lateral pocket, towards the armpit, is uncomfortable, lets the generator migrate, and pulls on the leads with shoulder movement. {i}An inferior pocket has the same problems, and needs longer leads.",
   svg,
   [show("#pk", "p", dur=0.8, note="Anteromedial pocket below the clavicle."), show("#l-p", at=0.6),
    show("#x1", "l", pop=True, note="Not lateral."), show("#l-l", at=0.4), show("#x2", "i", pop=True, note="Not inferior."), show("#l-i", at=0.4)],
   hidden=["#pk", "#x1", "#x2", "#l-p", "#l-l", "#l-i"]),
 P("Why the non-dominant side",
   "{d}The arm used most moves the shoulder most. On the other side, the leads are pulled less, and the generator is disturbed less.",
   [I("d", "Less lead traction", "less generator movement", "good")]),
 R("Take home. {a}High, inside, and on the quiet side. {answer}The anteromedial chest wall.",
   [("a", "Pocket: **anteromedial**, under the clavicle")],
   "A · **Anteromedial**"),
])
