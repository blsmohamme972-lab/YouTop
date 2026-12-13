from sb import *
from atlas import *
from parts import lv_long, LVN

svg = SVG("100 40 1160 940", lv_long(LVN) + f"""
  <g id="g1">{gauge("gr", 820, 240, 90, 420, "#2F7D5B", "rest", 0.55)}</g>
  <g id="g2">{gauge("ge", 980, 240, 90, 420, "#C0392B", "exercise", 0.55)}</g>
  <text id="tr" x="865" y="220" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#2F7D5B">EF 55%</text>
  <text id="te" x="1025" y="220" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#C0392B">EF 40%</text>
  {lab("l-f", 760, 790, ["a fall with exercise: much", "muscle at risk, a worse outlook"], cls="bad")}
""")

save(60, "The number that predicts", "60", [
 Q("The question. Which radionuclide variable carries the most prognostic information in coronary artery disease?", "Most **prognostic** radionuclide variable in CAD?"),
 A("The answer is {reveal}A. {state}The exercise ejection fraction.", ["Exercise ejection fraction", "Change in regional wall motion", "Maximal exercise cardiac output", "Change in heart rate"], 0,
   "**Exercise ejection fraction**."),
 DIV,
 D("Under stress",
   "{r}At rest, the ventricle may look normal. {e}During exercise, an ischaemic ventricle fails to rise, and its ejection fraction falls. {f}The exercise ejection fraction reflects both the ischaemia and the underlying function. A fall marks much muscle at risk, and a worse outlook.",
   svg,
   [show("#g1", "r", pop=True), show("#tr", at=0.3, pop=True), to("#lc", at=0.4, scale=0.9, svgOrigin="450 500", dur=0.6, repeat=3, yoyo=True, note="Rest: normal function."),
    show("#g2", "e", pop=True), to("#gef", at=0.3, attr=gset(240, 420, 0.4), dur=1.2, note="Exercise: the EF falls with ischaemia."), show("#te", at=1.2, pop=True),
    show("#l-f", "f", at=0.2, note="The strongest radionuclide predictor of outcome.")],
   hidden=["#g1", "#g2", "#tr", "#te", "#l-f"]),
 WN("{b}Changes in regional wall motion, the maximal cardiac output and the heart rate all add information, but each predicts the outcome less well than the exercise ejection fraction.",
    [W("b", "Wall motion, output, heart rate", "Less **prognostic** than exercise EF.")]),
 R("Take home. {a}How the ventricle does under stress. {answer}The exercise ejection fraction.",
   [("a", "**Exercise EF** predicts best")],
   "A · **Exercise EF**"),
])
