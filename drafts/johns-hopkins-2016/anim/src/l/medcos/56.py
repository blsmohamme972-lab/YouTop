from sb import *
from atlas import *

B = lambda i, x, h, c, t: f'<g id="{i}"><rect x="{x}" y="{700 - h}" width="110" height="{h}" rx="8" fill="{c}"/><text class="s" x="{x + 55}" y="740" text-anchor="middle">{t}</text></g>'
svg = SVG("0 60 1200 820", f"""
  <path d="M80 700 L1120 700" stroke="#8F8A80" stroke-width="4"/>
  <text class="big" x="300" y="150" text-anchor="middle">Operative mortality</text><text class="big" x="860" y="150" text-anchor="middle">Perioperative infarction</text>
  {B("m1", 180, 120, "#8F8A80", "X")}{B("m2", 330, 380, "#C0392B", "Y")}
  {B("i1", 740, 140, "#8F8A80", "X")}{B("i2", 890, 400, "#C0392B", "Y")}
  <text class="s" x="80" y="800">X: elective bypass · Y: emergency after failed angioplasty</text>
  {lab("l-w", 80, 850, ["Y: the muscle is already ischaemic when the operation starts"], cls="bad")}
""")

save(56, "Emergency versus elective bypass", "56", [
 Q("The question. Comparing elective bypass, X, with emergency bypass after failed angioplasty, Y: which is accurate?", "Elective CABG (**X**) vs emergency after failed PTCA (**Y**)?"),
 A("The answer is {reveal}C. {state}Both the operative mortality and the perioperative infarction rate are higher in Y.",
   ["Mortality higher in Y, infarction unchanged", "Mortality unchanged, infarction higher in Y", "Both higher in Y than in X", "No difference"], 2, "**Both higher in Y**."),
 DIV,
 D("Both worse in an emergency",
   "{x}Elective bypass carries a low mortality and few infarctions. {y}Bypass rushed in after a failed angioplasty has a higher mortality, {i}and more perioperative infarctions, {w}because the muscle is already ischaemic when the operation begins.",
   svg,
   [drw("#m1 rect", "x", dur=0.6), show("#m1", at=0.0, dur=0.3), show("#i1", at=0.4, dur=0.6, note="Elective: low mortality, few infarctions."),
    show("#m2", "y", dur=0.8, note="Emergency after failed PTCA: higher mortality."),
    show("#i2", "i", dur=0.8, note="And more perioperative infarctions."),
    show("#l-w", "w", at=0.2)],
   hidden=["#m1", "#m2", "#i1", "#i2", "#l-w"]),
 WN("{a}The infarction rate is not unchanged. {b}Nor is the mortality. The book prints option C the wrong way round; it is shown corrected.",
    [W("a", "Infarction unchanged", "**Higher** in Y."), W("b", "Mortality unchanged", "**Higher** in Y.")]),
 R("Take home. {a}An emergency starts with muscle already at risk. {answer}Both are higher in Y.",
   [("a", "Emergency: **both worse**")],
   "C · **Both higher in Y**"),
])
