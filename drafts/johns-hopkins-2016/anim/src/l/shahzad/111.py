from sb import *
from atlas import *

BEAT = dict(scale=1.04, svgOrigin="540 680", dur=0.3, yoyo=True, ease="sine.inOut")
svg = SVG("-190 30 1120 900", ext() + f"""
  <g id="cup"><path d="M-120 520 L-100 820 L60 820 L80 520" fill="#FBF9F4" stroke="#8F8A80" stroke-width="5"/>
   <rect id="cupf" x="-100" y="816" width="160" height="4" fill="#C0392B"/><text class="s" x="-20" y="870" text-anchor="middle">one beat</text></g>
  {lab("l-o", -170, 110, ["output: 6,250 ml", "a minute"], cls="")}
  {lab("l-h", -170, 110, ["shared among 70", "beats a minute"], cls="hl")}
  {lab("l-s", -170, 110, ["6,250 ÷ 70 ≈ 89:", "about 90 ml a beat"], cls="good")}
""")

save(111, "Stroke volume", "111", [
 Q("The question. With the same catheter values, a cardiac output of 6.25 litres a minute and a heart rate of 70, what is the stroke volume?",
   "Cardiac output **6.25 L/min**, heart rate **70**. **Stroke volume**?", facts=["Cardiac output 6.25 L/min (Fick)", "Heart rate 70/min"]),
 A("The correct answer is {reveal}D. {state}About 90 millilitres.",
   ["75 ml", "80 ml", "85 ml", "90 ml", "95 ml"], 3,
   "About **90 ml**."),
 DIV,
 D("One beat's share",
   "{o}From the Fick calculation, the cardiac output is 6,250 millilitres a minute. {h}The heart beats 70 times a minute. {s}So each beat ejects 6,250 divided by 70: about 89, or 90 millilitres.",
   svg,
   [show("#l-o", "o", note="Cardiac output 6,250 ml/min."), to("#vent", **BEAT, repeat=7),
    hide("#l-o", "h", dur=0.2, note="Heart rate 70/min."), show("#l-h", at=0.3), to("#vent", at=0.3, **BEAT, repeat=9),
    show("#cup", "s", dur=0.4, note="SV = CO / HR = 6250 / 70 ≈ 89 ml."), to("#cupf", at=0.4, attr={"y": 560, "height": 260}, dur=1.6), hide("#l-h", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#cup", "#l-o", "#l-h", "#l-s"]),
 NUM("The stroke volume",
   "{n}6,250 divided by 70 is about 89: about 90 millilitres a beat.",
   "n", "≈90", unit="ml", caption="6,250 ÷ 70", sub="cardiac output ÷ heart rate"),
 R("Take home. {a}Stroke volume is the output divided by the rate. {answer}About 90 millilitres.",
   [("a", "**SV = CO ÷ HR**")],
   "D · **90 ml**"),
])
