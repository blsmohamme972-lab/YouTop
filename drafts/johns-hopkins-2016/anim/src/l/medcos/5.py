from sb import *
from atlas import *

TOR = "M330 120 C270 200 236 360 246 560 C256 720 300 840 340 900 L660 900 C700 840 744 720 754 560 C764 360 730 200 670 120 Z"
INC = lambda i, d, c, w=12: f'<path id="{i}" d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
svg = SVG("120 60 1160 880", f"""
  <path d="{TOR}" fill="#F4E1D2" stroke="#C08A7F" stroke-width="5"/>
  <path d="M440 120 C430 90 430 70 440 60 L560 60 C570 70 570 90 560 120" fill="#F4E1D2" stroke="#C08A7F" stroke-width="5"/>
  <path d="M300 200 C380 190 440 200 490 214 M510 214 C560 200 620 190 700 200" fill="none" stroke="#C08A7F" stroke-width="5"/>
  <circle cx="380" cy="430" r="9" fill="#C08A7F"/><circle cx="620" cy="430" r="9" fill="#C08A7F"/>
  <g transform="translate(330 280) scale(.42)" opacity=".55">{ext()}</g>
  {INC("lat", "M640 480 C580 520 470 520 420 480", "#C0392B")}
  {INC("rat", "M400 480 C380 500 330 490 290 460", "#8F8A80")}
  {INC("clam", "M690 470 C600 520 400 520 310 470", "#8F8A80")}
  {INC("sub", "M480 610 L520 680", "#8F8A80")}
  {INC("ms", "M500 210 L500 600", "#2F7D5B", 14)}
  {lab("l-e", 790, 150, ["left anterior thoracotomy:", "for resuscitation in the", "emergency department"], (640, 480), "hl", frm=(784, 144))}
  {lab("l-o", 790, 150, ["right: only the right side;", "both sides: a big, painful", "wound; subxiphoid: to", "drain, not to repair"], cls="")}
  {lab("l-m", 790, 150, ["median sternotomy: every", "chamber, the great", "vessels, the coronaries,", "and bypass if needed"], (500, 400), "good", frm=(784, 144))}
""")

save(5, "Incision for a cardiac wound", "5", [
 Q("The question. In the operating room, which incision is most useful for a penetrating cardiac injury?", "In theatre, the **best incision** for a penetrating cardiac injury?"),
 A("The answer is {reveal}D. {state}Median sternotomy.",
   ["Left anterior thoracotomy", "Right anterior thoracotomy", "Bilateral anterior thoracotomy", "Median sternotomy", "Subxiphoid"], 3, "**Median sternotomy**."),
 DIV,
 D("Opening onto the whole heart",
   "{e}A left anterior thoracotomy is the incision for resuscitation in the emergency department, but it shows the right side of the heart poorly. {o}A right thoracotomy reaches only the right side. Both sides together give wide access, at the price of a large, painful wound. A subxiphoid window drains blood; it does not repair. {m}In the operating room, a median sternotomy exposes every chamber, the great vessels and the coronary arteries, and allows cardiopulmonary bypass.",
   svg,
   [drw("#lat", "e", dur=1.0, note="Left anterior thoracotomy: ED resuscitation."), show("#l-e", at=0.4),
    drw("#rat", "o", dur=0.8), drw("#clam", at=0.8, dur=1.0), drw("#sub", at=1.8, dur=0.5, note="Right, clamshell, subxiphoid: limited or for drainage."), hide("#l-e", dur=0.2), show("#l-o", at=0.3),
    to("#lat, #rat, #clam, #sub", "m", opacity=0.25, dur=0.6), drw("#ms", at=0.4, dur=1.4, note="Median sternotomy: whole heart, great vessels, bypass."), hide("#l-o", dur=0.2), show("#l-m", at=0.3)],
   hidden=["#l-e", "#l-o", "#l-m"]),
 WN("{a}The left thoracotomy belongs to the emergency room. {b}The right reaches only the right heart. {e}And the subxiphoid window is for diagnosis or drainage.",
    [W("a", "Left anterior thoracotomy", "For **ED resuscitation**; poor right-side view."), W("b", "Right anterior thoracotomy", "Right side **only**."), W("e", "Subxiphoid", "To **drain**, not to repair.")]),
 R("Take home. {a}The emergency room opens the left chest. {answer}The operating room opens the sternum.",
   [("a", "ED: **left thoracotomy** · OR: sternotomy")],
   "D · **Median sternotomy**"),
])
