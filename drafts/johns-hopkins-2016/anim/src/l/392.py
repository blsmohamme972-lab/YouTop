from sb import *
from atlas import *

FR = "M456 482 C420 462 404 512 376 498 C340 492 366 546 338 562 C310 586 352 612 338 644 C380 632 396 684 440 688"
FL = "M664 584 C702 596 684 640 718 650 C694 690 742 700 722 742"
OPEN = lambda i, x, y: f'<ellipse id="{i}" cx="{x}" cy="{y}" rx="13" ry="10" fill="#6E1D16" stroke="#8C2B21" stroke-width="3"/>'
svg = SVG("-200 30 1170 930", ext() + f"""
  {artery(FR, 21, "art", "fr")}{OPEN("o1", 444, 690)}
  {artery(FL, 16, "art", "fl")}{OPEN("o2", 722, 746)}
  <path id="f1" d="M470 440 L{FR[1:]}" fill="none" stroke="none"/><path id="f2" d="M648 492 C656 530 660 560 {FL[1:]}" fill="none" stroke="none"/>
  {lab("l-n", -180, 110, ["A fistula: a coronary", "artery opens into", "a chamber"], cls="")}
  {lab("l-r", -180, 800, ["Into the right heart:", "left-to-right shunt"], (444, 690), "hl", frm=(60, 760))}
  {lab("l-l", 740, 800, ["Into a left", "chamber:", "left-to-left"], (722, 746), "hl", frm=(790, 770))}
  {lab("l-d", -180, 110, ["The feeding artery:", "wide and tortuous", "before the fistula"], (372, 500), "bad", frm=(40, 210))}
""")

save(392, "Coronary anomalies", "83.5", [
 Q("The question. Which is true regarding coronary artery fistulas?",
   "Which is true regarding **coronary artery fistulas**?"),
 A("The correct answer is {reveal}D. {state}A coronary fistula can cause either a left-to-left or a left-to-right shunt.",
   ["The majority arise from a diseased artery", "The coronary artery will be dilated and elongated distal to the fistula", "The left ventricle and the right atrium are the most common termination sites",
    "A coronary fistula can cause either a left-to-left or a left-to-right shunt", "The most common presentation is angina"], 3,
   "A fistula shunts **left-to-right** or **left-to-left**."),
 DIV,
 D("Where it ends",
   "{n}A coronary fistula is a direct channel from a coronary artery into a heart chamber. Most are congenital, and arise from a normal artery. {r}Most end in the right heart: the right ventricle first, then the right atrium and the pulmonary artery. Arterial blood joins venous blood: a left-to-right shunt. {l}A fistula that ends in a left chamber is a left-to-left shunt. It loads the ventricle like aortic regurgitation. {d}And the feeding artery is wide and tortuous before the fistula, not beyond it.",
   svg,
   [show("#fr, #o1", "n", dur=0.8, note="Most fistulas are congenital and arise from a normal coronary artery."), show("#l-n", at=0.2),
    flow("#f1", "r", until="d", count=5, dur=2.2, color="#C0392B", r=8, note="Right ventricle, right atrium, pulmonary artery: a left-to-right shunt."), pulse("#o1", at=0.5, times=3, scale=1.4), show("#l-r", at=0.3), hide("#l-n", dur=0.2),
    show("#fl, #o2", "l", dur=0.8, note="Into a left chamber: a left-to-left shunt, like aortic regurgitation."), flow("#f2", at=0.6, until="d", count=4, dur=1.8, color="#C0392B", r=8), show("#l-l", at=0.4),
    pulse("#fr", "d", times=2, scale=1.03, note="The artery is dilated and tortuous proximal to the fistula."), show("#l-d", at=0.3)],
   hidden=["#fr", "#o1", "#fl", "#o2", "#l-n", "#l-r", "#l-l", "#l-d"]),
 WN("Why not the others? {b}The artery is dilated before the fistula, not after it. {c}The right ventricle is the commonest end. {e}And most patients have no symptoms: only a continuous murmur.",
    [W("b", "B · dilated distal to it", "dilated **proximal** to it"), W("c", "C · LV and right atrium", "the **right ventricle** first"), W("e", "E · presents with angina", "**no symptoms**: a murmur")]),
 R("Take home. {a}It never makes a right-to-left shunt. {answer}A coronary fistula can cause either a left-to-left or a left-to-right shunt.",
   [("a", "Arterial blood, wherever it ends")],
   "D · **Left-to-right** or **left-to-left**"),
])
