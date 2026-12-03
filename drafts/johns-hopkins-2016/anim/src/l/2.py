from sb import *
from atlas import *
import math

CX, CY, RR = 500, 640, 330
P = lambda v, r=RR: (CX - r * math.cos(math.radians(v * 6)), CY - r * math.sin(math.radians(v * 6)))
arc = lambda a, b, r=RR: "M{:.0f} {:.0f} A{} {} 0 0 1 {:.0f} {:.0f}".format(*P(a, r), r, r, *P(b, r))
seg = lambda i, a, b, col: f'<path id="{i}" d="{arc(a, b)}" fill="none" stroke="{col}" stroke-width="58"/>'
ticks = "".join('<path d="M{:.0f} {:.0f} L{:.0f} {:.0f}" stroke="#25282D" stroke-width="{}" stroke-linecap="round"/>'.format(*P(v, RR - 44), *P(v, RR - (70 if v % 5 == 0 else 56)), 5 if v % 5 == 0 else 2.5) for v in range(0, 31))
nums = "".join('<text class="s" x="{:.0f}" y="{:.0f}" text-anchor="middle">{}</text>'.format(P(v, RR - 104)[0], P(v, RR - 104)[1] + 10, v) for v in range(0, 31, 5))
svg = SVG("0 150 1000 760", f"""
  {DEFS}{ground(500, 700, 360)}
  <path d="{arc(0, 30, RR)}" fill="none" stroke="#6F6A60" stroke-width="66"/>
  {seg("lo", 0, 15, "#E6B94F")}{seg("mid", 15, 20, "#C9CF7A")}{seg("hi", 20, 30, "#4FA98C")}
  <path d="{arc(0, 30, RR + 22)}" fill="none" stroke="#fff" stroke-width="6" opacity=".35"/>
  {ticks}{nums}
  <g id="needle"><path d="M{CX + 34} {CY} L{CX - 270} {CY - 5} L{CX - 290} {CY} L{CX - 270} {CY + 5} Z" fill="#25282D"/></g>
  <circle cx="{CX}" cy="{CY}" r="30" fill="#565A61" stroke="#25282D" stroke-width="4"/><circle cx="{CX - 8}" cy="{CY - 9}" r="9" fill="#fff" opacity=".35"/>
  <text class="big" x="{CX}" y="770" text-anchor="middle">VO₂max</text><text class="mono" x="{CX}" y="810" text-anchor="middle">ML / KG / MIN</text>
  <g id="l-s"><text class="s" x="500" y="870" text-anchor="middle">the most specific predictor of pulmonary complications</text></g>
  <g id="l-l"><text class="good big" x="880" y="260" text-anchor="middle">Low risk</text><text class="s" x="880" y="300" text-anchor="middle">above 15 to 20</text></g>
""")

save(2, "Preoperative assessment", "1.2", [
 Q("The question. Which is true regarding pulmonary function testing?",
   "Which is true regarding **pulmonary function testing**?"),
 A("The correct answer is {reveal}D. {state}Maximal oxygen consumption is the most specific predictor of pulmonary complications after pulmonary resection.",
   ["Preoperative FEV1 above 1 L in a lobectomy candidate: no further testing is required", "Predicted postoperative FEV1 greater than 25 percent is a low-risk surgical patient",
    "Predicted postoperative DLco greater than 20 percent is a low-risk surgical patient", "MVO2 is the most specific predictor of pulmonary complications after pulmonary resection",
    "Patients with an MVO2 greater than 15 to 20 mL/kg/min are high risk"], 3,
   "**VO₂max** is the most specific predictor of complications."),
 DIV,
 D("Exercise to the limit",
   "{e}On the bicycle, the patient exercises to the limit, while the oxygen taken up each minute is measured. {v}That peak, the VO2 max, is the most specific predictor of pulmonary complications after resection. {l}Above fifteen to twenty millilitres per kilo per minute, the risk is low.",
   svg,
   [to("#needle", "e", rotation=66, svgOrigin=f"{CX} {CY}", dur=3.0, ease="power1.inOut", note="Cardiopulmonary exercise testing measures peak oxygen consumption."),
    to("#needle", "v", rotation=132, svgOrigin=f"{CX} {CY}", dur=2.4, ease="power1.inOut", note="VO2max: the most specific predictor of pulmonary complications."), show("#l-s", at=0.6),
    show("#l-l", "l", note="VO2max above 15 to 20 mL/kg/min: low risk."), pulse("#hi", at=0.2)],
   hidden=["#l-s", "#l-l"]),
 TB("The other thresholds",
    "{a}Before a lobectomy, an FEV one above one and a half litres needs no further testing. {b}A predicted postoperative FEV one, {c}and a predicted postoperative diffusing capacity, above forty percent mark low risk. {d}And a high VO2 max means low risk, not high.",
    ["Test", "Low risk when"],
    [ROW(["FEV1 before lobectomy", "above **1.5 L**"], "a"), ROW(["Predicted postoperative FEV1", "above **40 percent**"], "b"),
     ROW(["Predicted postoperative DLco", "above **40 percent**"], "c"), ROW(["VO₂max", "above **15 to 20** mL/kg/min"], "d", hi=True)]),
 R("Take home. {a}When the spirometry is borderline, exercise decides. {answer}VO2 max is the most specific predictor of pulmonary complications after resection.",
   [("a", "VO₂max above **15 to 20**: low risk")],
   "D · **VO₂max, the most specific predictor**"),
])
