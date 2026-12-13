from sb import *
from atlas import *
from parts import axes, badge

CUR = "M180 220 L560 220 C600 222 620 240 640 300 C680 420 740 600 860 700"
svg = SVG("60 80 1180 860", axes(160, 760, 1020, 160, "years", "survival") + f"""
  <path id="cur" d="{CUR}" fill="none" stroke="#C0392B" stroke-width="8" stroke-linecap="round"/>
  <path id="sym" d="M580 180 L580 760" fill="none" stroke="#8F8A80" stroke-width="4" stroke-dasharray="12 10"/>
  <text id="tsym" class="s" x="590" y="170">symptoms begin</text>
  {badge("b-a", 640, 360, "angina: about 5 y", "#C3952E")}
  {badge("b-s", 700, 450, "syncope: about 3 y", "#D9733B")}
  {badge("b-f", 760, 540, "failure: about 2 y", "#C0392B")}
  {lab("l-q", 200, 300, ["years of a narrow valve,", "with no symptoms"], cls="good")}
""")

save(70, "When to replace a stenotic aortic valve", "70", [
 Q("The question. Which are indications for aortic valve replacement in aortic stenosis?", "**Aortic stenosis**: indications for AVR?"),
 A("The answers are {reveal}A, B and C. {state}Syncope, congestive heart failure and angina.",
   ["Syncope", "Congestive heart failure", "Angina", "Gradient 35 mm Hg, no symptoms"], [0, 1, 2], "**Syncope, failure, angina**."),
 DIV,
 D("The turning point",
   "{q}A narrowed aortic valve can be tolerated for years with no symptoms. {s}But once symptoms begin, survival falls fast. {a}With angina, the average survival is about five years; with syncope, about three; and with heart failure, about two. So any of these is a reason to replace the valve.",
   svg,
   [drw("#cur", "q", dur=1.2), show("#l-q", at=0.4),
    show("#sym", "s", dur=0.4), show("#tsym", at=0.2, note="Symptoms are the turning point."),
    show("#b-a", "a", pop=True, note="Average survival after symptoms begin."), show("#b-s", at=0.8, pop=True), show("#b-f", at=1.6, pop=True)],
   hidden=["#cur", "#sym", "#tsym", "#b-a", "#b-s", "#b-f", "#l-q"]),
 WN("{d}A gradient of thirty-five millimetres of mercury, without symptoms, is mild stenosis. It is followed, not operated on.",
    [W("d", "Gradient 35 mm Hg, no symptoms", "**Mild**: follow it.")]),
 R("Take home. {a}Angina, syncope, failure: replace the valve. {answer}A, B and C.",
   [("a", "**Symptoms** mean surgery")],
   "A, B, C"),
])
