from sb import *
from atlas import *
from parts import badge

svg = SVG("-280 120 1200 840", f"""
  {vol("M80 220 C60 400 70 700 140 860 L780 860 C840 700 850 400 820 220 C600 170 300 170 80 220 Z", "atr", "raw", lx=.3, ly=.2)}
  <text class="mono" x="560" y="840">RIGHT ATRIUM, OPENED</text>
  <ellipse cx="450" cy="640" rx="270" ry="96" fill="#F1E6CB" stroke="#8C7A46" stroke-width="6"/>
  <path d="M190 640 L710 640" stroke="#8C7A46" stroke-width="4" stroke-dasharray="10 10"/>
  <path id="asd" d="M200 600 C240 420 660 420 700 600 C620 560 280 560 200 600 Z" fill="#B97A6E"/>
  <text x="450" y="520" text-anchor="middle" style="font-size:26px;font-weight:600;fill:#F8F0DC">primum defect</text>
  <ellipse id="cs" cx="210" cy="760" rx="40" ry="26" fill="#3F4D94"/>
  <ellipse id="node" cx="296" cy="700" rx="26" ry="18" fill="#E8B23A" stroke="#7A5A10" stroke-width="4"/>
  <path id="bad" d="M700 600 C620 560 420 560 330 640 C300 680 260 720 210 730" fill="none" stroke="#E8472A" stroke-width="9" stroke-dasharray="14 10"/>
  <path id="good" d="M700 600 C620 560 420 560 330 640 C330 700 300 800 220 806 C150 806 140 740 170 720" fill="none" stroke="#2F7D5B" stroke-width="9" stroke-dasharray="14 10"/>
  <path id="csf" d="M210 760 C250 700 300 640 380 560" fill="none" stroke="none"/>
  {badge("b-b", 520, 760, "heart block", "#C0392B")}
  {lab("l-a", -265, 160, ["A partial AV canal:", "a primum defect", "above the AV valves"], cls="")}
  {lab("l-n", -265, 160, ["The AV node lies", "between the coronary", "sinus and the septum"], (296, 700), "hl", frm=(60, 250))}
  {lab("l-s", -265, 160, ["A stitch line straight", "across it: block"], cls="bad")}
  {lab("l-g", -265, 160, ["Go round the sinus:", "it drains to the left", "atrium; the node is safe"], cls="good")}
""")

save(94, "Partial atrioventricular canal", "94", [
 Q("The question. During repair of a partial atrioventricular canal defect, why is the coronary sinus left on the left side of the heart?",
   "Partial AV canal repair: why is the **coronary sinus** left on the **left side**?"),
 A("The correct answer is {reveal}D. {state}To prevent conduction block.",
   ["To relieve right atrial pressure", "Suturing is easier", "It would be occluded on the right", "To prevent conduction blocks", "To prevent kinking of the right coronary artery"], 3,
   "To protect the **AV node**."),
 DIV,
 D("Stitching round the node",
   "{a}A partial atrioventricular canal is repaired by closing the primum defect with a patch. {n}Here the atrioventricular node is displaced, and lies between the coronary sinus and the crest of the ventricular septum. {s}A suture line taken straight across that area can cause heart block. {g}So the stitches are carried round the far side of the coronary sinus. The sinus then drains to the left atrium, and the node is spared.",
   svg,
   [pulse("#asd", "a", times=2, scale=1.02, note="Partial AVSD: primum ASD closed with a patch."), show("#l-a", at=0.3),
    pulse("#node", "n", times=3, scale=1.3, note="The AV node is displaced: between the coronary sinus and the crest of the septum."), hide("#l-a", dur=0.2), show("#l-n", at=0.3),
    show("#bad", "s", dur=1.0, note="Suturing across the triangle of Koch region: complete heart block."), show("#b-b", at=0.8, pop=True), hide("#l-n", dur=0.2), show("#l-s", at=0.3),
    hide("#bad", "g", dur=0.3), hide("#b-b", dur=0.3), show("#good", at=0.3, dur=1.0, note="Suture line around the coronary sinus: CS drains to the left atrium."), flow("#csf", at=1.2, count=4, dur=1.6, color="#3F4D94", r=9), hide("#l-s", dur=0.2), show("#l-g", at=0.3)],
   hidden=["#bad", "#good", "#b-b", "#l-a", "#l-n", "#l-s", "#l-g"]),
 P("A small price",
   "{a}The coronary venous blood now enters the left atrium: a small right-to-left shunt. {b}It causes minimal desaturation, and is well tolerated.",
   [I("a", "Small **right-to-left** shunt"), I("b", "**Minimal** desaturation, well tolerated", icon="check")]),
 R("Take home. {a}Keep the stitches away from the displaced node. {answer}The sinus goes left to prevent conduction block.",
   [("a", "AVSD: suture **around** the coronary sinus")],
   "D · **To prevent conduction block**"),
])
