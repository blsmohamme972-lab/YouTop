from sb import *
from atlas import *
from aorta import aorta
from parts import badge

svg = SVG("60 0 1300 1000", aorta() + f"""
  <path id="imh" d="M712 330 C730 420 730 560 718 680" fill="none" stroke="#6E3C7A" stroke-width="20" stroke-linecap="round" opacity=".8"/>
  <ellipse id="lake" cx="730" cy="400" rx="26" ry="20" fill="#F2F0EA" stroke="#C0392B" stroke-width="5"/>
  <g id="sg"><path d="M640 190 C676 230 690 260 690 320 L690 850" fill="none" stroke="#8F8A80" stroke-width="64" opacity=".55"/>
    <path d="M660 220 L720 260 M656 300 L724 300 M656 380 L724 380 M656 460 L724 460 M656 540 L724 540 M656 620 L724 620 M656 700 L724 700 M656 780 L724 780" stroke="#565A61" stroke-width="4"/></g>
  {lab("l-i", 900, 520, ["intramural haematoma:", "growing, still painful"], (724, 560), "bad")}
  {lab("l-l", 900, 360, ["a new lake of contrast"], (756, 400), "bad")}
  {lab("l-s", 900, 160, ["TEVAR: left subclavian", "to the coeliac axis"], (690, 260), "good")}
""")

save(16, "A haematoma that will not settle", "16", [
 Q("The question. A forty-eight-year-old with a type B intramural haematoma still has severe back pain after forty-eight hours of good blood pressure control. CT shows the haematoma growing, with a new lake of contrast. What is the best next step?", "Complicated **type B IMH**: next step?"),
 A("The answer is {reveal}D. {state}Endovascular repair from the left subclavian artery to the coeliac axis.", ["More narcotics", "Open thoracoabdominal replacement", "Arch debranching, frozen elephant trunk", "TEVAR, subclavian to coeliac"], 3, "**D**."),
 DIV,
 D("Signs of trouble, then a seal",
   "{i}Blood sits inside the wall of the descending aorta. {p}Pain that persists, a haematoma that grows, {l}and a new lake of contrast are signs of coming rupture or progression to dissection. It is now complicated, and needs repair. {s}An endovascular stent graft covering the whole diseased segment, from the left subclavian to the coeliac axis, seals it, at far less risk than open surgery.",
   svg,
   [drw("#imh", "i", dur=1.2), show("#l-i", at=0.8),
    to("#imh", "p", attr={"stroke-width": 30}, dur=1.2, note="Growing despite treatment."),
    show("#lake", "l", pop=True, note="A new lake of contrast."), show("#l-l", at=0.4),
    show("#sg", "s", dur=1.0, note="TEVAR seals the segment."), show("#l-s", at=0.8)],
   hidden=["#imh", "#lake", "#sg", "#l-i", "#l-l", "#l-s"]),
 WN("{a}More analgesia ignores the warning. {b}Open thoracoabdominal replacement {c}or an arch operation is far bigger than he needs.",
    [W("a", "More narcotics", "Ignores **impending rupture**."), W("b", "Open replacement", "**Too big**."), W("c", "Frozen elephant trunk", "**Too big**.")]),
 R("Take home. {a}Pain, growth, a new contrast lake: TEVAR. {answer}D.",
   [("a", "Complicated type B IMH: **TEVAR**")],
   "D"),
])
