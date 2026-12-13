from sb import *
from atlas import *
import math

CS = "M150 420 C300 420 520 420 720 392 C800 380 860 300 900 180"
MCV, PV, SV = "M250 424 C260 520 280 640 300 770", "M480 416 C500 500 508 600 512 770", "M690 396 C720 480 740 600 750 740"
OK = "M20 560 C80 540 120 450 200 430 C280 414 350 414 420 412 C424 412 428 412 432 412"
BAD = "M20 560 C80 540 120 450 200 430 C300 414 420 400 478 424 C498 470 506 540 510 620"
ang = lambda v: 180 * v / 100
tick = lambda v, l1, l2: (800 - l1 * math.cos(math.radians(ang(v))), 760 - l1 * math.sin(math.radians(ang(v))), 800 - l2 * math.cos(math.radians(ang(v))), 760 - l2 * math.sin(math.radians(ang(v))))
dial = ('<path d="M670 760 A130 130 0 0 1 930 760" fill="none" stroke="#8F8A80" stroke-width="12" stroke-linecap="round"/><path d="M800 630 A130 130 0 0 1 930 760" fill="none" stroke="#E8472A" stroke-width="12" stroke-linecap="round"/>'
        + "".join('<path d="M%.0f %.0f L%.0f %.0f" stroke="#4E545B" stroke-width="5"/>' % tick(v, 130, 110) for v in (0, 25, 50, 75, 100))
        + '<text class="s" x="800" y="610" text-anchor="middle">50</text><text class="s" x="650" y="800" text-anchor="middle">0</text><text class="s" x="950" y="800" text-anchor="middle">100</text>'
        + '<g id="needle"><path d="M800 760 L694 760" stroke="#25282D" stroke-width="9" stroke-linecap="round"/></g><circle cx="800" cy="760" r="15" fill="#25282D"/><text class="s" x="800" y="836" text-anchor="middle">coronary sinus pressure, mm Hg</text>')
svg = SVG("0 60 1000 860", f"""
  {DEFS}{tube(MCV, 30, "ven", "mcv", cap="round")}{tube(PV, 26, "ven", "pv", cap="round")}{tube(SV, 26, "ven", "sv", cap="round")}{tube(CS, 76, "ven", "cs", cap="round")}
  {vol("M20 250 C150 240 200 330 196 420 C200 520 150 620 20 610 Z", "atr", "ra")}<ellipse cx="176" cy="420" rx="16" ry="38" fill="#2C3670"/>
  <text class="mono" x="34" y="230">RIGHT ATRIUM</text><text class="mono" x="560" y="330" text-anchor="middle">CORONARY SINUS</text>
  <g id="cath">{tube(OK, 13, "gold", cap="round")}</g><circle id="bal" cx="420" cy="412" r="30" fill="#FBF9F4" stroke="#9A7420" stroke-width="4" opacity=".92"/>
  <path id="f1" d="M450 410 C560 410 660 400 720 392 C800 380 860 300 900 180" fill="none" stroke="none"/><path id="f2" d="M450 414 C470 416 480 430 484 450 C500 520 508 600 512 770" fill="none" stroke="none"/><path id="f3" d="M450 410 C560 410 660 400 690 396 C720 480 740 600 750 740" fill="none" stroke="none"/>
  <path id="f4" d="M512 640 L512 770" fill="none" stroke="none"/>
  {dial}
  {lab("l-p", 60, 120, ["Balloon in the sinus:", "all veins are filled"], cls="good")}
  {lab("l-w", 60, 120, ["Above 50: wedged", "in a small vein"], cls="bad")}
  {lab("l-r", 60, 120, ["Pull back,", "reposition"], cls="good")}
""")

save(125, "Cardioplegia delivery", "25.5", [
 Q("The question. Which is correct regarding delivery techniques for cardioplegia?",
   "Which is correct regarding **delivery** techniques for cardioplegia?"),
 A("The correct answer is {reveal}C. {state}Retrograde infusion pressures above 50 millimetres of mercury require repositioning of the retrograde catheter.",
   ["Adequacy can be determined by palpation of the aorta or coronary sinus", "Adequacy can be monitored by the perfusion line pressure", "Retrograde pressures above 50 mm Hg require repositioning of the catheter",
    "If root pressure exceeds 100 mm Hg antegrade, start retrograde cardioplegia", "Adequacy can be monitored by pressure in the delivery catheter"], 2,
   "Retrograde pressure **above 50 mm Hg**: **reposition** the catheter."),
 DIV,
 D("Watch the sinus pressure",
   "{p}For retrograde delivery, a balloon catheter sits in the coronary sinus, and cardioplegia runs backwards through the cardiac veins. The pressure in the sinus stays moderate. {w}If the catheter slips too far, and wedges in a small vein, the pressure climbs above 50. Little of the heart is perfused, and the vein can tear. {r}So the catheter is pulled back and repositioned.",
   svg,
   [show("#bal", "p", pop=True, note="Retrograde delivery: the balloon seals the coronary sinus."), to("#needle", rotation=ang(35), svgOrigin="800 760", dur=1.2), show("#l-p", at=0.3),
    flow("#f1", at=0.4, until="w", count=5, dur=2.4, color="#F6DC93", r=8), flow("#f2", at=0.6, until="w", count=3, dur=2.2, color="#F6DC93", r=7), flow("#f3", at=0.8, until="w", count=3, dur=2.6, color="#F6DC93", r=7),
    to("#cath path", "w", attr={"d": BAD}, dur=1.2, note="Pressure above 50 mm Hg: the catheter is wedged in a small vein. Risk of venous injury."), to("#bal", attr={"cx": 508, "cy": 600, "r": 17}, dur=1.2), hide("#l-p", dur=0.2), show("#l-w", at=0.5),
    to("#needle", at=0.8, rotation=ang(72), svgOrigin="800 760", dur=1.0), to("#pv .body", at=1.0, stroke="#E8472A", dur=0.6), flow("#f4", at=1.0, until="r", count=3, dur=1.0, color="#F6DC93", r=6),
    to("#cath path", "r", attr={"d": OK}, dur=1.2, note="Reposition the catheter in the coronary sinus: pressure falls, delivery is restored."), to("#bal", attr={"cx": 420, "cy": 412, "r": 30}, dur=1.2), hide("#l-w", dur=0.2), show("#l-r", at=0.5),
    to("#needle", at=0.6, rotation=ang(35), svgOrigin="800 760", dur=1.0), to("#pv .body", at=0.6, stroke="#7F92D6", dur=0.6), flow("#f1", at=1.0, count=5, dur=2.4, color="#F6DC93", r=8), flow("#f2", at=1.2, count=3, dur=2.2, color="#F6DC93", r=7), flow("#f3", at=1.4, count=3, dur=2.6, color="#F6DC93", r=7)],
   hidden=["#bal", "#l-p", "#l-w", "#l-r"]),
 P("How delivery is judged",
   "{a}Palpating the aorta or the sinus does not prove adequate delivery. {b}Nor does the pressure in the perfusion line, or in the delivery catheter. {c}What counts is the pressure in the coronary sinus itself, together with arrest and cooling of the heart.",
   [I("a", "Not by **palpation**", icon="cross"), I("b", "Not by **line pressure**", icon="cross"), I("c", "By **coronary sinus pressure**, arrest and cooling", icon="check")]),
 R("Take home. {a}During retrograde cardioplegia, watch the coronary sinus pressure. {answer}Above 50 millimetres of mercury, reposition the catheter.",
   [("a", "High pressure: **wedged**, vein at risk")],
   "C · Above **50 mm Hg**: **reposition** the catheter"),
])
