from sb import *
from atlas import *

hr, T = inset(ext(), (100, 30, 820, 900), (300, 60), 0.34, frame=False)
svg = SVG("-190 40 1320 960", hr + f"""
  <path id="art" d="M590 260 C800 300 860 520 760 700" fill="none" stroke="#C0392B" stroke-width="26" stroke-linecap="round"/>
  <path id="ven" d="M300 700 C200 520 240 300 360 250" fill="none" stroke="#3F4D94" stroke-width="26" stroke-linecap="round"/>
  {vol("M300 680 C320 640 740 640 780 680 C820 760 760 880 540 880 C320 880 260 760 300 680 Z", "tis", "body", lx=.3, ly=.25)}
  <text x="540" y="790" text-anchor="middle" style="font-size:32px;font-weight:600;fill:#7C6B41">THE BODY</text>
  <text x="540" y="832" text-anchor="middle" style="font-size:26px;fill:#7C6B41">takes 500 ml O₂ a minute</text>
  <path id="fa" d="M590 260 C800 300 860 520 760 700" fill="none" stroke="none"/>
  <path id="fv" d="M300 700 C200 520 240 300 360 250" fill="none" stroke="none"/>
  {lab("l-a", 880, 400, ["arterial blood:", "0.24 ml O₂ per ml"], cls="bad")}
  {lab("l-v", -170, 400, ["venous blood:", "0.16 ml O₂ per ml"], cls="hl")}
  {lab("l-d", -170, 140, ["each ml of blood gives", "up 0.08 ml O₂"], cls="")}
  {lab("l-f", -170, 140, ["flow = 500 ÷ 0.08", "= 6,250 ml a minute"], cls="good")}
""")

save(110, "The Fick principle", "110", [
 Q("The question. At catheterization: arterial oxygen content 0.24, venous 0.16 ml per ml, oxygen consumption 500 ml per minute, heart rate 70. What is the cardiac output?",
   "Arterial O₂ **0.24**, venous **0.16** ml/ml, VO₂ **500** ml/min. **Cardiac output**?", facts=["Heart rate 70", "Arterial O₂ 0.24 ml/ml", "Venous O₂ 0.16 ml/ml", "O₂ consumption 500 ml/min"]),
 A("The correct answer is {reveal}D. {state}6.25 litres a minute.",
   ["1.65 L/min", "4.55 L/min", "5.00 L/min", "6.25 L/min", "8.00 L/min"], 3,
   "**6.25 L/min**."),
 DIV,
 D("Oxygen in, oxygen out",
   "{a}Arterial blood carries 0.24 millilitres of oxygen in each millilitre. {v}Venous blood comes back with 0.16. {d}So each millilitre of blood gives up 0.08 millilitres of oxygen to the body. {f}The body takes 500 millilitres a minute, so the flow must be 500 divided by 0.08: 6,250 millilitres a minute.",
   svg,
   [flow("#fa", "a", count=8, dur=2.0, color="#F4C7BE", r=9, note="Arterial O₂ content 0.24 ml/ml."), show("#l-a", at=0.3),
    flow("#fv", "v", count=8, dur=2.0, color="#C9D0EE", r=9, note="Mixed venous O₂ content 0.16 ml/ml."), show("#l-v", at=0.3),
    pulse("#body", "d", times=2, scale=1.02, note="Arteriovenous O₂ difference 0.08 ml/ml."), show("#l-d", at=0.3),
    hide("#l-d", "f", dur=0.2, note="Fick: CO = VO₂ / (CaO₂ − CvO₂) = 500 / 0.08."), show("#l-f", at=0.3)],
   hidden=["#l-a", "#l-v", "#l-d", "#l-f"]),
 NUM("The cardiac output",
   "{n}500 divided by 0.08 is 6,250 millilitres a minute: 6.25 litres. The heart rate is not needed here; it is used for the stroke volume.",
   "n", "6.25", unit="L/min", caption="500 ÷ (0.24 − 0.16)", sub="the heart rate is not needed"),
 R("Take home. {a}Output is the oxygen used divided by the oxygen given up per millilitre. {answer}6.25 litres a minute.",
   [("a", "Fick: **VO₂ ÷ (a − v) O₂**")],
   "D · **6.25 L/min**"),
])
