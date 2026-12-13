from sb import *
from atlas import *
from parts import badge

svg = SVG("-440 40 1600 1010", heart() + conduction() + f"""
  <ellipse id="cut" cx="548" cy="560" rx="30" ry="64" fill="#C0392B" fill-opacity=".25" stroke="#C0392B" stroke-width="5" stroke-dasharray="10 8"/>
  {badge("chb", 780, 900, "complete heart block", "#C0392B")}
  {lab("l-r", -420, 640, ["alcohol ablation often", "leaves a right bundle", "branch block"], (464, 690), "bad")}
  {lab("l-m", 920, 300, ["myectomy cuts", "near the left bundle"], (570, 520), "")}
""")

save(1, "The last bundle left", "1", [
 Q("The question. A nineteen-year-old with hypertrophic cardiomyopathy had alcohol septal ablation at sixteen, and now needs a myectomy. His ECG shows a bundle branch block. What is the highest risk factor for complete heart block after the operation?", "Highest risk of **heart block** after myectomy?"),
 A("The answer is {reveal}D. {state}A right bundle branch block.", ["Left bundle branch block", "LVOT gradient", "Patient age", "Right bundle branch block"], 3, "**D**: RBBB."),
 DIV,
 D("Two branches, one left",
   "{h}The impulse reaches the ventricles through two bundle branches, right and left. {r}Alcohol septal ablation often destroys the right one, leaving a right bundle branch block. {m}A myectomy cuts into the septum close to the left bundle, and often leaves a new left bundle branch block. {b}With the right already gone, losing the left leaves nothing: complete heart block.",
   svg,
   [pulse("#c-his", "h", times=2, scale=1.04), pulse("#c-rbb", at=0.5, times=2, scale=1.03),
    to("#c-rbb", "r", attr={"stroke": "#2C2F34"}, dur=1.0, note="Right branch lost to ablation."), show("#l-r", at=0.6),
    show("#cut", "m", dur=0.6, note="Myectomy near the left branch."), show("#l-m", at=0.4),
    to("#c-lbb", "b", attr={"stroke": "#2C2F34"}, dur=1.0), to("#c-lf", attr={"stroke": "#2C2F34"}, dur=1.0), show("#chb", at=1.0, pop=True, note="Complete heart block.")],
   hidden=["#cut", "#chb", "#l-r", "#l-m"]),
 WN("{a}A left bundle branch block is the injury myectomy itself tends to cause; the right one already present is the danger. {b}The outflow gradient {c}and the patient's age do not carry this risk.",
    [W("a", "Left bundle branch block", "The **right** one is the danger."), W("b", "LVOT gradient", "**Not** a risk factor for block."), W("c", "Age", "**Not** a risk factor for block.")]),
 R("Take home. {a}Right branch gone before, left branch cut during: complete block. {answer}D.",
   [("a", "Prior **RBBB** + myectomy = **CHB** risk")],
   "D"),
])
