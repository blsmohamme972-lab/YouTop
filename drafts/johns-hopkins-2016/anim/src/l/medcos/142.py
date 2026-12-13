from sb import *
from atlas import *
from parts import plaque, LIMA

svg = SVG("-60 30 1420 900", ext() + plaque("p1", 652, 560, 15) + f"""
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}</g>
  <path id="fl" d="{LIMA} C640 700 630 800 628 872" fill="none" stroke="none"/>
  {lab("l-g", 910, 160, ["the left internal mammary", "artery: the commonest", "arterial graft"], (720, 300), "good")}
  {lab("l-f", 910, 440, ["flow past the blockage:", "less angina, more work", "capacity than medicine"], (640, 760), "good")}
""")

save(142, "What bypass offers", "142", [
 Q("The question. The patient's disease is unsuitable for PTCA. Which statements about coronary bypass are true?", "**CABG**: which are true?"),
 A("The answers are {reveal}A, B and C. {state}It beats medicine for angina and work capacity, unstable patients do as well late, and the internal mammary is the usual arterial graft.",
   ["Better than medicine for angina, work", "Unstable angina: same late outcome", "LIMA: the commonest arterial graft", "Arterial grafts: patency only, not survival"], [0, 1, 2], "**A, B, C**."),
 DIV,
 D("A new route",
   "{g}The left internal mammary artery is the commonest arterial graft. It is joined to the left anterior descending beyond the blockage. {f}Blood flows around the narrowing, and bypass relieves angina and improves work capacity better than medicine alone.",
   svg,
   [show("#p1", "g", pop=True), show("#gr", at=0.4, dur=1.0, note="LIMA to LAD."), show("#l-g", at=0.8),
    flow("#fl", "f", count=7, dur=1.8, color="#C0392B", r=8, note="Flow beyond the blockage."), show("#l-f", at=0.6)],
   hidden=["#p1", "#gr", "#l-g", "#l-f"]),
 P("Unstable patients, and the mammary artery",
   "{u}In the book, the late outcome after bypass for unstable angina does not differ from that of stable patients. {m}And the mammary graft improves not only long-term patency but also survival, so statement D is false.",
   [I("u", "Unstable: same late outcome", "true", "good"), I("m", "LIMA: patency and survival", "D is false", "bad")]),
 R("Take home. {a}Bypass relieves angina, and the mammary artery lasts. {answer}A, B and C.",
   [("a", "CABG with the **LIMA**")],
   "A, B, C"),
])
