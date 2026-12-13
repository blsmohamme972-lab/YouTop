from sb import *
from atlas import *

SAC = "M250 400 C130 540 220 860 540 950 C780 900 900 640 820 460 C770 360 560 320 420 330 C340 336 290 356 250 400 Z"
GY, GH = 240, 300
svg = SVG("-130 30 1090 990", ext(back=f'<path id="sac" d="{SAC}" fill="#B4342A" stroke="#7A1F18" stroke-width="5"/>') + f"""
  <path id="tear" d="M610 620 L626 650 L612 676 L630 704" fill="none" stroke="#3A0E0A" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
  <g id="ndl"><path d="M470 928 L330 1004" stroke="#4E545B" stroke-width="7" stroke-linecap="round"/><rect x="232" y="978" width="110" height="34" rx="6" transform="rotate(-28 330 1004)" fill="#FBF9F4" stroke="#767D86" stroke-width="4"/>
    <rect id="asp" x="238" y="984" width="98" height="22" rx="4" transform="rotate(-28 330 1004)" fill="#B4342A"/></g>
  {gauge("gb", -112, GY, 96, GH, "#C97868", "blood pressure", 0.7)}
  {lab("l-r", 800, 130, ["free wall", "rupture"], (624, 660), "bad", frm=(840, 180))}
  {lab("l-t", -112, 640, ["blood in the", "pericardium:", "tamponade"], cls="bad")}
  {lab("l-n", -112, 640, ["Pericardiocentesis:", "pressure relieved"], cls="good")}
  {lab("l-o", 780, 860, ["then the", "operating room"], cls="hl")}
""")
SQ = dict(svgOrigin="540 640", ease="power1.inOut")
save(154, "Complications of myocardial infarction", "31.4", [
 Q("The question. Seven days after a large anterior infarction: sudden chest pain and dyspnea. Echo shows a large pericardial effusion with clot. Heart rate 120, blood pressure 75 over 60. The next most appropriate intervention is which?",
   "Day 7 after anterior MI: **pericardial effusion with clot**, BP **75/60**. Next step:"),
 A("The correct answer is {reveal}C. {state}Pericardiocentesis.",
   ["Percutaneous coronary intervention", "Transfer to the operating room", "Pericardiocentesis", "Placement of a tube thoracostomy", "Placement of an IABP"], 2,
   "Free-wall rupture with tamponade: **pericardiocentesis** first."),
 DIV,
 D("Blood around the heart",
   "{r}The dead wall of the left ventricle tears. {t}Blood escapes into the pericardium and squeezes the heart: the chambers cannot fill, and the pressure falls. That is tamponade. {n}By this book, the next step is a needle from below the breastbone. It drains the blood, and the heart fills again. {o}That only buys time. The torn wall is then repaired in the operating room.",
   svg,
   [show("#tear", "r", pop=True, note="Rupture of the left ventricular free wall."), show("#l-r", at=0.2),
    show("#sac", "t", opacity=0.55, dur=1.2, note="Blood and clot in the pericardium: tamponade, 75 over 60, pulse 120."), to("#vent", at=0.8, scale=0.93, **SQ, dur=1.4), to("#gbf", at=0.8, attr=gset(GY, GH, 0.2), dur=1.6), show("#l-t", at=0.6),
    show("#ndl", "n", dur=0.5, note="Pericardiocentesis relieves the tamponade at once."), show("#asp", at=0.8, dur=1.0), to("#sac", at=1.0, opacity=0.14, dur=1.6), to("#vent", at=1.0, scale=1, **SQ, dur=1.6), to("#gbf", at=1.2, attr=gset(GY, GH, 0.62), dur=1.6),
    hide("#l-t", dur=0.2), show("#l-n", at=0.6),
    show("#l-o", "o", note="It only buys time: the wall must then be repaired in the operating room."), pulse("#tear", at=0.3, times=2, scale=1.2)],
   hidden=["#sac", "#tear", "#ndl", "#asp", "#l-r", "#l-t", "#l-n", "#l-o"]),
 WN("Why not the others? {a}PCI, a chest tube and a balloon pump do nothing for the tamponade. {b}The operating room comes next, once the pressure is relieved.",
    [W("a", "A, D, E · PCI, chest tube, IABP", "none relieves the **tamponade**"), W("b", "B · operating room", "the next step **after** drainage, in this book")]),
 R("Take home. {a}Shock with blood in the pericardium is tamponade. {answer}Pericardiocentesis first, then repair.",
   [("a", "Clot in the pericardium + shock: **tamponade**")],
   "C · **Pericardiocentesis**"),
])
