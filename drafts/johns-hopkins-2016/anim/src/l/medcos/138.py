from sb import *
from atlas import *
from parts import plaque, LIMA

svg = SVG("-60 30 1420 900", ext() + plaque("p1", 652, 540, 13) + plaque("p2", 668, 640, 13) + plaque("p3", 664, 740, 13) + f"""
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}</g>
  {lab("l-m", 910, 200, ["several narrowings in", "one artery: unsuitable", "for balloon angioplasty"], (668, 640), "bad")}
  {lab("l-g", 910, 480, ["bypass grafting is", "preferred"], (700, 400), "good")}
""")

save(138, "When angioplasty does not suit", "138", [
 Q("The question. A seventy-year-old with intractable angina prefers PTCA to surgery. Which statement is true?", "**PTCA** or surgery: which is true?"),
 A("The answer is {reveal}B. {state}Several obstructive lesions in the same artery are a contraindication to PTCA.",
   ["Long left main lesion: PTCA", "Multiple lesions in one artery: contraindication", "1 mm LAD lesion: PTCA", "Restenosis under 10%"], 1, "**Multiple lesions in one artery**."),
 DIV,
 D("One artery, many narrowings",
   "{m}When one artery has several obstructive lesions, balloon angioplasty is a poor choice, in the book's terms a contraindication. {g}Bypass grafting, here with the internal mammary artery, is preferred.",
   svg,
   [show("#p1", "m", pop=True), show("#p2", at=0.3, pop=True), show("#p3", at=0.6, pop=True, note="Multiple lesions in one artery."), show("#l-m", at=0.8),
    show("#gr", "g", dur=1.0, note="Bypass preferred."), show("#l-g", at=0.6)],
   hidden=["#p1", "#p2", "#p3", "#gr", "#l-m", "#l-g"]),
 WN("{a}A long left main lesion is not suitable for a balloon. {c}A one millimetre vessel is too small. {d}In the balloon era, restenosis occurred in about a third of patients, far more than ten percent.",
    [W("a", "Long left main", "**Not** for PTCA."), W("c", "1 mm vessel", "**Too small**."), W("d", "Restenosis < 10%", "About **a third**.")]),
 R("Take home. {a}Many narrowings in one artery favour a graft. {answer}B.",
   [("a", "Multiple lesions: **bypass**")],
   "B · **Contraindication**"),
])
