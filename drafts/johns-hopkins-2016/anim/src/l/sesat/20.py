from sb import *
from atlas import *
from aorta import aorta

svg = SVG("60 0 1300 1000", aorta() + f"""
  <path id="flap" d="M374 640 L374 320 C380 150 660 150 666 320 L666 940" fill="none" stroke="#2C2F34" stroke-width="5" stroke-dasharray="14 8"/>
  <rect id="scan" x="100" y="20" width="840" height="30" fill="#2D6CB0" fill-opacity=".3"/>
  {lab("l-d", 900, 320, ["suspected type A", "dissection, unstable"], (380, 420), "bad")}
  {lab("l-c", 900, 560, ["CT chest and abdomen:", "the tear, the extent,", "the branches, malperfusion"], cls="good")}
""")

save(20, "One fast scan, then the operating room", "20", [
 Q("The question. A thirty-nine-year-old with chest pain, a loud diastolic murmur and pulmonary oedema is intubated on pressors. An acute type A dissection is suspected. What stat study comes next, before operation?", "Suspected **type A dissection**: which stat study?"),
 A("The answer is {reveal}B. {state}A CT scan of the chest and abdomen, then operative repair.", ["Aortogram, then surgery", "CT chest and abdomen, then surgery", "MR angiography, then surgery", "Transthoracic echo, then surgery"], 1, "**B**."),
 DIV,
 D("See the whole aorta, quickly",
   "{d}A tear in the ascending aorta can run through the arch and down to the abdomen. {c}A CT of the chest and abdomen is fast and widely available. In one pass it shows the entry tear, the extent of the dissection, the branch vessels, and any malperfusion: everything that guides the operation.",
   svg,
   [drw("#flap", "d", dur=2.0, note="The flap runs the length of the aorta."), show("#l-d", at=0.8),
    show("#scan", "c", dur=0.3), to("#scan", at=0.3, y=920, dur=3.0, ease="none", note="One fast CT, chest and abdomen."), show("#l-c", at=1.4)],
   hidden=["#flap", "#scan", "#l-d", "#l-c"]),
 WN("{a}An aortogram {c}or MR angiography takes too long, and MR is unsafe in an unstable, intubated patient. {d}A transthoracic echo can show the regurgitation and an effusion, but cannot map the dissection.",
    [W("a", "Aortogram", "**Too slow**."), W("c", "MR angiography", "Slow, **unsafe** here."), W("d", "Transthoracic echo", "Cannot **map** it.")]),
 R("Take home. {a}Suspected type A: a stat CT of chest and abdomen, then operate. {answer}B.",
   [("a", "Type A suspected: **CT**, then OR")],
   "B"),
])
