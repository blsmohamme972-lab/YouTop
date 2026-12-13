from sb import *
from atlas import *
from parts import plaque, LIMA

ANE = lambda i, x, y, r: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="{r}" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/></g>'
svg = SVG("-60 30 1420 900", ext() + ANE("a1", 652, 520, 26) + ANE("a2", 420, 540, 22) + plaque("st", 640, 600, 16) + f"""
  <g id="gr">{tube(LIMA, 12, "art", cap="round")}</g>
  {lab("l-a", 910, 160, ["aneurysms alone:", "drugs and follow-up"], (420, 540), "")}
  {lab("l-s", 910, 420, ["a progressive stenosis", "of the LAD threatens", "the muscle"], (640, 600), "bad")}
  {lab("l-g", 910, 660, ["bypass, with arterial", "grafts"], (720, 400), "good")}
""")

save(64, "Kawasaki disease: when to operate", "64", [
 Q("The question. Which is an indication for surgery in Kawasaki disease?", "**Kawasaki disease**: indication for surgery?"),
 A("The answer is {reveal}D. {state}Progressive stenosis of the left anterior descending.",
   ["Multiple coronary aneurysms", "MI with severe LV dysfunction", "A 5 mm RCA aneurysm", "Progressive LAD stenosis", "None of the above"], 3, "**Progressive LAD stenosis**."),
 DIV,
 D("Narrowing, not ballooning",
   "{a}Most coronary aneurysms in Kawasaki disease are managed with antiplatelet or anticoagulant drugs, and close follow-up. {s}Surgery is for a progressive stenosis that threatens the muscle, such as of the anterior descending. {g}It is usually bypass, with arterial grafts that grow with the child.",
   svg,
   [show("#a1", "a", pop=True), show("#a2", at=0.3, pop=True, note="Aneurysms alone: medical management."), show("#l-a", at=0.6),
    show("#st", "s", pop=True, note="Progressive LAD stenosis: an indication for surgery."), pulse("#st", at=0.4, times=2, scale=1.2), show("#l-s", at=0.4),
    show("#gr", "g", dur=1.0, note="Bypass with arterial conduits."), show("#l-g", at=0.6)],
   hidden=["#a1", "#a2", "#st", "#gr", "#l-a", "#l-s", "#l-g"]),
 WN("{a}Multiple aneurysms, or a five millimetre aneurysm, are not by themselves reasons to operate. {b}An infarction with severe dysfunction may need a transplant, not a bypass.",
    [W("a", "Aneurysms alone", "Managed **medically**."), W("b", "MI with severe LV dysfunction", "May need **transplantation**.")]),
 R("Take home. {a}Operate on narrowing, not on ballooning. {answer}Progressive stenosis of the anterior descending.",
   [("a", "**Stenosis**, not aneurysm, needs surgery")],
   "D · **Progressive LAD stenosis**"),
])
