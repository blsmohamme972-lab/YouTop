from sb import *
from atlas import *

V = ["M236 640 C262 640 282 650 310 660", "M250 740 C280 740 310 752 340 770", "M262 330 C282 350 300 360 330 372", "M232 450 C262 452 282 462 312 472",
     "M470 560 C440 570 420 580 400 600", "M812 620 C790 622 770 630 744 644", "M780 260 C770 280 752 290 730 300"]
vs = "".join(f'<path id="tv{i}" d="{d}" fill="none" stroke="#3F4D94" stroke-width="6" stroke-linecap="round" stroke-dasharray="2 10"/>' for i, d in enumerate(V))
svg = SVG("-190 0 1120 980", heart() + vs + f"""
  <g id="cat"><path d="M300 0 L300 330 C300 420 320 500 380 560" fill="none" stroke="#F4F1EA" stroke-width="12" stroke-linecap="round"/><path d="M300 0 L300 330 C300 420 320 500 380 560" fill="none" stroke="#8F8A80" stroke-width="3" stroke-dasharray="6 6"/>
    <ellipse cx="384" cy="566" rx="22" ry="16" fill="#E9DDB8" stroke="#8C7A46" stroke-width="4"/></g>
  <g id="x"><path d="M360 600 L410 640 M410 600 L360 640" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/></g>
  {lab("l-c", -170, 120, ["A retrograde catheter", "sits in the coronary", "sinus, and blocks it"], (384, 566), "", frm=(60, 210))}
  {lab("l-t", -170, 120, ["Tiny Thebesian veins", "open straight into", "the chambers"], cls="hl")}
  {lab("l-r", -170, 860, ["mostly into the right side;", "about 5% leaves by lymphatics"], cls="s", lh=30)}
""")

save(79, "Retrograde cardioplegia", "79", [
 Q("The question. When a retrograde catheter is used for cardioplegia, how does the heart's venous blood mainly drain?",
   "With a **retrograde catheter** in place, venous drainage of the heart is mainly via"),
 A("The correct answer is {reveal}D. {state}The Thebesian veins.",
   ["Anterior cardiac vein", "Great cardinal vein", "Superior vena cava", "Thebesian veins", "Coronary sinus"], 3,
   "The **Thebesian veins** take over."),
 DIV,
 D("When the sinus is blocked",
   "{c}A retrograde cardioplegia catheter lies in the coronary sinus, and its balloon blocks it. {t}The heart's venous blood must then leave by other routes: mostly through the Thebesian veins, small veins that open straight from the muscle into the chambers. {r}They empty into all four chambers, but mostly on the right. About 5% leaves through the lymphatics.",
   svg,
   [show("#cat", "c", dur=0.8, note="Retrograde catheter in the coronary sinus: the sinus is occluded."), show("#x", at=0.8, pop=True), show("#l-c", at=0.3),
    show("#tv0, #tv1, #tv2, #tv3, #tv4, #tv5, #tv6", "t", stagger=0.2, note="Thebesian (venae cordis minimae) veins drain directly into the chambers."), hide("#l-c", dur=0.2), show("#l-t", at=0.3),
    flow("#tv0", at=0.4, count=3, dur=1.2, color="#1F2A6B", r=7), flow("#tv1", at=0.5, count=3, dur=1.2, color="#1F2A6B", r=7), flow("#tv2", at=0.6, count=3, dur=1.2, color="#1F2A6B", r=7), flow("#tv3", at=0.7, count=3, dur=1.2, color="#1F2A6B", r=7),
    pulse("#tv0, #tv1, #tv2, #tv3", "r", times=2, note="All four chambers, mostly the right; about 5% by lymphatics."), show("#l-r", at=0.3)],
   hidden=["#cat", "#x", "#tv0", "#tv1", "#tv2", "#tv3", "#tv4", "#tv5", "#tv6", "#l-c", "#l-t", "#l-r"]),
 WN("Why not the others? {a}The anterior cardiac veins, {e}and the coronary sinus itself, are the routes that are blocked or minor. {b}The cardinal veins belong to the embryo, {c}and the superior vena cava drains the head, not the heart.",
    [W("a", "A · anterior cardiac veins", "a **minor** route"), W("e", "E · coronary sinus", "**blocked** by the catheter"), W("b", "B · cardinal vein", "an **embryonic** vein"), W("c", "C · SVC", "does not drain the **heart muscle**")]),
 R("Take home. {a}Block the coronary sinus and the blood finds the smallest veins. {answer}Drainage is mainly by the Thebesian veins.",
   [("a", "Sinus occluded: **Thebesian veins**")],
   "D · **Thebesian veins**"),
])
