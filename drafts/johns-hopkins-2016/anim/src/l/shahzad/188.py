from sb import *
from atlas import *
from parts import badge

ART = lambda y, w, k: tube(f"M700 420 C800 420 860 {y} 1000 {y} L1200 {y}", w, "art", k, cap="round")
RG = "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="{r}" fill="none" stroke="#7C3A30" stroke-width="6"/>' for y in (260, 420, 580) for x, r in ((1060, 16), (1120, 16)))
svg = SVG("-60 80 1340 840", f'<g transform="translate(-40 150) scale(.62)">{ext()}</g>' + tube("M420 420 L700 420", 40, "art", cap="round") + f"""
  <g id="an">{ART(260, 10, "")}{ART(420, 10, "")}{ART(580, 10, "")}</g>
  <g id="aw">{ART(260, 22, "")}{ART(420, 22, "")}{ART(580, 22, "")}</g>
  <g id="rg">{RG}</g>
  <path id="f1" d="M420 420 L700 420 C800 420 860 260 1000 260 L1200 260" fill="none" stroke="none"/><path id="f2" d="M420 420 L1200 420" fill="none" stroke="none"/><path id="f3" d="M420 420 L700 420 C800 420 860 580 1000 580 L1200 580" fill="none" stroke="none"/>
  {badge("b-w", 60, 760, "wedge 13: filling is fine", "#2F7D5B")}
  {badge("b-s", 640, 760, "SVRI 4100 (normal ≈1800-2400)", "#C0392B")}
  {badge("b-c", 640, 680, "cardiac index 1.7: low", "#C0392B")}
  {lab("l-s", 700, 140, ["the arterioles clamp down:", "a normal heart cannot", "push enough blood out"], cls="bad")}
  {lab("l-n", 700, 140, ["nitroglycerin opens them:", "afterload falls, output", "rises; it also dilates", "coronaries and grafts"], cls="good")}
""")

save(188, "High resistance after CABG", "188", [
 Q("The question. After uneventful bypass surgery, a man with a normal heart has a low cardiac index and a very high vascular resistance. What is the best initial treatment?",
   "After **CABG**: wedge 13, BP 130/84, **CI 1.7**, **SVRI 4100**. First treatment?", facts=["Normal LV function", "Wedge 13 mmHg, BP 130/84", "CI 1.7, SVRI 4100"]),
 A("The correct answer is {reveal}D. {state}Nitroglycerin, one microgram per kilogram per minute.",
   ["250 mL fluid bolus", "Dobutamine 5", "Epinephrine 0.1", "Nitroglycerin 1.0", "Nitroprusside 0.1"], 3,
   "**Nitroglycerin** 1.0 µg/kg/min."),
 DIV,
 D("Open the outflow",
   "{w}His wedge pressure of thirteen is normal, so filling is adequate. {s}But his vascular resistance is far above normal: the arterioles have clamped down, so a normal heart pushes out too little, and the cardiac index is low. {n}The first step is to lower the afterload. Nitroglycerin opens the vessels, and it also dilates the coronary arteries and grafts.",
   svg,
   [show("#b-w", "w", pop=True, note="PCWP 13: preload adequate."),
    show("#b-s", "s", pop=True, note="SVRI 4100: severe vasoconstriction; CI 1.7."), show("#rg", at=0.3, dur=0.4), pulse("#rg", at=0.6, times=2, scale=1.1), show("#b-c", at=1.0, pop=True), show("#l-s", at=0.3),
    flow("#f1", at=0.4, until="n", count=2, dur=3.0, color="#B03D31", r=9), flow("#f2", at=0.6, until="n", count=2, dur=3.0, color="#B03D31", r=9), flow("#f3", at=0.8, until="n", count=2, dur=3.0, color="#B03D31", r=9),
    hide("#rg", "n", dur=0.8, note="Nitroglycerin: afterload reduction; dilates coronaries and grafts."), show("#aw", at=0.3, dur=1.2), hide("#an", at=0.6, dur=0.8), hide("#b-s", at=0.8, dur=0.4), hide("#b-c", at=0.8, dur=0.4), hide("#l-s", dur=0.2), show("#l-n", at=0.3),
    flow("#f1", at=1.0, count=8, dur=1.2, color="#B03D31", r=10), flow("#f2", at=1.1, count=8, dur=1.2, color="#B03D31", r=10), flow("#f3", at=1.2, count=8, dur=1.2, color="#B03D31", r=10)],
   hidden=["#aw", "#rg", "#b-w", "#b-s", "#b-c", "#l-s", "#l-n"]),
 WN("{a}Fluid is not first: filling is already adequate. {b}Dobutamine {c}or epinephrine would drive a normal heart against the resistance. {e}Nitroprusside also lowers it, but after coronary surgery nitroglycerin is preferred.",
    [W("a", "Fluid bolus", "Wedge is **normal**."), W("b", "Dobutamine, epinephrine", "Drive a normal heart **against the load**."), W("e", "Nitroprusside", "Works, but **NTG** also dilates grafts.")]),
 R("Take home. {a}Normal heart, normal filling, high resistance, low output. {answer}Lower the afterload with nitroglycerin.",
   [("a", "High **SVR**, low CI: **vasodilate**")],
   "D · **Nitroglycerin**"),
])
