from sb import *
from atlas import *
from parts import badge

RL = "M452 250 C390 250 300 300 260 420 C226 530 220 650 246 730 C320 760 400 742 452 700 Z"
LL = "M548 250 C610 250 700 300 740 420 C774 530 780 650 754 730 C680 760 600 742 548 700 Z"
svg = SVG("120 20 1100 900", tube("M500 40 L500 220", 34, "neu", cap="round") + tube("M500 220 C480 240 462 250 440 270", 24, "neu") + tube("M500 220 C520 240 538 250 560 270", 24, "neu") + f"""
  <g id="lungs">{vol(RL, "atr", "rl")}{vol(LL, "atr", "ll")}</g>
  {gauge("pp", 900, 300, 100, 420, "#C0392B", "peak pressure", 0.75)}
  <text id="t45" x="950" y="280" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#C0392B">45 cm H₂O</text>
  {badge("b-1", 160, 800, "1000 mL a breath", "#C0392B")}
  {badge("b-7", 160, 800, "700 mL: 10 mL × 70 kg", "#2F7D5B")}
  {badge("b-ph", 640, 800, "pH 7.49: over-ventilated", "#C0392B")}
""")

save(189, "Tidal volume after CABG", "189", [
 Q("The question. After uncomplicated bypass surgery, a seventy kilogram man is ventilated with a tidal volume of one thousand millilitres. Peak pressure is forty-five, and the p H is 7.49. What is the most important first change?",
   "70 kg, tidal volume **1000 mL**, peak pressure **45**, pH **7.49**. First change?", facts=["70 kg, after CABG", "TV 1000 mL, rate 12, FiO₂ 0.8, PEEP 8", "pH 7.49, pO₂ 160, pCO₂ 35"]),
 A("The correct answer is {reveal}E. {state}Decrease the tidal volume to seven hundred millilitres.",
   ["FiO₂ to 0.6", "Inspiratory time", "PEEP to 5", "Rate to 10", "Tidal volume to 700 mL"], 4,
   "Tidal volume to **700 mL**."),
 DIV,
 D("Breaths too big",
   "{t}One thousand millilitres is far too large a breath. It over-stretches the lungs, and the peak pressure climbs to forty-five. {p}The p H of 7.49 shows an alkalosis from over-ventilation. {k}At about ten millilitres per kilogram, his breath should be about seven hundred.",
   svg,
   [show("#b-1", "t", pop=True), to("#lungs", at=0.3, scale=1.12, svgOrigin="500 480", dur=1.2, repeat=3, yoyo=True, note="1000 mL: oversized breaths, peak pressure 45."), show("#t45", at=1.0),
    show("#b-ph", "p", pop=True, note="pH 7.49: respiratory alkalosis from over-ventilation."),
    hide("#b-1", "k", dur=0.3), show("#b-7", at=0.3, pop=True, note="About 10 mL/kg: 700 mL."), to("#ppf", at=0.6, attr=gset(300, 420, 0.4), dur=1.4), hide("#t45", at=0.6, dur=0.4), to("#lungs", at=0.6, scale=1.03, svgOrigin="500 480", dur=1.0, repeat=3, yoyo=True)],
   hidden=["#t45", "#b-1", "#b-7", "#b-ph"]),
 WN("{a}Lowering the oxygen to sixty percent is reasonable later, since a p O 2 of one hundred and sixty is generous, but it does not fix the oversized breaths. Today, lung-protective ventilation uses six to eight millilitres per kilogram: one thousand is too much by either measure.",
    [W("a", "FiO₂ to 0.6", "Reasonable **later**; the breath size comes first.")]),
 R("Take home. {a}Seventy kilograms at ten millilitres each. {answer}Cut the tidal volume to seven hundred.",
   [("a", "**10 mL/kg** × 70 kg = 700 mL")],
   "E · Tidal volume **700 mL**"),
])
