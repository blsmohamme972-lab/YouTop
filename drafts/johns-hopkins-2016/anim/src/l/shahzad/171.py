from sb import *
from atlas import *

LIV = "M-60 730 C20 680 200 690 244 730 C266 780 214 850 110 850 C10 850 -80 800 -60 730 Z"
OX = "M-40 980 C-10 920 30 860 80 820 C140 780 222 760 222 690 C222 600 240 520 300 470 C340 440 380 420 420 410 C500 395 560 380 620 380 C640 440 630 520 610 600 C600 680 590 640 570 520 C560 480 540 420 480 380 C440 340 420 280 440 210 C470 150 500 120 510 70"
DE = "M282 90 C284 200 290 300 300 380 C320 460 340 520 360 600 C380 680 420 640 440 560 C455 500 470 440 500 360 C520 310 540 280 560 255 C575 235 595 210 618 190 C670 170 720 200 750 260 C765 300 770 360 772 420"
LU = "M560 270 C640 270 740 262 860 258"
svg = SVG("-80 20 1340 1000", heart() + f"""
  <path id="liv" d="{LIV}" fill="#B5654F" stroke="#7C3A30" stroke-width="4"/>
  <text class="s" x="20" y="790" style="fill:#FBF9F4">liver</text>
  {tube("M-40 980 C-10 920 30 860 70 828", 16, "art", "uv")}
  {tube("M566 252 C580 228 598 206 620 190", 18, "ven", "duc")}
  <ellipse id="fo" cx="420" cy="410" rx="16" ry="24" fill="none" stroke="#E6B94F" stroke-width="6"/>
  <path id="ox" d="{OX}" fill="none" stroke="none"/><path id="de" d="{DE}" fill="none" stroke="none"/><path id="lu" d="{LU}" fill="none" stroke="none"/>
  {lab("l-u", 900, 520, ["from the placenta:", "the best-oxygenated", "blood, to the liver"], (20, 940), "good", frm=(894, 514))}
  {lab("l-f", 900, 520, ["through the foramen", "ovale to the left heart:", "coronaries and head"], (420, 410), "good", frm=(894, 514))}
  {lab("l-s", 900, 520, ["upper body blood: right", "ventricle, ductus, the", "descending aorta"], (600, 210), "hl", frm=(894, 514))}
  {lab("l-l", 900, 520, ["the collapsed lungs:", "only about a tenth"], (800, 262), "bad", frm=(894, 514))}
""")

save(171, "The foetal circulation", "171", [
 Q("The question. Which statement about the foetal circulation is correct?", "Which is correct about the **foetal circulation**?"),
 A("The correct answer is {reveal}A. {state}The foetal liver and heart receive blood with a very high oxygen saturation.",
   ["Liver and heart get very high O₂ saturation", "Placental PO₂ slightly above maternal venous", "Foetal haemoglobin shifts the curve right",
    "The foramen ovale closes in the third trimester", "Most RV output passes through the lungs"], 0,
   "The **liver and heart** get the best blood."),
 DIV,
 D("Two streams",
   "{u}The placenta does the work of the lungs. The umbilical vein brings back the best-oxygenated blood, and it reaches the liver first. {f}Much of it is streamed through the foramen ovale into the left heart, which feeds the coronary arteries and the head. {s}Blood from the upper body goes to the right ventricle, and through the ductus to the descending aorta. {l}The collapsed lungs receive only about a tenth of the output.",
   svg,
   [show("#liv", "u", dur=0.6), show("#uv", at=0.2, dur=0.6), flow("#ox", at=0.6, count=8, dur=3.2, color="#D9584A", r=10, note="Umbilical vein: the best-oxygenated foetal blood, to the liver."), show("#l-u", at=0.3),
    show("#fo", "f", pop=True, note="Streamed across the foramen ovale to the left heart: coronaries and head."), hide("#l-u", dur=0.2), show("#l-f", at=0.3),
    show("#duc", "s", dur=0.6), flow("#de", at=0.4, count=8, dur=3.0, color="#3F4D94", r=10, note="SVC blood: RV, ductus arteriosus, descending aorta."), hide("#l-f", dur=0.2), show("#l-s", at=0.3),
    flow("#lu", "l", count=1, dur=2.0, color="#3F4D94", r=8, note="Lungs: about a tenth of the output."), hide("#l-s", dur=0.2), show("#l-l", at=0.3)],
   hidden=["#liv", "#uv", "#duc", "#fo", "#l-u", "#l-f", "#l-s", "#l-l"]),
 WN("{e}Most of the right ventricular output bypasses the lungs, through the ductus. {d}The foramen ovale stays open until birth. {c}And foetal haemoglobin holds oxygen more tightly: its curve lies to the left.",
    [W("e", "Most RV output to the lungs", "Only about **a tenth**."), W("d", "FO closes in the 3rd trimester", "It closes **at birth**."), W("c", "HbF shifts right", "It shifts **left**.")]),
 R("Take home. {a}The best blood crosses the foramen ovale to the left heart. {answer}So the liver and heart get the highest saturation.",
   [("a", "Umbilical vein → liver → **foramen ovale** → heart, head")],
   "A · **Liver and heart**: highest saturation"),
])
