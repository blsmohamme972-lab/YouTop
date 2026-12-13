from sb import *
from atlas import *
from parts import badge

RL = "M452 330 C360 290 262 380 246 560 C238 690 300 780 430 756 C460 720 462 440 452 330 Z"
LL = "M548 330 C640 290 738 380 754 560 C762 690 700 780 600 760 C590 700 540 660 540 560 C540 460 544 380 548 330 Z"
GY, GH = 300, 480
svg = SVG("-60 60 1060 880", f"""
  {DEFS}{ground(500, 800, 300)}{vol(RL, "lung", "rl", lx=.35, ly=.25)}{vol(LL, "lung", "ll", lx=.35, ly=.25)}
  {tube("M500 110 L500 330 M500 330 C480 360 450 380 420 400 M500 330 C520 360 550 380 580 400", 46, "tis", "tr", cap="round")}
  {"".join(f'<path d="M478 {y} L522 {y}" stroke="#A8935F" stroke-width="5" stroke-linecap="round"/>' for y in range(140, 320, 34))}
  <g id="trach">{tube("M640 216 C590 216 540 220 512 232 C500 240 500 262 500 286", 22, "steel", cap="round")}<rect x="628" y="186" width="20" height="60" rx="8" fill="#CBD0D5" stroke="#767D86" stroke-width="3"/></g>
  {gauge("gr", 850, GY, 110, GH, "#E8472A", "risk", 0.06)}
  {badge("b1", -40, 150, "age 80", "#6B4160")}{badge("b2", -40, 220, "100 pack-years", "#6B4160")}{badge("b3", -40, 290, "redo sternotomy", "#6B4160")}{badge("b4", -40, 360, "bypass 270 min", "#6B4160")}{badge("b5", -40, 430, "balloon pump", "#6B4160")}
  {lab("l-t", 660, 170, ["tracheostomy"], cls="bad")}
""")
g = lambda f, cue, n: [show("#b%d" % n, cue, pop=True), to("#grf", at=0.3, attr=gset(GY, GH, f), dur=0.8)]
save(128, "Respiratory failure after surgery", "26.3", [
 Q("The question. The likelihood of requiring tracheostomy for ventilator dependent respiratory failure is greatest in which patient?",
   "In which patient is **tracheostomy** for ventilator dependent respiratory failure **most likely**?"),
 A("The correct answer is {reveal}D. {state}The 80 year old, 100 pack-year smoker after a redo operation with a long bypass time and a balloon pump.",
   ["30-year-old Marfan patient after emergency root replacement for dissection", "70-year-old on home oxygen, no CO2 retention, after semi-urgent 4-vessel CABG", "70-year-old 40 pack-year smoker reintubated for respiratory acidosis after AVR",
    "80-year-old, 100 pack-years, redo CABG and mitral re-replacement, bypass 270 min, IABP", "72-year-old, tracheostomy in youth for Guillain-Barre, now after 3-vessel CABG"], 3,
   "**Age, smoking, redo, long bypass, balloon pump**: all in one patient."),
 DIV,
 D("Risks that add up",
   "Each risk factor pushes the lungs further towards prolonged ventilation. {a}Advanced age. {b}A heavy smoking history. {c}A reoperation. {d}A long time on cardiopulmonary bypass. {e}And a balloon pump, needed to come off bypass. {t}This patient carries all five together, so he is the one most likely to end with a tracheostomy.",
   svg,
   g(0.22, "a", 1) + [to("#b1", note="Risk factors for prolonged ventilation add up.", dur=0.1, opacity=1)] + g(0.42, "b", 2) + [to("#rl .body, #ll .body", at=0.2, stroke="#6A665E", dur=0.6)] + g(0.6, "c", 3) + g(0.8, "d", 4) + g(0.96, "e", 5) +
   [show("#trach", "t", dur=0.9, note="All five in one patient: the highest likelihood of tracheostomy."), show("#l-t", at=0.4), pulse("#grf", times=2, scale=1.04)],
   hidden=["#b1", "#b2", "#b3", "#b4", "#b5", "#trach", "#l-t"]),
 P("Why not the others",
   "{a}The young Marfan patient has healthy lungs. {b}Home oxygen without carbon dioxide retention is one risk only. {c}So is one reintubation in a smoker. {d}And a tracheostomy long ago for Guillain-Barre does not predict a new one.",
   [I("a", "Marfan, 30: **healthy lungs**"), I("b", "Home oxygen: **one** risk"), I("c", "Reintubated smoker: **one** risk"), I("d", "Old Guillain-Barre: **not** a predictor")]),
 R("Take home. {a}Age, smoking, reoperation, a long bypass time and a balloon pump each raise the risk of prolonged ventilation. {answer}The patient who has all of them.",
   [("a", "Five risks **together**")],
   "D · The **80-year-old** with every risk factor"),
])
