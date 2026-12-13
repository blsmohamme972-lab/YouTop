from sb import *
from atlas import *
from parts import plaque, SVG_RCA, LIMA

ST = "M560 60 C566 300 566 600 556 900"
svg = SVG("-130 30 1090 900", ext() + f"""
  <clipPath id="tc"><path d="{VENT_X}"/></clipPath><g clip-path="url(#tc)"><path id="tr" d="{RVP}" fill="#6C7186"/><path id="tl" d="{LVP}" fill="#6C7186"/></g>
  <g id="vg">{tube(SVG_RCA, 17, "ven", cap="round")}</g><g id="lima">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="vp">{plaque("v1", 352, 420, 9)}{plaque("v2", 312, 500, 9)}{plaque("v3", 308, 580, 9)}{plaque("v4", 326, 650, 9)}</g>
  <path id="fd" d="M318 620 C330 680 345 700 352 712 C372 744 400 770 430 790" fill="none" stroke="none"/>
  <path id="saw" d="{ST}" fill="none" stroke="#4E545B" stroke-width="5" stroke-dasharray="14 16"/>
  <path id="cutx" d="M700 250 L748 298 M748 250 L700 298" stroke="#B4342A" stroke-width="10" stroke-linecap="round" fill="none"/>
  {lab("l-o", -112, 110, ["old vein graft:", "soft, crumbly", "atheroma"], (312, 500), "", frm=(20, 220))}
  {lab("l-d", -112, 760, ["debris into", "the coronary"], (380, 750), "bad", frm=(60, 770))}
  {lab("l-s", 800, 130, ["re-entry can", "injure a", "patent graft"], (724, 274), "bad", frm=(830, 240))}
  {lab("l-m", 730, 770, ["myocardial", "infarction"], cls="bad big", lh=54)}
""")

save(143, "Reoperative coronary surgery", "29.3", [
 Q("The question. The most common cause of operative mortality in patients undergoing reoperative coronary bypass surgery is which of the following?",
   "Most common cause of **operative mortality** in **reoperative** CABG:"),
 A("The correct answer is {reveal}A. {state}Myocardial infarction.",
   ["Myocardial infarction", "Refractory dysrhythmias", "Perioperative hemorrhage", "Sternal dehiscence", "Stroke"], 0,
   "Redo CABG: death is most often from **myocardial infarction**."),
 DIV,
 D("Three ways to an infarct",
   "{o}At a second operation, the old vein grafts are full of soft, crumbly atheroma. {d}Touch one, and debris runs down into the coronary artery. {s}Opening the chest again can injure a graft that still works, lying just behind the sternum. {p}And a heart with diseased grafts is hard to protect. {m}Each path ends in the same place: myocardial infarction, the commonest cause of operative death.",
   svg,
   [show("#v1, #v2, #v3, #v4", "o", pop=True, stagger=0.2, note="Old vein grafts hold friable atheroma."), show("#l-o", at=0.3),
    flow("#fd", "d", until="s", count=5, dur=1.6, color="#7A6520", r=7, note="Handling a diseased graft sends debris into the coronary artery."), show("#tr", at=1.0, opacity=0.45, dur=0.8), show("#l-d", at=0.8), hide("#l-o", dur=0.2),
    show("#saw", "s", dur=0.8, note="Sternal re-entry can injure a patent graft."), show("#cutx", at=1.2, pop=True), show("#tl", at=1.6, opacity=0.45, dur=0.8), show("#l-s", at=1.0),
    pulse("#vent", "p", times=2, scale=1.02, note="Myocardial protection is harder with diseased grafts."),
    show("#l-m", "m", pop=True, note="Myocardial infarction: the commonest cause of operative death in redo CABG."), hide("#l-d", dur=0.2)],
   hidden=["#saw", "#tr", "#tl", "#v1", "#v2", "#v3", "#v4", "#cutx", "#l-o", "#l-d", "#l-s", "#l-m"]),
 P("The other causes",
   "{a}Arrhythmias, bleeding, sternal dehiscence and stroke all occur. {b}But each causes fewer deaths than infarction.",
   [I("a", "Arrhythmia · bleeding · dehiscence · stroke"), I("b", "Each: **fewer deaths** than infarction")]),
 R("Take home. {a}In a redo, the danger is the old grafts. {answer}Myocardial infarction is the commonest cause of operative death.",
   [("a", "Old grafts: debris, injury, poor protection")],
   "A · **Myocardial infarction**"),
])
