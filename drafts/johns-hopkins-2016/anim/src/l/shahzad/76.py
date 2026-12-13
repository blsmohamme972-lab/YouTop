from sb import *
from atlas import *

LSVC = tube("M840 0 L840 380 C840 440 800 470 760 486", 60, "ven", "lsvc", cap="round")
svg = SVG("-190 -40 1160 1000", ext(back=LSVC) + f"""
  {tube("M330 40 C500 20 700 20 840 30", 40, "ven", "inn", cap="round")}
  <path id="cs" d="M760 486 C770 570 600 630 450 630 C400 626 362 600 338 570" fill="none" stroke="#3F4D94" stroke-width="34" stroke-dasharray="20 12" stroke-linecap="round"/>
  <path id="fl" d="M840 0 L840 380 C840 440 800 470 760 486 C770 570 600 630 450 630 C400 626 362 600 338 570" fill="none" stroke="none"/>
  {lab("l-l", -170, 120, ["A left superior", "vena cava", "persists"], (840, 200), "hl", frm=(60, 130))}
  {lab("l-i", -170, 120, ["The bridging", "innominate vein", "is often absent"], cls="")}
  {lab("l-c", -170, 760, ["It drains into the", "coronary sinus: huge,", "full of blood"], (450, 630), "bad", frm=(60, 770))}
""")

save(76, "Left superior vena cava", "76", [
 Q("The question. On opening the right atrium, a large amount of blood pours from a very enlarged coronary sinus. What do you suspect?",
   "Opening the right atrium: **lots of blood** from a **huge coronary sinus**. Suspect"),
 A("The correct answer is {reveal}B. {state}A left superior vena cava.",
   ["Partial anomalous pulmonary venous drainage", "Left superior vena cava", "Unroofed coronary sinus", "Unrecognised ASD", "Inadequate drainage from bicaval cannulation"], 1,
   "Big coronary sinus: a **left SVC**."),
 DIV,
 D("A second superior vena cava",
   "{l}Sometimes the left superior vena cava persists. It runs down behind the left atrial appendage. {i}Often the innominate vein, which would join it to the right side, is absent. {c}It empties into the coronary sinus, which becomes huge, and floods the opened right atrium with blood. It is harmless, but it must be cannulated or controlled for work inside the heart.",
   svg,
   [pulse("#lsvc", "l", times=2, scale=1.02, note="Persistent left SVC: passes behind the left atrial appendage."), show("#l-l", at=0.3),
    hide("#inn", "i", dur=0.8, note="Associated with an absent innominate (brachiocephalic) vein."), hide("#l-l", dur=0.2), show("#l-i", at=0.3),
    show("#cs", "c", dur=0.8, note="Drainage to the coronary sinus: a dilated sinus; cannulate or snare it."), flow("#fl", at=0.6, count=6, dur=2.4, color="#3F4D94", r=9), show("#l-c", at=0.4)],
   hidden=["#cs", "#l-l", "#l-i", "#l-c"]),
 P("When it is not benign",
   "{a}Occasionally the vein enters the left atrium instead, through an unroofed coronary sinus. {b}That is a right-to-left shunt, and a type of atrial septal defect, with mild cyanosis.",
   [I("a", "Into the **left atrium**: unroofed coronary sinus"), I("b", "Right-to-left shunt, **mild cyanosis**", tone="bad", icon="alert")]),
 R("Take home. {a}Blood pouring from a giant sinus means another vein drains into it. {answer}Suspect a left superior vena cava.",
   [("a", "Dilated CS → **left SVC**")],
   "B · **Left superior vena cava**"),
])
