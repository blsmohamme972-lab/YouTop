from sb import *
from atlas import *

LCA = "M640 360 C650 420 652 460 648 492"
svg = SVG("-190 30 1120 900", ext(cor=False) + f"""
  {artery("M456 482 C402 484 352 524 330 602 C324 642 332 682 352 712", 11, "art", "rca")}
  {artery("M648 492 C672 582 676 722 628 872", 11, "art", "lad")}
  <g id="lca">{artery(LCA, 12, "mix", "")}</g>
  <path id="col" d="M352 712 C420 800 520 860 628 872" fill="none" stroke="#C0392B" stroke-width="5" stroke-dasharray="6 8"/>
  <path id="steal" d="M352 712 C420 800 520 860 628 872 C676 722 672 582 648 492 C652 460 650 420 640 360" fill="none" stroke="none"/>
  <path id="fill" d="M352 712 C420 800 520 860 628 872 C676 722 672 582 648 492" fill="none" stroke="none"/>
  <g id="lig"><path d="M620 410 L670 400" stroke="#25282D" stroke-width="10" stroke-linecap="round"/></g>
  {lab("l-a", -170, 110, ["The left coronary arises", "from the pulmonary", "artery"], (640, 380), "", frm=(110, 200))}
  {lab("l-s", -170, 110, ["Collaterals from the right", "coronary fill it, but the", "blood runs off into the PA"], cls="bad")}
  {lab("l-l", -170, 110, ["Tie it at its origin: the", "runoff stops, and the left", "system fills"], cls="good")}
""")

save(124, "ALCAPA", "124", [
 Q("The question. Which statement about the outcomes of surgery for ALCAPA, an anomalous left coronary artery from the pulmonary artery, is correct?",
   "Surgery for **ALCAPA**: which statement is correct?"),
 A("The correct answer is {reveal}D. {state}Ligation of the anomalous artery increases coronary blood flow.",
   ["MR improves in nearly all", "LV function stays depressed", "No symptoms means a patent Takeuchi", "Ligation increases coronary flow", "Two-coronary repair: mortality over 25%"], 3,
   "**Ligation** increases coronary flow."),
 DIV,
 D("Stopping the runoff",
   "{a}In ALCAPA, the left coronary artery arises from the pulmonary artery. {s}Collaterals from the right coronary fill it, but the blood runs backwards, into the low-pressure pulmonary artery. {l}Tying the anomalous artery at its origin stops this runoff, so the collateral flow fills the left coronary system.",
   svg,
   [pulse("#lca", "a", times=2, scale=1.0, note="Left coronary artery from the pulmonary trunk."), show("#l-a", at=0.3),
    show("#col", "s", dur=0.6, note="Coronary steal: retrograde flow into the pulmonary artery."), flow("#steal", at=0.4, until="l", count=6, dur=2.4, color="#C0392B", r=8), hide("#l-a", dur=0.2), show("#l-s", at=0.3),
    show("#lig", "l", pop=True, note="Ligation at the origin abolishes the runoff."), flow("#fill", at=0.4, count=6, dur=2.0, color="#C0392B", r=8), hide("#l-s", dur=0.2), show("#l-l", at=0.3)],
   hidden=["#col", "#lig", "#l-a", "#l-s", "#l-l"]),
 CMP("Ligation or a two-coronary system",
   "{a}Ligation increases flow, but its perfusion pressure is lower. {b}Moving the artery to the aorta creates a two-coronary system, with a better perfusion pressure. After repair, left ventricular function usually improves, but mitral regurgitation persists in up to a third.",
   SIDE("a", "Ligation", "hl", ["**more flow**", "lower perfusion pressure"]),
   SIDE("b", "Translocation to the aorta", "good", ["**two-coronary** system", "LV function improves"])),
 R("Take home. {a}A left coronary draining into the pulmonary artery steals from the heart. {answer}Ligating it increases coronary blood flow.",
   [("a", "ALCAPA: stop the **steal**")],
   "D · **Ligation increases flow**"),
])
