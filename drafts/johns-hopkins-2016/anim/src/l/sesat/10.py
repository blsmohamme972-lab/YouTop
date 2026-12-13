from sb import *
from atlas import *
from parts import LIMA

svg = SVG("-60 30 1440 900", ext() + f"""
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}</g>
  <path id="zone" d="M600 520 C700 560 720 720 640 860 C600 820 580 640 600 520 Z" fill="#7F92D6" fill-opacity=".45"/>
  <path id="kink" d="M650 618 L690 658 M690 618 L650 658" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/>
  <g id="air">{"".join(f'<circle cx="{x}" cy="{y}" r="11" fill="#FBF9F4" stroke="#7F92D6" stroke-width="3"/>' for x, y in ((440, 486), (400, 500), (366, 536)))}</g>
  {lab("l-z", 910, 560, ["only the anterior wall:", "the LAD territory"], (660, 700), "bad")}
  {lab("l-k", 910, 360, ["the LIMA: a kink, a twist,", "or a poor anastomosis"], (670, 640), "bad")}
  {lab("l-a", 220, 160, ["air usually goes", "to the right", "coronary, and clears"], (420, 490), "", anchor="end")}
""")

save(10, "A new wall motion defect", "10", [
 Q("The question. After valve replacement and three grafts, with the LIMA to the LAD, pressor needs rise. Echo shows air in the aorta and new anterior hypokinesis only. What is the best next step?", "New **anterior hypokinesis** after LIMA-LAD?"),
 A("The answer is {reveal}C. {state}Revise the mammary artery anastomosis.", ["LV vent and de-air", "Vein graft beyond the IMA", "Revise the IMA anastomosis", "IV calcium channel blocker"], 2, "**C**."),
 DIV,
 D("Read the territory",
   "{g}The left internal mammary artery was sewn to the LAD. {z}Now only the anterior wall, the LAD territory, has stopped moving. {k}That points to a technical fault in the mammary graft: a kink, a twist, or a poor anastomosis. It must be revised. {a}Air in the aorta mostly enters the right coronary, and clears with pressure and time.",
   svg,
   [show("#gr", "g", dur=0.8, note="LIMA to LAD."),
    show("#zone", "z", dur=0.6), pulse("#zone", at=0.6, times=2, scale=1.02, note="Only the LAD territory."), show("#l-z", at=0.8),
    show("#kink", "k", pop=True, note="A technical fault in the graft."), show("#l-k", at=0.4),
    show("#air", "a", dur=0.6), hide("#air", at=2.0, dur=0.8), show("#l-a", at=0.4)],
   hidden=["#gr", "#zone", "#kink", "#air", "#l-z", "#l-k", "#l-a"]),
 WN("{a}Air does not explain an isolated anterior defect with rising pressor needs. {b}A vein graft beyond the mammary leaves the faulty anastomosis in place. {d}And a calcium blocker treats spasm, which is less likely here.",
    [W("a", "De-air", "Air goes to the **RCA**."), W("b", "Vein graft beyond", "Fault **left in place**."), W("d", "Calcium blocker", "Spasm **less likely**.")]),
 R("Take home. {a}New anterior wall defect after LIMA to LAD: the graft has failed until proven otherwise. {answer}C.",
   [("a", "Anterior defect: **revise the LIMA**")],
   "C"),
])
