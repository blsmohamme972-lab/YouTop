from sb import *
from atlas import *

GCV = "M652 880 C700 724 694 584 672 500 C700 474 740 462 772 470"
CS = "M772 470 C770 560 600 620 450 620 C400 616 362 592 338 562"
svg = SVG("-190 30 1240 940", ext() + f"""
  <path id="grv" d="M648 492 C672 582 676 722 628 872" fill="none" stroke="#F2D97E" stroke-width="44" stroke-linecap="round" opacity=".55"/>
  {artery(GCV, 10, "ven", "gcv")}
  <path id="cs" d="{CS}" fill="none" stroke="#3F4D94" stroke-width="12" stroke-dasharray="14 10" stroke-linecap="round"/>
  {artery("M352 712 C332 682 324 642 330 602", 7, "ven", "scv")}
  <path id="vf" d="{GCV} L{CS[1:]}" fill="none" stroke="none"/>
  {lab("l-g", 780, 160, ["anterior", "interventricular", "groove"], (668, 640), "hl", frm=(776, 240))}
  {lab("l-v", 780, 160, ["its vein becomes the", "great cardiac vein"], (690, 520), "good", frm=(776, 170))}
  {lab("l-c", -170, 130, ["behind: the", "coronary sinus,", "into the right atrium"], (338, 562), "", frm=(60, 230))}
  {lab("l-s", -170, 760, ["small cardiac vein:", "with the right coronary"], (334, 660), "s", frm=(80, 760), lh=30)}
""")

save(59, "Coronary veins", "59", [
 Q("The question. Which vessel drains the anterior interventricular groove?",
   "Which vessel drains the **anterior interventricular groove**?"),
 A("The correct answer is {reveal}A. {state}The great cardiac vein.",
   ["Great cardiac vein", "Coronary sinus", "Middle cardiac veins", "Small cardiac vein", "Right marginal vein"], 0,
   "The front groove drains to the **great cardiac vein**."),
 DIV,
 D("Up the groove and round the back",
   "{g}The anterior interventricular groove holds the L A D and its vein. {v}The vein runs up the groove and, at the base, turns into the left atrioventricular groove as the great cardiac vein. {c}It goes round the back of the heart, becomes the coronary sinus, and empties into the right atrium. {s}The small cardiac vein runs with the right coronary artery; the middle cardiac vein, in the posterior groove.",
   svg,
   [show("#grv", "g", opacity=0.55, dur=0.8, note="Anterior interventricular groove: LAD and anterior interventricular vein."), show("#l-g", at=0.3),
    drw("#gcv path", "v", dur=1.6, note="The anterior interventricular vein becomes the great cardiac vein."), hide("#l-g", dur=0.2), show("#l-v", at=0.6),
    show("#cs", "c", dur=0.8, note="Great cardiac vein → coronary sinus (posterior AV groove) → right atrium."), flow("#vf", at=0.4, count=5, dur=3.0, color="#3F4D94", r=8), show("#l-c", at=0.6),
    drw("#scv path", "s", dur=1.0, note="Small cardiac vein: with the RCA; middle cardiac vein: posterior groove."), show("#l-s", at=0.4)],
   hidden=["#grv", "#cs", "#l-g", "#l-v", "#l-c", "#l-s"]),
 WN("Why not the others? {b}The coronary sinus is where they end, at the back. {c}The middle cardiac vein drains the posterior groove. {d}And the small cardiac vein drains the right ventricle.",
    [W("b", "B · coronary sinus", "the **end**, posteriorly"), W("c", "C · middle cardiac", "the **posterior** groove"), W("d", "D, E · small, right marginal", "the **right** ventricle")]),
 R("Take home. {a}Front groove, great vein, coronary sinus. {answer}The great cardiac vein drains the anterior interventricular groove.",
   [("a", "LAD's companion: the **great cardiac vein**")],
   "A · **Great cardiac vein**"),
])
