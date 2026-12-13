from sb import *
from atlas import *
from parts import badge

PA = ("M566 326 C480 290 300 310 152 332", "M566 326 C680 300 800 312 872 338")
fr = tube("M474 352 C510 346 540 338 566 326", 46, "ven", "mpa", cap="round") + tube(PA[0], 42, "ven", "rpa", cap="round") + tube(PA[1], 42, "ven", "lpa", cap="round")
svg = SVG("-110 30 1520 900", ext("truncus", front=fr) + f"""
  <g id="cnd">{tube("M520 600 C470 520 460 420 520 340", 40, "graft", cap="round")}</g>
  <path id="fp" d="M440 250 C470 300 500 330 566 326 C680 300 800 312 872 338" fill="none" stroke="none"/>
  {lab("l-t", 900, 120, ["one trunk over a VSD:", "aorta and pulmonary", "arteries from it"], (440, 230), "")}
  {badge("b-s", 900, 380, "untreated: ~20% live a year", "#C0392B")}
  {lab("l-r", 900, 520, ["repair: close the VSD to", "the trunk; join the RV", "to the pulmonary arteries", "with a conduit"], (520, 470), "good")}
""")

save(122, "Truncus arteriosus", "122", [
 Q("The question. A neonate in failure has a single truncal vessel giving off the pulmonary arteries, a VSD and truncal valve stenosis. Which statements are true?", "**Truncus arteriosus**: which are true?"),
 A("The answers are {reveal}A and D. {state}Only about twenty percent survive a year untreated, and repair needs an extracardiac conduit.",
   ["Only ~20% one-year survival", "Truncal valve usually bicuspid", "PA location prevents Eisenmenger", "Repair needs an extracardiac conduit", "Repair at 6 to 12 months"], [0, 3], "**A** and **D**."),
 DIV,
 D("One trunk, then a conduit",
   "{t}In truncus arteriosus, a single great artery leaves the heart over a ventricular septal defect, and gives rise to the aorta and the pulmonary arteries. {f}The lungs are flooded; untreated, only about one in five survive the first year. {r}Repair closes the defect to the trunk, and joins the right ventricle to the pulmonary arteries with an extracardiac conduit.",
   svg,
   [pulse("#ao", "t", times=2, scale=1.02, note="A single truncal vessel."), show("#l-t", at=0.4),
    flow("#fp", "f", count=7, dur=1.8, color="#8E6FB0", r=9, note="Torrential lung flow."), show("#b-s", at=0.8, pop=True),
    show("#cnd", "r", dur=1.0, note="RV to PA conduit."), show("#l-r", at=0.8)],
   hidden=["#cnd", "#l-t", "#b-s", "#l-r"]),
 WN("{b}The truncal valve is most often tricuspid. {c}Unrestricted lung flow causes early pulmonary vascular disease. {e}Repair is done in the newborn period, not at six to twelve months.",
    [W("b", "Bicuspid valve", "Usually **tricuspid**."), W("c", "No Eisenmenger", "**Early** vascular disease."), W("e", "6 to 12 months", "**Neonatal** repair.")]),
 R("Take home. {a}A deadly first year, and a conduit to fix it. {answer}A and D.",
   [("a", "Truncus: repair **early**, with a **conduit**")],
   "A, D"),
])
