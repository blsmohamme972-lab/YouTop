from sb import *
from atlas import *
from cabgk import *
from propk import *

vx, vy, _ = at(graft_d("ao-rca"), .5)
heart = SVG("0 0 1000 950", heart_front() + graft("ao-rca") + graft("ao-om") + graft("lima") + flowp("f-coll", rev(GHOST["pda"]))
            + lab("l-g", 826, 880, ["patent", "LIMA"], (752, 520)) + lab("l-v", 30, 890, ["vein grafts", "occluded"], (round(vx), round(vy))))
risk = SVG("0 40 1000 760", bars("b", 110, 170, 560, [("Muscle a redo could rescue", 10, "good", "little"), ("Risk of a redo at 87", 92, "bad", "very high")], gap=150)
           + pill("p1", 300, 600, "cap", "ven", "neu") + txt(300, 700, "beta-blocker", ident="t1") + pill("p2", 700, 600, "tab", "gold") + txt(700, 700, "ACE inhibitor", ident="t2"))

save(34, "Heart failure after CABG", "34", [
 Q("The question. An eighty-seven-year-old, fifteen years after bypass surgery, has heart failure without angina. Ejection fraction twenty-five percent; the mammary graft is open and its collaterals fill the rest of the heart. The best next step?",
   "Age **87**, heart failure, **no angina**. EF **25%**, a failing right ventricle. **Patent LIMA** to the LAD; its collaterals fill the rest.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Optimal medical therapy with a beta-blocker and an ACE inhibitor.",
   ["Cardiac MRI", "Optimal medical therapy: beta-blocker and ACE inhibitor", "Redo CABG with a mitral annuloplasty ring", "Redo CABG with a permanent left ventricular lead"], 1,
   "**Optimal medical therapy**: a beta-blocker and an ACE inhibitor."),
 DIV,
 D("Nothing left to rescue",
   "{g}The mammary graft is open and feeds the left anterior descending. {c}Through collaterals it fills the right coronary territory too. {n}No large area of living, starved muscle is left for a new graft to rescue.",
   heart,
   [to("#g-ao-rca, #g-ao-om, #g-ao-rca-a, #g-ao-om-a, #g-ao-rca-p, #g-ao-om-p", opacity=.3, dur=.01), flow("#f-g-lima", "g", color="#D9584A", r=7), flow("#f-g-lima-on", at=.4, color="#D9584A", r=6), show("#l-g, #l-v", at=.3, stagger=.3),
    flow("#f-coll", "c", color="#D9584A", r=5, count=5, dur=2.2, note="Collaterals from the LAD fill the rest."),
    note("No living, starved muscle left to rescue.", "n")]),
 D("Risk against gain",
   "{r}A redo sternotomy with mitral surgery, at eighty-seven, with a weak right ventricle, carries a very high risk. {m}Medical therapy improves both symptoms and survival.",
   risk,
   [*grow("b", 1, "r"), *grow("b", 0, at=.9), show("#p1, #t1, #p2, #t2", "m", pop=True, stagger=.2, note="Medicines improve symptoms and survival.")]),
 WN("{a}An MRI or {c}a new lead would not change the plan. {b}A redo with mitral surgery risks far more than it can give.",
    [W("a", 0, "Would **not change** the plan."), W("b", 2, "Very high risk, **little to gain**."), W("c", 3, "Would **not change** the plan.")]),
 R("Take home. {a}No angina and an open mammary graft: little to revascularise. {b}Very old and frail: treat the failure with medicines. {answer}Optimal medical therapy.",
   [("a", "No angina, patent LIMA: **little to revascularise**"), ("b", "Old and frail: **medicines**, not a redo")],
   "**Optimal medical therapy**"),
])
