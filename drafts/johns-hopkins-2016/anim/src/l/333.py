from sb import *
from atlas import *

svg = SVG("-110 40 1030 950", f"""
  {DEFS}{heart("paivs")}
  <path id="fd" fill="none" stroke="none" d="M742 390 C750 300 724 214 664 186 L652 250 L800 244"/><path id="fd2" fill="none" stroke="none" d="M742 390 C750 300 724 214 664 186 L650 252 L560 268 L190 264"/>
  <g id="l-v"><path class="lead" d="M452 404 L60 404"/><circle class="dot" cx="60" cy="404" r="5"/><text class="s" x="48" y="398" text-anchor="end">valve: a</text><text class="s" x="48" y="430" text-anchor="end">sealed plate</text></g>
  <g id="l-r"><path class="lead" d="M330 640 L60 640"/><circle class="dot" cx="60" cy="640" r="5"/><text class="s" x="48" y="634" text-anchor="end">small right</text><text class="s" x="48" y="666" text-anchor="end">ventricle</text></g>
  <g id="l-d"><path class="lead" d="M662 222 L860 110"/><circle class="dot" cx="860" cy="110" r="5"/><text class="s" x="790" y="84">ductus</text></g>
  <g id="l-x"><text class="bad big" x="-96" y="860">Ductus closes:</text><text class="bad big" x="-96" y="908">no blood to the lungs</text></g>
""")

save(333, "Pulmonary atresia with intact septum", "70.3", [
 Q("The question. Which is correct regarding pulmonary atresia with intact ventricular septum?",
   "Which is correct regarding **pulmonary atresia with intact ventricular septum**?"),
 A("The correct answer is {reveal}B. {state}Untreated patients have a mortality approaching eighty five percent at six months.",
   ["Surgical approach is primarily based on the degree of RV hypertrophy", "Untreated patients have a mortality approaching 85 percent at 6 months",
    "RV-coronary fistulas: commoner with a severely enlarged RV and an incompetent TV", "Pulmonary blood flow is almost entirely dependent on an ASD", "Ebstein's malformation is not seen in PA-IVS"], 1,
   "Untreated: mortality approaches **85 percent at 6 months**."),
 DIV,
 D("A ventricle with no way out",
   "{a}The pulmonary valve is a sealed plate, and the septum is intact: the small right ventricle has no exit. {d}The lungs receive blood only through the ductus, from the aorta. {c}When the ductus closes, they receive none.",
   svg,
   [show("#l-v", "a", note="Atretic pulmonary valve, intact septum, a small hypertensive right ventricle."), pulse("#plate", at=0.4), show("#l-r", at=1.6),
    show("#l-d", "d", note="Pulmonary blood flow depends on the ductus."), flow("#fd", at=0.2, until="c", count=4, dur=2.0, color="#FBF9F4", r=8), flow("#fd2", at=0.5, until="c", count=4, dur=2.4, color="#FBF9F4", r=8),
    to("#pda", "c", opacity=0.15, dur=1.4, note="The ductus closes: the infant dies unless treated."), to("#pa .body, #rpa .body, #lpa .body", at=0.6, stroke="#B9B2A4", dur=1.2), show("#l-x", at=0.8)],
   hidden=["#l-v", "#l-r", "#l-d", "#l-x"]),
 NUM("Left untreated", "{n}Without prostaglandin and an intervention, about eighty five in a hundred are dead by six months.", "n", 85, unit="%",
     caption="mortality at 6 months, untreated", sub="prostaglandin keeps the ductus open until an intervention"),
 WN("{a}The plan rests on the size of the right ventricle and tricuspid valve, and on the coronaries, not on hypertrophy. {c}Fistulas go with a small, hypertensive ventricle and a competent tricuspid valve. {d}The lungs depend on the ductus, not on an atrial defect. {e}And an Ebstein like valve can occur.",
    [W("a", 0, "Plan: **RV and tricuspid size, coronaries**"), W("c", 2, "Fistulas: **small** RV, **competent** tricuspid"), W("d", 3, "Lungs depend on the **ductus**"), W("e", 4, "An Ebstein-like valve **can** occur")]),
 R("Take home. {a}The ductus is the only road to the lungs. {answer}Untreated, mortality approaches eighty five percent at six months.",
   [("a", "No exit from the RV: **ductus-dependent** lungs")],
   "B · **85 percent mortality at 6 months, untreated**"),
])
