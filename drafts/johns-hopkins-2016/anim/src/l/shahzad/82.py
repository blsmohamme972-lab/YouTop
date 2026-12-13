from sb import *
from atlas import *
from parts import badge

RVD = "M236 520 C206 650 290 812 446 880 C484 890 492 846 480 792 C462 700 456 610 458 530 C462 478 474 432 492 404 L446 398 C420 440 372 474 322 500 Z"
WEAK = dict(scale=1.015, svgOrigin="380 640", dur=0.5, yoyo=True, ease="sine.inOut")
svg = SVG("-190 40 1120 940", heart("repaired") + f"""
  <g id="obs"><path d="M430 420 C450 400 470 396 492 404" fill="none" stroke="#E8472A" stroke-width="16" stroke-linecap="round"/></g>
  {lab("l-o", -170, 130, ["Residual outflow", "obstruction:", "pulmonary or", "infundibular stenosis"], (460, 404), "bad", frm=(80, 250))}
  {lab("l-d", -170, 130, ["The right ventricle", "dilates and beats", "weakly"], cls="bad")}
  {lab("l-p", -170, 860, ["right-sided filling pressures are high"], cls="s", lh=30)}
""")

save(82, "Tetralogy of Fallot", "82", [
 Q("The question. What is the most common cause of low cardiac output after repair of tetralogy of Fallot?",
   "The commonest cause of **low output** after **Fallot repair**?"),
 A("The correct answer is {reveal}C. {state}Right ventricular dysfunction.",
   ["Left ventricular dysfunction", "Ventricular septal defect", "Right ventricular dysfunction", "Mitral regurgitation", "Coronary artery injury"], 2,
   "A dilated, weak **right ventricle**."),
 DIV,
 P("Low output after repair",
   "{a}Some children have poor perfusion after the repair: low blood pressure, acidosis, and a falling urine output. {b}The right-sided filling pressures are usually raised.",
   [I("a", "Poor perfusion, hypotension, **acidosis**, low urine", tone="bad", icon="alert"), I("b", "**High right-sided** filling pressures")]),
 D("The right ventricle is struggling",
   "{o}The commonest reason is a residual obstruction of the right ventricular outflow: pulmonary stenosis, or infundibular obstruction. {d}The right ventricle dilates and contracts poorly. An echo may show a residual septal defect, but generally the problem is the right ventricle. {p}Some need ventilation and pressor support for three or four days.",
   svg,
   [show("#obs", "o", pop=True, note="Residual RVOT obstruction: pulmonary stenosis or infundibular obstruction."), pulse("#obs", at=0.5, times=2), show("#l-o", at=0.3),
    to("#rv", "d", attr={"d": RVD}, dur=2.0, note="Dilated, hypocontractile right ventricle."), to("#rv", at=2.0, **WEAK, repeat=5), hide("#l-o", dur=0.2), show("#l-d", at=0.3),
    show("#l-p", "p", note="Ventilatory and pressor support for 3-4 days.")],
   hidden=["#obs", "#l-o", "#l-d", "#l-p"]),
 R("Take home. {a}Low output after Fallot repair is a right-sided problem. {answer}Right ventricular dysfunction is the commonest cause.",
   [("a", "Look for **residual RVOT obstruction**")],
   "C · **Right ventricular dysfunction**"),
])
