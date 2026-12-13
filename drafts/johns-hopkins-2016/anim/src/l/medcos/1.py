from sb import *
from atlas import *

HB = "M430 400 C470 360 560 370 600 420 C640 470 620 560 560 590 C510 612 450 590 420 540 C396 500 400 440 430 400 Z"
svg = SVG("60 100 1200 760", f"""
  <ellipse cx="500" cy="470" rx="400" ry="290" fill="#F4E1D2" stroke="#C08A7F" stroke-width="5"/>
  {vol("M150 470 C150 330 250 260 360 300 C400 380 400 560 360 640 C250 680 150 610 150 470 Z", "atr", "lgl")}
  {vol("M850 470 C850 330 750 260 640 300 C600 380 600 560 640 640 C750 680 850 610 850 470 Z", "atr", "lgr")}
  <circle cx="500" cy="700" r="52" fill="#EDE6D6" stroke="#A8935F" stroke-width="5"/>
  <g id="hrt">{vol(HB, "mus", "hb")}</g>
  <rect id="stern" x="440" y="196" width="120" height="40" rx="14" fill="#EDE6D6" stroke="#A8935F" stroke-width="5"/>
  <g id="hands"><ellipse id="hl" cx="360" cy="490" rx="44" ry="80" fill="#E9B89C" stroke="#A9574A" stroke-width="4"/><ellipse id="hr" cx="670" cy="490" rx="44" ry="80" fill="#E9B89C" stroke="#A9574A" stroke-width="4"/></g>
  {gauge("fl", 980, 240, 110, 440, "#C0392B", "coronary + brain flow", 0.02)}
  <text id="t15" x="1035" y="226" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#C0392B">&lt; 15%</text>
  {lab("l-c", 120, 860, ["closed chest: the sternum squeezes the heart against the spine"], cls="bad")}
  {lab("l-o", 120, 860, ["open chest: a hand squeezes the heart itself"], cls="good")}
""")

save(1, "Open or closed massage", "1", [
 Q("The question. Which statement about cardiopulmonary resuscitation is not true?", "Which is **not true** of **CPR**?"),
 A("The answer is {reveal}A. {state}Closed-chest massage is not as effective as open-chest massage.",
   ["Closed chest massage is as effective as open", "Out-of-hospital success may reach 30-60%", "Sudden death: most often ischaemic heart disease", "Standard massage gives < 15% of normal flow"], 0,
   "Closed massage is **not** as effective."),
 DIV,
 D("Squeeze from outside, or inside",
   "{c}Closed-chest compression presses the sternum down, squeezing the heart against the spine. It is weak: less than fifteen percent of normal coronary and brain flow. {o}Open-chest massage squeezes the heart directly by hand, and gives far more flow and pressure.",
   svg,
   [show("#l-c", "c", note="Closed-chest compression: < 15% of normal coronary and cerebral flow."), to("#stern", at=0.2, y=90, dur=0.35, repeat=7, yoyo=True), to("#hrt", at=0.2, scale=0.92, svgOrigin="510 600", dur=0.35, repeat=7, yoyo=True),
    to("#flf", at=0.6, attr=gset(240, 440, 0.15), dur=1.0), show("#t15", at=1.4),
    hide("#stern", "o", dur=0.4), hide("#l-c", dur=0.2), show("#l-o", at=0.3, note="Open-chest massage: far more flow and pressure."), show("#hands", at=0.4, dur=0.4),
    to("#hl", at=0.8, x=40, dur=0.35, repeat=7, yoyo=True), to("#hr", at=0.8, x=-40, dur=0.35, repeat=7, yoyo=True), to("#hrt", at=0.8, scale=0.85, svgOrigin="510 490", dur=0.35, repeat=7, yoyo=True),
    hide("#t15", at=1.0, dur=0.3), to("#flf", at=1.0, attr=gset(240, 440, 0.6), dur=1.4)],
   hidden=["#hands", "#t15", "#l-c", "#l-o"]),
 P("The true statements", "{c}Sudden death is most often from ischaemic heart disease. {b}In the best conditions, a witnessed collapse with early defibrillation, out-of-hospital resuscitation may succeed in thirty to sixty percent. {d}Open massage is used today mainly after heart surgery or chest trauma.",
   [I("c", "Sudden death: **ischaemic heart disease**", tone="good"), I("b", "Out of hospital: up to **30-60%**", tone="good"), I("d", "Open massage now: **after cardiac surgery, chest trauma**")]),
 R("Take home. {a}Closed compression gives less than fifteen percent of normal flow. {answer}So it is not as effective as open massage.",
   [("a", "Closed: **< 15%** of normal flow")],
   "A · Closed is **not** as effective"),
])
