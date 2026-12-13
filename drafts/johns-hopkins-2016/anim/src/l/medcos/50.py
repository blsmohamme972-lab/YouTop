from sb import *
from atlas import *
from parts import plaque, badge, LIMA, SVG_RCA

ISCH = "M560 600 C600 640 660 700 640 860 C600 830 560 760 540 700 Z"
svg = SVG("-60 30 1420 900", ext() + plaque("p1", 645, 540, 14) + plaque("p2", 440, 520, 14) + f"""
  <path id="isch" d="{ISCH}" fill="#F4E9D2" opacity=".8"/>
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}{tube(SVG_RCA, 14, "ven", cap="round")}</g>
  <path id="fg" d="{LIMA}" fill="none" stroke="none"/>
  {lab("l-i", 910, 560, ["ischaemic but living", "muscle: it moves poorly"], (600, 740), "bad")}
  {lab("l-g", 910, 200, ["grafts carry blood", "past the narrowings"], (720, 300), "good")}
""")

save(50, "What bypass achieves", "50", [
 Q("The question. Coronary bypass has been shown to do which?", "Coronary bypass has been shown to do which?"),
 A("The answers are {reveal}all four. {state}Fewer infarctions, relief of angina, longer life, and a better ejection fraction in many.",
   ["Reduce myocardial infarction", "Relieve angina", "Improve life span", "Improve a depressed ejection fraction in many"], [0, 1, 2, 3],
   "**All four**."),
 DIV,
 D("Blood past the blocks",
   "{i}Behind tight narrowings, the muscle is ischaemic. Much of it is still alive, but it moves poorly. {g}Bypass grafts carry blood past the narrowings. {r}The living muscle wakes up, and in many patients the ejection fraction improves.",
   svg,
   [show("#p1", "i", pop=True), show("#p2", at=0.3, pop=True), show("#isch", at=0.6, dur=1.0, note="Ischaemic, hibernating myocardium."), show("#l-i", at=0.8),
    show("#gr", "g", dur=1.0, note="Grafts bypass the stenoses."), flow("#fg", at=0.8, count=6, dur=1.6, color="#C0392B", r=7), show("#l-g", at=0.6),
    hide("#isch", "r", dur=1.4, note="Revascularized hibernating muscle recovers: EF improves.")],
   hidden=["#p1", "#p2", "#isch", "#gr", "#l-i", "#l-g"]),
 P("What it achieves",
   "{b}It relieves angina in most patients. {c}In high-risk groups, such as left main or three-vessel disease with a weak ventricle, it prolongs life. {a}Complete revascularization means fewer infarctions later.",
   [I("b", "Relieves angina", "in most patients", "good"), I("c", "Longer life", "left main, three vessels, low EF", "good"), I("a", "Fewer infarctions", "after complete revascularization", "good")]),
 R("Take home. {a}Blood past the blocks: less pain, fewer infarcts, longer life, a stronger ventricle. {answer}All four.",
   [("a", "Angina, infarction, **survival**, EF")],
   "A, B, C, D"),
])
