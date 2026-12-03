from sb import *

RV0 = "M110 520 C110 420 250 400 300 470 L300 650 C260 730 110 720 110 620 Z"
RV1 = "M40 520 C40 380 270 370 330 460 L330 680 C280 800 40 780 40 640 Z"
svg = SVG("0 0 900 860", f"""
  <rect class="panel" x="360" y="96" width="300" height="230" rx="20"/>
  <text class="mono" x="510" y="80" text-anchor="middle">RECIPIENT'S LUNG VESSELS</text>
  <path class="vein" style="stroke-width:44" d="M206 450 L206 210 L380 210"/>
  <path id="bed" class="vein" style="stroke-width:44" d="M380 210 L640 210"/>
  <path class="artery" style="stroke-width:44" d="M640 210 L790 210 L790 470"/>
  <path id="route" fill="none" stroke="none" d="M206 560 L206 210 L790 210 L790 470"/>
  <path id="rv" d="{RV0}" fill="#F8E6E0" stroke="#CF8274" stroke-width="18" stroke-linejoin="round"/>
  <rect class="wall" x="700" y="470" width="180" height="150" rx="40"/>
  <text class="s" x="790" y="556" text-anchor="middle">left atrium</text>
  <text id="l-rv" x="206" y="560" text-anchor="middle">Donor RV</text>
  <text id="l-rv2" class="s" x="206" y="790" text-anchor="middle">thin wall, never trained</text>
  <g id="n1"><text class="good" x="510" y="290" text-anchor="middle">Low resistance</text></g>
  <g id="n2"><text class="bad big" x="510" y="292" text-anchor="middle">PVR above 5</text></g>
  <g id="fail"><text class="bad big" x="600" y="760" text-anchor="middle">Acute right heart failure</text></g>
""")

save(246, "Heart transplantation", "50.1", [
 Q("The question. Which of the following is a contraindication to cardiac transplantation?",
   "Which of the following is a **contraindication** to cardiac transplantation?"),
 A("The correct answer is {reveal}A: a recipient pulmonary vascular resistance greater than 5 Wood units. {state}A new right ventricle cannot pump against fixed pulmonary hypertension.",
   ["Recipient PVR is greater than 5 Wood units", "Recipient had breast cancer 5 years ago", "Recipient was transfused 2 months ago",
    "Recipient had an LVAD placed 2 months ago", "Recipient has a creatinine of 2.0"], 0,
   "A fixed **PVR above 5 Wood units** is a contraindication to heart transplantation."),
 DIV,
 D("The new right ventricle meets old lungs",
   "{n}The donor right ventricle is thin, and has only ever pumped into low resistance. {h}Years of left heart failure narrow the recipient's lung vessels. {f}Against that resistance the new ventricle dilates and fails, within hours of the transplant.",
   svg,
   [flow("#route", "n", until="h", count=6, dur=1.6, color="#6F8FD0", r=11), show("#n1", note="Normal lungs: the thin right ventricle empties easily."),
    hide("#n1", "h", dur=0.3), to("#bed", strokeWidth=10, dur=1.4, note="Fixed pulmonary hypertension: the resistance does not fall with vasodilators."), show("#n2", at=0.9),
    flow("#route", at=0.4, count=2, dur=5, color="#6F8FD0", r=11),
    to("#rv", "f", attr={"d": RV1}, stroke="#E8472A", strokeWidth=9, dur=1.6, ease="power2.inOut", note="The donor right ventricle distends and fails."),
    to("#l-rv2", opacity=0, dur=0.3), show("#fail", at=1.0)]),
 NUM("How it is measured", "{n}Resistance is the pressure drop across the lungs, divided by the cardiac output. Above 5 Wood units, and fixed: no isolated heart transplant.",
     "n", "5", unit="Wood units", prefix=">", caption="(mean PA pressure minus wedge pressure) ÷ cardiac output", sub="Tested with vasodilators at right heart catheterisation: if it falls, transplant is possible"),
 WN("{b}A cancer treated five years ago, {c}a transfusion, {d}a recent L V A D {e}and a creatinine of 2 are not contraindications in themselves.",
    [W("b", 1, "Treated, five years free of disease"), W("c", 2, "Needs a crossmatch, not a refusal"), W("d", 3, "An LVAD is a bridge to transplant"), W("e", 4, "Not a contraindication in itself")]),
 R("Take home. {a}The donor right ventricle cannot face fixed pulmonary hypertension. {answer}A P V R above 5 Wood units contraindicates heart transplantation.",
   [("a", "Thin donor RV + high fixed resistance = **acute RV failure**")],
   "A · **PVR greater than 5 Wood units**"),
])
