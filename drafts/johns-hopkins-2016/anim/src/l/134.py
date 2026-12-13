from sb import *
from atlas import *
from parts import plaque, LIMA, SVG_RCA

GY, GH = 520, 300
svg = SVG("-130 30 1090 900", ext() + f"""
  {plaque("p1", 656, 540)}{plaque("p2", 400, 492)}
  <g id="g1">{tube(LIMA, 12, "art", cap="round")}</g><g id="g2">{tube(SVG_RCA, 14, "art", cap="round")}</g>
  {gauge("ge", -100, GY, 96, GH, "#C97868", "LV function", 0.75)}
  {lab("l-2", 800, 130, ["two-vessel", "disease"], (664, 536), "bad", frm=(840, 180))}
  {lab("l-f", -112, 130, ["depressed", "LV function"], cls="bad")}
  {lab("l-s", -112, 130, ["Bypass improves", "survival"], cls="good")}
  <path id="f1" d="{LIMA} C660 720 650 800 628 872" fill="none" stroke="none"/><path id="f2" d="{SVG_RCA} C344 700 348 706 352 712" fill="none" stroke="none"/>
""")

save(134, "Indications for CABG", "27.4", [
 Q("The question. Which of the following statements is true regarding indications for coronary artery bypass?",
   "Which is true regarding **indications** for coronary artery bypass?"),
 A("The correct answer is {reveal}C. {state}Coronary bypass is indicated in two-vessel disease with depressed left ventricular function.",
   ["50 percent left main stenosis is equally well treated with PTCA or CAB", "Three-vessel disease, good LV function, mild ischemia: urgent operation", "CAB is indicated in two-vessel disease and depressed LV function",
    "LV function below 20 percent is an absolute indication for CAB", "Hemodynamic instability after acute MI contraindicates emergent CAB"], 2,
   "**Two-vessel disease** with **depressed LV function**: bypass."),
 DIV,
 D("When two vessels are enough",
   "{v}Two diseased vessels alone do not always call for surgery. {f}But add a depressed left ventricle, and the balance changes: the weaker the ventricle, the more it gains from revascularization. {g}Here bypass grafting improves survival.",
   svg,
   [show("#p1, #p2", "v", pop=True, stagger=0.3, note="Two-vessel coronary disease."), show("#l-2", at=0.3),
    to("#gef", "f", attr=gset(GY, GH, 0.3), dur=1.4, note="With depressed left ventricular function, the benefit of surgery grows."), show("#l-f", at=0.3), to("#vent", at=0.3, scale=1.04, svgOrigin="540 500", dur=1.4),
    drw("#g1 path", "g", dur=1.0, note="Bypass grafting improves survival in two-vessel disease with poor LV function."), drw("#g2 path", at=0.5, dur=1.0), hide("#l-f", dur=0.2), hide("#l-2", dur=0.2), show("#l-s", at=0.5),
    flow("#f1", at=1.2, count=5, dur=2.4, color="#E8472A", r=7), flow("#f2", at=1.4, count=4, dur=2.0, color="#E8472A", r=7)],
   hidden=["#p1", "#p2", "#l-2", "#l-f", "#l-s"]),
 WN("{a}A left main stenosis of 50 percent is an indication for bypass. {b}Three-vessel disease with good function and mild ischaemia is not urgent. {d}An ejection fraction below 20 percent is not absolute: viable muscle decides. {e}And instability after an infarction is an indication, not a contraindication.",
    [W("a", 0, "Left main 50%: **bypass**"), W("b", 1, "Not **urgent**"), W("d", 3, "**Viability** decides"), W("e", 4, "An **indication** for emergency CAB")]),
 R("Take home. {a}The worse the ventricle, the greater the survival benefit of bypass. {answer}Bypass is indicated in two-vessel disease with depressed left ventricular function.",
   [("a", "Poor LV function: **more** benefit")],
   "C · **Two-vessel disease + depressed LV function**"),
])
