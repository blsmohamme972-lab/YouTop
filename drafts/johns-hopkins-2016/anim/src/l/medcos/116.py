from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="lung"><path d="M-160 120 C-60 80 60 140 80 300 C90 460 40 620 -60 680 C-160 640 -190 420 -160 120 Z" fill="#F3D9D5" stroke="#C9A39C" stroke-width="4"/></g>
  <g id="sci">{tube("M20 260 C60 420 80 600 150 760 C200 840 280 880 330 880", 22, "art", cap="round")}</g>
  {tube("M330 900 L330 760", 60, "ven", "ivc")}
  {lab("l-a", 870, 150, ["fixed split S2, a flow", "murmur: an atrial", "septal defect"], (500, 356), "")}
  {lab("l-s", 870, 520, ["the scimitar: a right", "pulmonary vein curving", "down to the IVC"], (90, 560), "bad")}
  {lab("l-g", 870, 760, ["an arteriogram shows", "the drainage and the", "lung's arterial supply"], cls="good")}
""")

save(116, "A scimitar on the chest film", "116", [
 Q("The question. A five-year-old has a pulmonary flow murmur, fixed splitting and a right ventricular lift. Which statement is true?", "ASD signs, and a **scimitar** on the film: which is true?"),
 A("The answer is {reveal}B. {state}A scimitar syndrome on the chest film calls for an arteriogram.",
   ["Cardiomegaly calls for catheterization", "Scimitar findings: arteriogram", "Secundum defect: an anomalous vein", "PVR 14 Wood units: repair early", "Qp/Qs 1.8: observe"], 1, "**B**."),
 DIV,
 D("A curved vein",
   "{a}A flow murmur, fixed splitting of the second sound and a right ventricular lift point to an atrial septal defect. {s}In the scimitar syndrome, a right pulmonary vein curves down to the inferior vena cava, and shows on the film like a Turkish sword. {g}An arteriogram shows the anomalous drainage, and the arterial supply of the right lung, which can come from the aorta.",
   svg,
   [show("#h-sec", "a", pop=True), flow("#f-lr", at=0.4, count=5, dur=1.6, color="#C0392B", r=8, note="ASD: left-to-right shunt."), show("#l-a", at=0.6),
    show("#lung", "s", dur=0.5), show("#sci", at=0.3, dur=1.0, note="Scimitar vein to the IVC."), show("#l-s", at=0.8),
    show("#l-g", "g", at=0.2, note="Arteriogram: drainage and arterial supply.")],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#lung", "#sci", "#l-a", "#l-s", "#l-g"]),
 WN("{a}Cardiomegaly alone does not need catheterization. {c}A secundum defect does not imply an anomalous vein. {d}A resistance of fourteen Wood units makes repair dangerous, not urgent. {e}A shunt of one point eight is closed, not watched.",
    [W("a", "Cardiomegaly: catheterize", "**Not** by itself."), W("c", "Secundum: anomalous vein", "**Not** implied."), W("d", "PVR 14: repair early", "**Dangerous**."), W("e", "Qp/Qs 1.8: observe", "**Close** it.")]),
 R("Take home. {a}A sword on the film needs an arteriogram. {answer}B.",
   [("a", "Scimitar: **arteriogram**")],
   "B · **Arteriogram**"),
])
