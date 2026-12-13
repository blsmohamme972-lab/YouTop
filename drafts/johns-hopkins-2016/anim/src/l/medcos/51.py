from sb import *
from atlas import *
from parts import plaque, badge, LIMA, SVG_RCA

svg = SVG("-60 30 1420 900", ext() + plaque("p1", 645, 540, 14) + plaque("p2", 440, 520, 14) + plaque("p3", 735, 470, 14) + f"""
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}{tube(SVG_RCA, 14, "ven", cap="round")}{tube("M452 300 C560 330 660 470 704 650", 14, "ven", cap="round")}</g>
  {badge("b-b", 900, 120, "B · unstable, 3 vessels, EF 35%", "#C0392B")}
  {badge("b-d", 900, 120, "D · diabetic: proximal LAD + RCA", "#C0392B")}
  {lab("l-g", 910, 560, ["bypass: longer life", "than angioplasty"], cls="good")}
""")

save(51, "Who is best served by bypass", "51", [
 Q("The question. Which of these sixty-year-old men are best treated with bypass grafting?", "Which patients are **best treated with CABG**?"),
 A("The answers are {reveal}B and D. {state}Unstable angina with three-vessel disease and an ejection fraction of 35%, and the diabetic with proximal LAD and right coronary disease.",
   ["Class II angina, one RCA lesion, normal LV", "Unstable angina, 3 vessels, EF 35%", "Non-diabetic, focal mid-RCA and mid-Cx lesions", "Diabetic, class IV, proximal LAD + RCA, EF 60%"], [1, 3],
   "**B** and **D**."),
 DIV,
 D("Where bypass wins",
   "{b}Three narrowed vessels, unstable angina, and a weak ventricle: bypass gives the greatest gain in survival. {d}A diabetic with severe angina and proximal disease of the anterior descending and right coronaries also does better with bypass than with angioplasty.",
   svg,
   [show("#b-b", "b", pop=True), show("#p1", at=0.3, pop=True), show("#p2", at=0.5, pop=True), show("#p3", at=0.7, pop=True, note="Three-vessel disease with LV dysfunction."), show("#gr", at=1.2, dur=1.0), show("#l-g", at=1.6),
    hide("#b-b", "d", dur=0.2), hide("#p3", at=0.0, dur=0.3), show("#b-d", at=0.3, pop=True, note="Diabetes with proximal LAD and RCA disease.")],
   hidden=["#p1", "#p2", "#p3", "#gr", "#b-b", "#b-d", "#l-g"]),
 CMP("Bypass or not",
   "{c}Bypass is chosen where it prolongs life, or where angioplasty does poorly. {m}A single right coronary lesion with mild angina, or focal mid-vessel lesions, do well with angioplasty or medicines.",
   SIDE("c", "Bypass", "good", ["Unstable, **3 vessels, EF 35%**", "**Diabetic**, proximal LAD + RCA"]),
   SIDE("m", "Angioplasty or medicines", "", ["One RCA lesion, class II", "Focal mid-RCA and mid-Cx"])),
 R("Take home. {a}Many vessels, a weak ventricle, or diabetes with proximal disease. {answer}B and D.",
   [("a", "Survival gain: **B** and **D**")],
   "B, D"),
])
