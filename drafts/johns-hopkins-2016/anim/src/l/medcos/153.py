from sb import *
from atlas import *

def ring(ident, cx, cy, name):
    return (f'<g id="{ident}"><ellipse cx="{cx}" cy="{cy}" rx="170" ry="140" fill="#F6E3D6" stroke="#B0805E" stroke-width="6"/>'
            f'<text class="s" x="{cx}" y="{cy + 10}" text-anchor="middle">{name}</text></g>')
def kent(ident, x, y):
    return f'<g id="{ident}"><path d="M{x - 26} {y - 26} L{x + 26} {y + 26}" stroke="#C0392B" stroke-width="16" stroke-linecap="round"/></g>'
svg = SVG("-140 120 1480 780", ring("mv", 380, 470, "mitral") + ring("tv", 760, 470, "tricuspid") + f"""
  <path id="cs" d="M230 560 C300 660 480 680 560 600" fill="none" stroke="#2D6CB0" stroke-width="14" stroke-linecap="round"/>
  <path id="ra" d="M1120 240 C1040 260 960 300 920 360" fill="none" stroke="#565A61" stroke-width="8" stroke-linecap="round"/>
  {kent("kl", 212, 450)}{kent("kr", 928, 450)}{kent("ks", 570, 470)}
  {lab("l-l", 0, 200, ["earliest at the coronary", "sinus: left free wall"], (212, 440), "bad")}
  {lab("l-r", 1200, 200, ["earliest at the right", "atrium: right free wall"], (928, 440), "bad", anchor="end")}
  {lab("l-s", 430, 780, ["neither bundle branch block", "lengthens VA: septal"], (570, 490), "good")}
""")

save(153, "Finding the extra pathway", "153", [
 Q("The question. A twenty-nine-year-old with supraventricular tachycardia is thought to have Wolff-Parkinson-White syndrome. Which statements are true?", "**WPW** at EP study: which are true?"),
 A("The answers are {reveal}B and E. {state}Pace at twice the diastolic threshold; and if neither bundle branch block lengthens the VA interval, the pathway is septal.",
   ["Catheters at RA, His, RV and CS required", "Pace at twice diastolic threshold", "CS earliest: right free wall", "Atrial catheter earliest: left free wall", "No BBB lengthens VA: septal"], [1, 4], "**B** and **E**."),
 DIV,
 D("Where the atrium fires first",
   "{c}If the coronary sinus catheter, along the mitral ring, records the earliest atrial activity during the tachycardia, the pathway is in the left free wall. {r}If the right atrial catheter is first, it is in the right free wall. {s}And if neither left nor right bundle branch block lengthens the VA interval, the pathway lies in the septum.",
   svg,
   [show("#mv", "c", dur=0.4), show("#tv", at=0.2, dur=0.4), drw("#cs", at=0.6, dur=1.0), show("#kl", at=1.4, pop=True, note="Coronary sinus first: left free wall."), show("#l-l", at=0.4),
    drw("#ra", "r", dur=0.8), show("#kr", at=0.8, pop=True, note="Right atrium first: right free wall."), show("#l-r", at=0.4),
    show("#ks", "s", pop=True, note="Septal."), pulse("#ks", at=0.5, times=2, scale=1.2), show("#l-s", at=0.4)],
   hidden=["#mv", "#tv", "#cs", "#ra", "#kl", "#kr", "#ks", "#l-l", "#l-r", "#l-s"]),
 P("The pacing itself",
   "{p}The stimuli are given at twice the diastolic threshold, strong enough to capture every time. {a}In the book, all four catheters are not obligatory.",
   [I("p", "Twice the diastolic threshold", "reliable capture", "good"), I("a", "Four catheters", "not obligatory", "neutral")]),
 WN("{x}Statements C and D swap the sides: the coronary sinus points left, the right atrium points right.",
    [W("x", "CS: right; atrium: left", "The **reverse** is true.")]),
 R("Take home. {a}Coronary sinus first: left. Right atrium first: right. Neither block helps: septum. {answer}B and E.",
   [("a", "**CS** = left, **RA** = right, no BBB effect = **septum**")],
   "B, E"),
])
