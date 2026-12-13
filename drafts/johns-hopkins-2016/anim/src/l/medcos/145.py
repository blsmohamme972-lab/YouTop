from sb import *
from atlas import *

AP = "M920 700 L950 700 C960 620 990 600 1010 620 L1020 650 C1030 560 1060 540 1080 600 C1090 650 1110 690 1130 700 L1160 700"
svg = SVG("-60 30 1500 900", ext() + f"""
  <g id="bal"><ellipse cx="760" cy="350" rx="22" ry="120" fill="#E9F0F6" stroke="#2D6CB0" stroke-width="5" opacity=".95"/></g>
  <path id="lad2" d="M650 500 C672 582 676 722 628 872" fill="none" stroke="none"/>
  <path id="ap" d="{AP}" fill="none" stroke="#25282D" stroke-width="5"/>
  {lab("l-i", 910, 160, ["inflates in diastole:", "more coronary flow"], (760, 300), "good")}
  {lab("l-d", 910, 340, ["deflates before systole:", "less afterload"], (760, 440), "good")}
""")

save(145, "Low output after bypass", "145", [
 Q("The question. After a four-graft bypass, a fifty-nine-year-old stays in low cardiac output. Which statements are true?", "**Low output** after CABG: which are true?"),
 A("The answers are {reveal}B and D. {state}If low output persists despite full support, insert a balloon pump, which inflates in diastole.",
   ["Inotrope first", "Persistent despite support: IABP", "Low filling pressures: tamponade", "IABP inflates in diastole"], [1, 3], "**B** and **D**."),
 DIV,
 P("Step by step",
   "{f}First, the filling, the rhythm and the rate are set right. {i}Then inotropes are added. {b}If the output stays low despite that, a balloon pump is inserted.",
   [I("f", "Filling, rhythm, rate", "first", ""), I("i", "Inotropes", "next", ""), I("b", "Balloon pump", "if still low", "good")]),
 D("The balloon",
   "{i}The balloon inflates in diastole, raising the pressure that drives blood into the coronary arteries. {d}It deflates just before systole, so the heart ejects against less resistance.",
   svg,
   [show("#bal", "i", dur=0.4), to("#bal ellipse", at=0.3, attr={"rx": 44}, dur=0.5, repeat=3, yoyo=True, note="Diastolic inflation."), flow("#lad2", at=0.6, count=5, dur=1.4, color="#C0392B", r=8), show("#l-i", at=0.6), drw("#ap", at=1.6, dur=1.4),
    to("#bal ellipse", "d", attr={"rx": 10}, dur=0.4, note="Presystolic deflation."), show("#l-d", at=0.4)],
   hidden=["#bal", "#ap", "#l-i", "#l-d"]),
 WN("{a}An inotrope is not the very first step. {c}Tamponade raises filling pressures, it does not lower them.",
    [W("a", "Inotrope first", "**Optimize** filling first."), W("c", "Low pressures: tamponade", "Tamponade **raises** them.")]),
 R("Take home. {a}Optimize, add inotropes, then the balloon. {answer}B and D.",
   [("a", "Persistent low output: **IABP**")],
   "B, D"),
])
