from sb import *
from atlas import *
from parts import badge

PA = ("M566 326 C480 290 300 310 152 332", "M566 326 C680 300 800 312 872 338")
fr = tube("M474 352 C510 346 540 338 566 326", 46, "ven", "mpa", cap="round") + tube(PA[0], 42, "ven", "rpa", cap="round") + tube(PA[1], 42, "ven", "lpa", cap="round")
svg = SVG("-110 30 1520 900", ext("truncus", front=fr) + f"""
  <g id="cnd">{tube("M520 600 C470 520 460 420 520 340", 40, "graft", cap="round")}</g>
  <path id="fp" d="M440 250 C470 300 500 330 566 326 C680 300 800 312 872 338" fill="none" stroke="none"/>
  {lab("l-t", -90, 130, ["one trunk over a VSD:", "aorta, pulmonary", "arteries, coronaries"], (440, 230), "", frm=(200, 150))}
  {badge("b-f", 880, 640, "torrential lung flow: heart failure", "#C0392B")}
  {badge("b-c", 880, 710, "mixing: mild cyanosis", "#8E6FB0")}
  {lab("l-r", 860, 120, ["repair: close the VSD,", "detach the pulmonary", "arteries, join them to", "the RV with a conduit"], (520, 470), "good")}
""")

save(36, "Truncus arteriosus", "36", [
 Q("The question. Which statements about truncus arteriosus are true?", "**Truncus arteriosus**: which are true?"),
 A("The answers are {reveal}B, C and D. {state}Most infants are cyanosed, most are in heart failure, and repair needs a right ventricle to pulmonary artery conduit.",
   ["Most survive unoperated to late childhood", "Most present with cyanosis", "Most present with heart failure", "Repair needs an RV-to-PA conduit"], [1, 2, 3],
   "**B, C, D**."),
 DIV,
 D("One trunk for all",
   "{t}A single trunk rises over a ventricular septal defect, and gives off the aorta, the pulmonary arteries, and the coronaries. {f}As the lung resistance falls, lung flow becomes torrential, and most infants are in heart failure within weeks. {c}The blood mixes in the trunk, so most are mildly cyanosed. {r}Repair closes the defect, detaches the pulmonary arteries, and joins them to the right ventricle with a conduit.",
   svg,
   [show("#l-t", "t", at=0.2), pulse("#ao", at=0.3, times=2, scale=1.02, note="A single arterial trunk."),
    flow("#fp", "f", count=8, dur=1.8, color="#8E6FB0", r=8, note="Torrential pulmonary flow: heart failure."), show("#b-f", at=0.4, pop=True),
    show("#b-c", "c", pop=True, note="Mixing in the trunk: mild cyanosis."),
    show("#cnd", "r", dur=0.8, note="Repair: VSD closure and an RV-to-PA conduit."), show("#l-r", at=0.6)],
   hidden=["#cnd", "#l-t", "#b-f", "#b-c", "#l-r"]),
 WN("{a}Most infants die in the first year without an operation; they do not survive to late childhood.",
    [W("a", "Survive unoperated", "Most die in the **first year**.")]),
 R("Take home. {a}One trunk floods the lungs and mixes the blood. {answer}Failure, cyanosis, and a conduit to repair.",
   [("a", "Failure, cyanosis, **RV–PA conduit**")],
   "B, C, D"),
])
