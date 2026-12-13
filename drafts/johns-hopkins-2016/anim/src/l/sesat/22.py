from sb import *
from atlas import *

svg = SVG("60 100 1300 760", f"""
  <circle id="cs" cx="330" cy="430" r="120" fill="#E8A598" stroke="#B4544A" stroke-width="8"/>
  <text id="t-a" class="s" x="330" y="440" text-anchor="middle">root area</text>
  <g id="fx"><text x="680" y="360" style="font-size:44px;font-weight:700;fill:#2C2F34">area (cm²)</text><path d="M680 384 L960 384" stroke="#2C2F34" stroke-width="5"/><text x="700" y="440" style="font-size:44px;font-weight:700;fill:#2C2F34">height (m)</text></g>
  <g id="ten"><text class="good" x="680" y="540" style="font-size:40px;font-weight:700">above 10: operate</text></g>
  <g id="twelve"><text class="bad" x="680" y="620" style="font-size:40px;font-weight:700">she is at 12</text></g>
""")

save(22, "Size by body size", "22", [
 Q("The question. A thirty-five-year-old with Marfan syndrome has a growing aortic root. The root's cross-sectional area divided by her height is twelve. What is the most appropriate management?", "Marfan root, **area/height = 12**?"),
 A("The answer is {reveal}B. {state}Aortic root replacement.", ["Angiotensin receptor blocker", "Aortic root replacement", "CT in six months", "Start a beta-blocker"], 1, "**B**."),
 DIV,
 D("A ratio that predicts dissection",
   "{a}In tall Marfan patients, the diameter alone can mislead. {f}So the root's largest cross-sectional area, in square centimetres, is divided by the height in metres. {t}Above ten, prophylactic root replacement is indicated. {s}She is at twelve, and her root is growing: operate.",
   svg,
   [show("#cs", "a", dur=0.4), show("#t-a", at=0.2), to("#cs", at=0.4, scale=1.35, svgOrigin="330 430", dur=1.6, note="The root grows."),
    show("#fx", "f", dur=0.6, note="Area divided by height."),
    show("#ten", "t", pop=True, note="Above 10: operate."),
    show("#twelve", "s", pop=True)],
   hidden=["#cs", "#t-a", "#fx", "#ten", "#twelve"]),
 WN("{a}Beta-blockers {d}and angiotensin receptor blockers slow growth, but do not replace surgery once the threshold is passed. {c}And six more months risks a dissection.",
    [W("a", "ARB", "Slows growth; **not enough**."), W("d", "Beta-blocker", "Slows growth; **not enough**."), W("c", "CT in 6 months", "Risks **dissection**.")]),
 R("Take home. {a}Marfan: root area over height above ten, operate. {answer}B.",
   [("a", "Marfan: **area/height > 10** = root replacement")],
   "B"),
])
