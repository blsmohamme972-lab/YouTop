from sb import *
from atlas import *

BAR = lambda i, x, h, c, t: f'<g id="{i}"><rect x="{x}" y="{700 - h}" width="140" height="{h}" rx="10" fill="{c}"/><text class="s" x="{x + 70}" y="740" text-anchor="middle">{t}</text></g>'
svg = SVG("60 100 1180 800", f"""
  <path d="M120 700 L1120 700" stroke="#8F8A80" stroke-width="4"/>
  <text class="s" x="140" y="160">operative mortality of CABG</text>
  {BAR("y", 200, 160, "#2F7D5B", "under 70")}{BAR("o", 400, 360, "#C0392B", "over 70")}
  {BAR("m", 700, 180, "#2D6CB0", "men")}{BAR("w", 900, 280, "#C0392B", "women")}
  <text id="t2" x="470" y="320" text-anchor="middle" style="font-size:40px;font-weight:700;fill:#C0392B">× 2+</text>
""")

save(139, "The risk of bypass surgery", "139", [
 Q("The question. A seventy-eight-year-old asks about the risks of coronary bypass. Which statements are true?", "**CABG risk** in the elderly: which are true?"),
 A("The answers are {reveal}A and B. {state}Over seventy, mortality more than doubles, and it is higher in women.",
   ["Over 70: mortality more than double", "Women: higher risk", "Redo CABG: mortality unchanged", "Ischaemic cardiomyopathy does better than hibernation"], [0, 1], "**A** and **B**."),
 DIV,
 D("Age and sex",
   "{o}Operative mortality in patients over seventy is more than double that in younger patients. {w}And women carry a higher operative risk than men, partly from smaller arteries and later presentation.",
   svg,
   [show("#y", "o", dur=0.5), show("#o", at=0.4, dur=0.8, note="Over 70: more than double."), show("#t2", at=1.0, pop=True),
    show("#m", "w", dur=0.5), show("#w", at=0.4, dur=0.8, note="Women: higher risk.")],
   hidden=["#y", "#o", "#m", "#w", "#t2"]),
 WN("{c}A previous bypass raises mortality, not only complexity and complications. {d}Results are better when hibernating muscle, alive but not contracting, can recover after grafting, than in a fixed ischaemic cardiomyopathy.",
    [W("c", "Redo: mortality unchanged", "Mortality **rises**."), W("d", "Cardiomyopathy better", "**Hibernation** does better.")]),
 R("Take home. {a}Older and female mean higher risk. {answer}A and B.",
   [("a", "CABG risk: **age > 70**, **female**")],
   "A, B"),
])
