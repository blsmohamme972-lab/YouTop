from sb import *
from atlas import *
from parts import badge

RVD = "M236 520 C206 650 290 812 446 880 C484 890 492 846 480 792 C462 700 456 610 458 530 C462 478 474 432 492 404 L446 398 C420 440 372 474 322 500 Z"
svg = SVG("-190 40 1120 920", heart("repaired") + f"""
  <path id="pr" d="M560 230 C530 260 480 320 452 400 C430 470 410 560 370 680" fill="none" stroke="none"/>
  <g id="pv"><path d="M424 372 L452 398 M488 368 L462 396" stroke="#8C7A46" stroke-width="10" stroke-linecap="round"/><path d="M424 372 L452 398 M488 368 L462 396" stroke="#F1E6CB" stroke-width="5" stroke-linecap="round"/></g>
  {badge("b-t", -170, 720, "new pulmonary valve", "#2F7D5B")}
  {lab("l-r", -170, 130, ["Repair: VSD patch,", "outflow opened", "with a patch"], (450, 400), "good", frm=(60, 230))}
  {lab("l-l", -170, 130, ["No pulmonary valve", "is left: it leaks"], cls="bad")}
  {lab("l-d", -170, 130, ["After 10-20 years:", "the right ventricle", "dilates; symptoms"], cls="bad")}
  {lab("l-t", -170, 800, ["homograft, or", "a catheter valve"], cls="s", lh=30)}
""")

save(74, "Tetralogy of Fallot", "74", [
 Q("The question. What is the most common reason for patients whose tetralogy of Fallot was repaired in childhood to return with symptoms as adults?",
   "Fallot repaired in childhood: the **commonest reason** to return as an adult?"),
 A("The correct answer is {reveal}D. {state}Pulmonary valve regurgitation.",
   ["Recurrent VSD", "Pulmonary artery stenosis", "Pulmonary valve stenosis", "Pulmonary valve regurgitation", "Aortic regurgitation"], 3,
   "Years later: **pulmonary regurgitation**."),
 DIV,
 D("The valve that was given up",
   "{r}At repair, the septal defect is closed, and the narrow outflow is opened, often with a patch across the valve ring. {l}That leaves no working pulmonary valve, so blood leaks back into the right ventricle with every beat. {d}It is tolerated for years. After a decade or two the right ventricle dilates, and symptoms come. {t}The treatment is a new pulmonary valve: a homograft, or one placed by catheter.",
   svg,
   [pulse("#vpatch, #opatch", "r", times=2, scale=1.03, note="Total repair: VSD closure and relief of RVOT obstruction (transannular patch)."), show("#l-r", at=0.3),
    flow("#pr", "l", until="t", count=5, dur=1.8, color="#1F2A6B", r=12, note="Free pulmonary regurgitation."), hide("#l-r", dur=0.2), show("#l-l", at=0.3),
    to("#rv", "d", attr={"d": RVD}, dur=2.0, note="RV dilatation and dysfunction after 10-20 years."), hide("#l-l", dur=0.2), show("#l-d", at=0.3),
    show("#pv", "t", pop=True, note="Pulmonary valve replacement: homograft or percutaneous valve."), show("#b-t", at=0.4, pop=True), show("#l-t", at=0.6)],
   hidden=["#pv", "#b-t", "#l-r", "#l-l", "#l-d", "#l-t"]),
 WN("Why not the others? {a}A residual septal defect, {c}or residual stenosis, are dealt with early, because these patients tolerate them badly. {e}Aortic regurgitation is far less common.",
    [W("a", "A · recurrent VSD", "repaired **early**"), W("c", "B, C · stenosis", "relieved **early**"), W("e", "E · aortic regurgitation", "far **less common**")]),
 R("Take home. {a}Relief of the outflow leaves a leaking valve. {answer}Pulmonary valve regurgitation brings them back.",
   [("a", "Late after Fallot: **PR**, then PVR")],
   "D · **Pulmonary regurgitation**"),
])
