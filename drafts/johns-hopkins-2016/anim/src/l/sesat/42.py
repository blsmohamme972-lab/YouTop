from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 950", heart_front() + stenosis("lad", .2, "tight") + stenosis("cx", .3, "moderate") + stenosis("rca", .5, "occluded") + beyond("rca", .5)
            + graft("lima") + graft("rima-om") + graft("ao-pda", "art")
            + lab("l-lad", 770, 500, "90%", (685, 520)) + lab("l-cx", 836, 386, "60%", (729, 444)) + lab("l-rca", 60, 560, "occluded", (291, 589)))

save(42, "All-arterial grafting", "42", [
 Q("The question. Ninety percent left anterior descending, sixty percent circumflex, an occluded right coronary. Besides the left mammary to the left anterior descending, which grafts?",
   "LAD **90%**, circumflex **60%**, right coronary **occluded**.", ask="Besides LIMA to LAD, which grafts?"),
 A("The answer is {reveal}C. {state}The right mammary artery goes to the obtuse marginal, and the left radial artery to the posterior descending artery.",
   ["Left radial to OM, right IMA to PDA", "Right IMA to OM, vein graft to PDA", "Right IMA to OM, left radial to PDA", "Vein graft to OM, right IMA to PDA"], 2,
   "**Right mammary** to the marginal, **left radial** to the posterior descending."),
 DIV,
 D("Match the graft to the stenosis",
   "{h}Three diseased arteries. {l}The left mammary goes to the left anterior descending. {m}The circumflex is only sixty percent narrowed, so its own flow competes with a graft: an in situ right mammary tolerates that. {r}The right coronary is occluded: nothing competes, so the radial artery goes there.",
   heart,
   [to("#laa", opacity=.25, dur=.01), show("#st-lad, #st-cx, #st-rca, #by-rca, #l-lad, #l-cx, #l-rca", "h", pop=True, stagger=.12),
    *sew("lima", "l", until="m"),
    cam("#st-cx", "m", pad=190), flow("#f-g-rima-om-nat", at=.5, color="#8C2B21", r=6, count=4, until="r"), *sew("rima-om", at=1.6, until="r"), note("A moderate stenosis: an in situ mammary copes.", "m"),
    cam(cue="r"), *sew("ao-pda", at=.9), hide("#by-rca", at=2.2), note("An occlusion: nothing competes with the radial.", "r")]),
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
