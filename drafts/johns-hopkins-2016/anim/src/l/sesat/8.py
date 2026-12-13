from sb import *
from atlas import *
from parts import axes

CURVE = "M160 240 C220 260 300 330 380 420 C460 500 560 560 880 590"
svg = SVG("60 140 1300 640", axes(140, 640, 900, 200, "time after onset of pain", "operative mortality") + f"""
  <path id="cv" d="{CURVE}" fill="none" stroke="#C0392B" stroke-width="7"/>
  <g id="m12"><path d="M210 640 L210 230" stroke="#8F8A80" stroke-width="4" stroke-dasharray="8 8"/><text class="s" x="210" y="216" text-anchor="middle">12 h: cath</text></g>
  <g id="m72"><path d="M480 640 L480 230" stroke="#2F7D5B" stroke-width="5" stroke-dasharray="8 8"/><text class="good" x="480" y="216" text-anchor="middle">72 h</text></g>
  <rect id="zone" x="480" y="230" width="420" height="410" fill="#2F7D5B" fill-opacity=".08"/>
  {lab("l-e", 960, 300, ["the first days of a", "transmural infarction:", "higher mortality"], (260, 300), "bad")}
  {lab("l-l", 960, 520, ["stable, pain free:", "CABG after 72 hours"], (640, 560), "good")}
""")

save(8, "When to operate after STEMI", "8", [
 Q("The question. A fifty-seven-year-old diabetic has an ST-elevation infarction. Catheterization at twelve hours shows three-vessel disease. He is now pain free, with an ejection fraction of thirty-five percent. What is the best next step?", "Stable after **STEMI**, 3-vessel disease: next step?"),
 A("The answer is {reveal}B. {state}Bypass more than seventy-two hours after the pain began.", ["6 weeks of medicine, then CABG", "CABG after 72 hours", "Immediate PCI of the culprit", "Urgent CABG with a balloon pump"], 1, "**B**."),
 DIV,
 D("Let the infarct settle",
   "{e}Operating in the first days of a transmural infarction carries a clearly higher mortality. {l}So a stable, pain-free patient waits, and the operation is done more than seventy-two hours after the pain began. {s}He is diabetic, with three-vessel disease and a reduced ejection fraction: that favours bypass over stenting.",
   svg,
   [show("#ax", "e", dur=0.3), drw("#cv", at=0.2, dur=2.0), show("#m12", at=0.6, dur=0.4), show("#l-e", at=1.2),
    show("#m72", "l", dur=0.5, note="Wait for 72 hours."), show("#zone", at=0.3, dur=0.6), show("#l-l", at=0.6),
    pulse("#zone", "s", times=1, scale=1.0, note="Diabetes, 3 vessels: surgery.")],
   hidden=["#ax", "#cv", "#m12", "#m72", "#zone", "#l-e", "#l-l"]),
 WN("{d}An urgent operation with a balloon pump is for ongoing ischaemia, shock or a mechanical complication: he has none. {a}Six weeks of waiting only adds the risk of a new event. {c}And stenting one culprit vessel undertreats diabetic three-vessel disease.",
    [W("d", "Urgent CABG with IABP", "No **ischaemia**, shock or rupture."), W("a", "Wait 6 weeks", "Adds **risk**."), W("c", "PCI of the culprit", "**Undertreats** 3 vessels.")]),
 R("Take home. {a}Stable after STEMI: operate after seventy-two hours. {answer}B.",
   [("a", "Stable STEMI: CABG **after 72 h**")],
   "B"),
])
