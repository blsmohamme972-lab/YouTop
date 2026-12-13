from sb import *
from atlas import *
from parts import LIMA, plaque

VG = "M520 300 C620 260 700 330 690 440 C684 520 662 560 652 600"
svg = SVG("-60 30 1440 900", ext() + f"""
  <g id="vg">{tube(VG, 14, "ven", cap="round")}</g>
  {plaque("pv", 690, 430, 16)}
  <g id="deb">{"".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#9C8B4E"/>' for x, y in ((680, 500), (670, 560), (660, 640), (652, 700)))}</g>
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}</g>
  {lab("l-v", 910, 300, ["the old vein graft to", "the LAD: 70% narrowed"], (690, 420), "bad")}
  {lab("l-d", 910, 520, ["handling it showers", "debris downstream"], (664, 600), "bad")}
  {lab("l-l", 910, 160, ["add the LIMA,", "leave the vein"], (720, 280), "good")}
""")

save(11, "Redo bypass to the LAD", "11", [
 Q("The question. Ten years after bypass, a sixty-five-year-old has unstable angina. The native LAD is occluded, its vein graft is seventy percent narrowed, and the LIMA is intact. At the redo operation, what is the best strategy for the LAD?", "Redo CABG, diseased **vein graft** to LAD: strategy?"),
 A("The answer is {reveal}B. {state}Leave the old vein graft in place and add the LIMA.", ["Leave it, add a new vein", "Leave it, add the LIMA", "Remove it, new vein", "Remove it, use the LIMA"], 1, "**B**."),
 DIV,
 D("Do not touch the old graft",
   "{v}The old vein graft to the LAD is diseased but still open. {d}Handling or removing a diseased vein graft can shower debris into the coronary bed, and cause an infarction at operation. {l}So the old graft stays, and the left internal mammary artery is added to the LAD. It has the best long-term patency, and takes over as the vein fails.",
   svg,
   [show("#vg", "v", dur=0.6), show("#pv", at=0.6, pop=True), show("#l-v", at=0.6),
    show("#deb", "d", dur=0.4), to("#deb", at=0.4, y=120, dur=1.6, note="Debris into the coronary bed."), show("#l-d", at=0.6), hide("#deb", at=2.2, dur=0.4),
    show("#gr", "l", dur=1.0, note="Add the LIMA."), show("#l-l", at=0.6)],
   hidden=["#vg", "#pv", "#deb", "#gr", "#l-v", "#l-d", "#l-l"]),
 WN("{a}A new vein graft gives up the survival benefit of the mammary artery. {c}And removing the old graft adds the risk of emboli, for no benefit.",
    [W("a", "New vein graft", "**Loses** the LIMA benefit."), W("c", "Remove the old graft", "**Emboli**, no benefit.")]),
 R("Take home. {a}Leave the diseased vein alone, and give the LAD the mammary. {answer}B.",
   [("a", "Redo: **leave the vein, add the LIMA**")],
   "B"),
])
