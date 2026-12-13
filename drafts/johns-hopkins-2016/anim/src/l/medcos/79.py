from sb import *
from atlas import *
from h4 import h4

PH = "M-180 820 L-150 820 L-140 760 L-130 880 L-120 820 L-40 820 L-30 780 L-20 860 L-10 820 L20 820 L28 790 L36 850 L44 820 L140 820"
svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="mvt"><path d="M540 470 L780 470" stroke="#7A6520" stroke-width="16" stroke-linecap="round" stroke-dasharray="80 30"/></g>
  <path id="fp" d="M960 300 C860 320 760 340 660 360" fill="none" stroke="none"/>
  <g id="ph"><path d="{PH}" fill="none" stroke="#25282D" stroke-width="4"/><text class="s" x="-145" y="740">S1</text><text class="s" x="-30" y="740">S2</text><text class="hl" x="20" y="740">OS</text></g>
  {lab("l-b", 870, 120, ["pressure backs up:", "pulmonary oedema, then", "pulmonary hypertension"], (900, 310), "bad")}
  {lab("l-v", 870, 620, ["the left ventricle gets", "less blood: it does", "not dilate"], (650, 650), "good")}
  {lab("l-s", 130, 620, ["a stiff valve snaps", "open after S2"], cls="hl", anchor="end")}
""")

save(79, "Pure mitral stenosis", "79", [
 Q("The question. Which is not generally associated with mitral stenosis without regurgitation?", "Pure **mitral stenosis**: which is **not** associated?"),
 A("The answer is {reveal}C. {state}Left ventricular dilatation.", ["Pulmonary hypertension", "Pulmonary oedema", "Left ventricular dilatation", "Opening snap after S2"], 2,
   "**LV dilatation**."),
 DIV,
 D("Behind the narrow valve",
   "{b}A narrow mitral valve dams the blood behind it. Pressure rises in the left atrium and the lungs, causing pulmonary oedema, and later pulmonary hypertension. {s}The stiff valve snaps open just after the second heart sound. {v}But the left ventricle receives less blood, not more, so it does not dilate.",
   svg,
   [show("#mvt", "b", dur=0.5), flow("#fp", at=0.4, count=8, dur=2.0, color="#C0392B", r=8, note="Back pressure: oedema, then pulmonary hypertension."), pulse("#la", at=0.6, times=2, scale=1.04), show("#l-b", at=0.8),
    drw("#ph path", "s", dur=1.2), show("#ph", "s", dur=0.3, note="Opening snap after S2."), show("#l-s", at=0.8),
    to("#lv", "v", scale=0.9, svgOrigin="650 650", dur=1.0, note="An underfilled LV: no dilatation."), show("#l-v", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#mvt", "#ph", "#l-b", "#l-v", "#l-s"]),
 WN("{a}Pulmonary hypertension, pulmonary oedema and an opening snap are all classic findings of mitral stenosis, so they are associated with it.",
    [W("a", "Pulmonary hypertension, oedema, opening snap", "**Classic** findings of MS.")]),
 R("Take home. {a}Pressure behind the valve; an underfilled ventricle in front. {answer}Left ventricular dilatation.",
   [("a", "MS spares the **LV**")],
   "C · **LV dilatation**"),
])
