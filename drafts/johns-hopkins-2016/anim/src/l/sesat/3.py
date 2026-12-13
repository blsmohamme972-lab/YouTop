from sb import *
from atlas import *

RITA = "M300 60 C380 200 560 380 640 600"
LITA = "M760 60 C840 220 860 420 800 620"
RAD = "M470 330 C360 420 300 640 360 830 C400 880 470 890 520 880"
svg = SVG("60 30 1440 900", ext() + artery("M790 520 C820 600 822 700 790 780", 9, "art", "om") + artery("M400 860 C460 880 540 884 600 872", 9, "art", "pda") + f"""
  <g id="g-r">{tube(RITA, 12, "art", cap="round")}</g>
  <g id="g-l">{tube(LITA, 12, "art", cap="round")}</g>
  <g id="g-x">{tube(RAD, 12, "mus", cap="round")}</g>
  <circle id="occ" cx="340" cy="640" r="20" fill="#2C2F34"/>
  {lab("l-r", 960, 160, ["right ITA, in situ,", "to the LAD (90%)"], (560, 420), "good")}
  {lab("l-l", 960, 360, ["left ITA, in situ, to the", "marginal (60%): copes", "with competing flow"], (830, 300), "good")}
  {lab("l-x", 960, 660, ["free radial to the PDA:", "the occluded right system,", "no competing flow"], (420, 870), "good")}
""")

save(3, "Which graft goes where", "3", [
 Q("The question. A fifty-six-year-old needs all-arterial grafting with both internal thoracic arteries and a radial: the LAD is ninety percent narrowed, the obtuse marginal sixty percent, and the right coronary is occluded. What is the best configuration?", "All-arterial **CABG**: best layout?"),
 A("The answer is {reveal}D. {state}Right ITA in situ to the LAD, left ITA in situ to the marginal, and the free radial to the posterior descending.",
   ["LITA-LAD, radial Y to OM, RITA to PDA", "LITA-LAD, free radial to OM, free RITA to PDA", "LITA-LAD, free radial to OM, in situ RITA to PDA", "RITA-LAD, LITA-OM, free radial to PDA"], 3, "**D**."),
 DIV,
 D("Match the graft to the blockage",
   "{x}The radial artery suffers most from competing flow and spasm, so it goes where native flow is least: the totally occluded right coronary system, to the posterior descending. {l}The sixty percent marginal still has native flow that competes with a graft. An in situ thoracic artery copes with this far better, so the left one goes there. {r}And the right thoracic artery reaches across the front to the LAD.",
   svg,
   [show("#occ", "x", pop=True), show("#g-x", at=0.4, dur=1.0, note="Radial to the occluded system."), show("#l-x", at=0.8),
    show("#g-l", "l", dur=1.0, note="Left ITA to the marginal."), show("#l-l", at=0.8),
    show("#g-r", "r", dur=1.0, note="Right ITA to the LAD."), show("#l-r", at=0.8)],
   hidden=["#occ", "#g-r", "#g-l", "#g-x", "#l-r", "#l-l", "#l-x"]),
 WN("{c}Putting the radial on a sixty percent marginal invites competitive flow, a string sign, and graft failure. That is the flaw in options A, B and C.",
    [W("c", "Radial to the 60% marginal", "Competing flow: **string sign**.")]),
 R("Take home. {a}The radial goes to the tightest target, the in situ arteries to the moderate ones. {answer}D.",
   [("a", "**Radial** to the occluded vessel")],
   "D"),
])
