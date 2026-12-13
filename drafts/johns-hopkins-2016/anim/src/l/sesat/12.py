from sb import *
from atlas import *
from parts import staged

svg = SVG("-130 -210 1090 1140", staged("CEA", "CABG") + f"""
  {lab("l-c", -112, -150, ["symptomatic 90%", "carotid stenosis"], cls="bad")}
  {lab("l-l", -112, 380, ["left main", "80%: the", "heart at risk"], cls="bad", lh=34)}
  {lab("l-o", 770, 10, ["under one", "anaesthetic"], cls="good")}
""")

save(12, "Brain and heart together", "12", [
 Q("The question. A seventy-six-year-old has unstable angina, a left main stenosis of eighty percent, and transient attacks of left-sided weakness, with a ninety percent right carotid stenosis. What is the best plan?", "Symptomatic carotid + **left main**: plan?"),
 A("The answer is {reveal}D. {state}Synchronous right carotid endarterectomy and bypass grafting.", ["CABG, then CEA in 1 week", "CEA, then CABG in 1 week", "Carotid stent, then CABG", "Synchronous CEA and CABG"], 3, "**D**."),
 DIV,
 D("Two dangers at once",
   "{c}His recent attacks come from the tight right carotid: a stroke during bypass is a real danger. {l}But his left main disease makes a carotid operation alone dangerous for the heart. {b}So both are done under one anaesthetic: the carotid is cleared, the grafts are placed, and brain and heart are protected together.",
   svg,
   [pulse("#cp", "c", times=3, scale=1.4), show("#emb .em", at=0.4, dur=0.6), show("#l-c", at=0.4),
    pulse("#lp", "l", times=3, scale=1.4, note="Left main: the heart at risk."), show("#l-l", at=0.4),
    show("#b1", "b", pop=True), show("#b2", at=0.2, pop=True), show("#l-o", at=0.4), hide("#cp", at=0.8, dur=0.6), hide("#emb .em", at=0.8, dur=0.4), drw("#lima path", at=1.0, dur=1.2),
    show("#pb", at=1.6, dur=0.5), show("#ph", at=1.8, dur=0.5, note="Both protected together.")],
   hidden=["#b1", "#b2", "#pb", "#ph", "#emb .em", "#l-c", "#l-l", "#l-o"]),
 WN("{a}Staging them a week apart leaves him exposed: {b}a stroke during bypass, or an infarction during endarterectomy. {c}And carotid stenting first needs dual antiplatelet drugs, which delay the bypass and add bleeding.",
    [W("a", "CABG first", "**Stroke** risk meanwhile."), W("b", "CEA first", "**Infarction** risk meanwhile."), W("c", "Carotid stent first", "**Antiplatelets** delay CABG.")]),
 R("Take home. {a}Symptomatic carotid with left main disease: both at once. {answer}D.",
   [("a", "**Synchronous** CEA + CABG")],
   "D"),
])
