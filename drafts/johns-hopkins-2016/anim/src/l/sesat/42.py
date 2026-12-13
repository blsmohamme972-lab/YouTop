from sb import *
from atlas import *
from parts import plaque

# a first test of the 2026-12-13 player (camera, beat, spotlight, flows, marks that move on a picture); to be made again with cabgk's heart
RIMA = "M250 96 C236 250 300 380 470 430 C560 456 640 500 690 566"        # right mammary, in situ, across to a high marginal (drawn over ext())
RAD = "M470 300 C380 330 300 420 290 560 C286 650 310 720 356 742"          # left radial artery: aorta to the posterior descending artery
LIMA2 = "M720 100 C790 290 740 480 660 600"
svg = SVG("60 20 900 940", ext("normal") + f"""
  <g id="om">{artery("M700 470 C740 520 760 600 748 690", 8, "art")}</g>
  {plaque("s-lad", 654, 540, 11)}{plaque("s-om", 716, 500, 9)}{plaque("s-rca", 344, 566, 12)}
  <g id="g-lima">{artery(LIMA2, 10, "art")}</g><path id="f-lima" d="{LIMA2}" fill="none"/>
  <g id="g-rima">{artery(RIMA, 10, "art")}</g><path id="f-rima" d="{RIMA}" fill="none"/>
  <g id="g-rad">{artery(RAD, 10, "gold")}</g><path id="f-rad" d="{RAD}" fill="none"/>
  {lab("l-lad", 800, 640, ["LAD 90%:", "left mammary"], (668, 596), "", size="big")}
  {lab("l-om", 800, 420, ["marginal 60%:", "right mammary"], (716, 500), "", size="big")}
  {lab("l-rca", 70, 820, ["right coronary occluded:", "radial artery"], (344, 700), "", size="big")}
""")

save(42, "All-arterial grafting: which artery where", "42", [
 Q("The question. Ninety percent left anterior descending, sixty percent circumflex, an occluded right coronary. Besides the left mammary to the left anterior descending, which grafts?",
   "LAD **90%**, circumflex **60%**, right coronary **occluded**.", ask="Besides LIMA to LAD, which grafts?"),
 A("The answer is {reveal}C. {state}The right mammary artery goes to the obtuse marginal, and the left radial artery to the posterior descending artery.",
   ["Left radial to OM, right IMA to PDA", "Right IMA to OM, vein graft to PDA", "Right IMA to OM, left radial to PDA", "Vein graft to OM, right IMA to PDA"], 2,
   "**Right mammary** to the marginal, **left radial** to the posterior descending."),
 DIV,
 D("Match the graft to the stenosis",
   "{h}Three diseased arteries. {l}The left mammary goes to the left anterior descending. {m}The marginal is only sixty percent narrowed, so native flow competes with a graft: an in situ right mammary tolerates that. {r}The right coronary is occluded: nothing competes, so the radial artery goes there.",
   svg,
   [beat("#vent", "h", until="l", bpm=72), show("#s-lad, #s-om, #s-rca", "h", pop=True, stagger=.25),
    drw("#g-lima path", "l", dur=1.0), flow("#f-lima", "l", at=1.0, until="m", color="#D9584A", r=8), show("#l-lad", at=.6),
    cam("#s-om", "m", pad=170), drw("#g-rima path", "m", at=.6, dur=1.3), flow("#f-rima", at=1.9, color="#D9584A", r=8, until="r"), show("#l-om", at=1.2, note="A moderate stenosis: an in situ mammary copes."),
    cam(cue="r"), spot("#s-rca, #g-rad", "r", at=.4, pad=30), drw("#g-rad path", at=1.4, dur=1.3), flow("#f-rad", at=2.7, color="#C3952E", r=8), show("#l-rca", at=1.6, note="An occlusion: nothing competes with the radial."), spot(at=4.2)],
   hidden=["#s-lad", "#s-om", "#s-rca", "#l-lad", "#l-om", "#l-rca"]),
 F("Arterial conduits, as a surgeon draws them",
   "{a}A mammary artery stays attached to its subclavian artery. {b}Blood runs down it past the block. {c}A radial artery is a free graft, and needs a tightly narrowed target.",
   "lib:images/kirklin-5e/fig-9.23.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 9.23",
   [M("trace", "a", pts=[[.71, .18], [.73, .30], [.77, .40], [.82, .50], [.80, .62], [.79, .74]], label="left mammary, in situ", side="left"),
    M("flow", "b", pts=[[.15, .2], [.16, .35], [.18, .5], [.21, .65], [.24, .77], [.3, .84], [.45, .87], [.59, .86]], tone="bad", label="flow down the graft"),
    M("area", "c", pts=[[.80, .52], [.88, .56], [.87, .66], [.80, .68]], tone="sky", label="radial artery: a free graft", side="left")]),
 WN("{a}A radial on a moderate lesion fails. {b}Veins are kept in reserve: {c}arteries last longer.",
    [W("a", 0, "A radial on a **moderate** lesion fails."), W("b", 1, "Veins **occlude** sooner."), W("c", 3, "The same: a **vein** where an artery fits.")]),
 R("Take home. {a}Mammary arteries tolerate competitive flow. {b}The radial wants a tight or occluded target. {answer}Right mammary to the marginal, radial to the posterior descending.",
   [("a", "Mammary: copes with **competitive flow**"), ("b", "Radial: only **tight** or **occluded** targets")],
   "Right IMA to OM, left radial to PDA"),
])
