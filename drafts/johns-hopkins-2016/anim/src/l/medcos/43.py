from sb import *
from atlas import *

svg = SVG("60 60 1180 900", DEFS + root() + f"""
  <g id="mem"><path d="M372 720 L470 712" stroke="#8C7A46" stroke-width="14" stroke-linecap="round"/><path d="M372 720 L470 712" stroke="#F1E6CB" stroke-width="7" stroke-linecap="round"/><path d="M536 724 L500 722" stroke="#8C7A46" stroke-width="12" stroke-linecap="round"/></g>
  <path id="ap" d="M450 160 L450 600 L452 690" fill="none" stroke="#2F7D5B" stroke-width="8" stroke-dasharray="18 14" stroke-linecap="round"/>
  <path id="my" d="M372 740 L330 760 L330 840 L374 860 Z" fill="{RED}"/>
  {lab("l-m", 760, 560, ["a fibromuscular", "membrane just below", "the aortic valve"], (420, 716), "bad")}
  {lab("l-a", 760, 160, ["reached through the", "aorta and the valve"], (450, 300), "good")}
  {lab("l-y", 760, 800, ["add a septal myectomy:", "fewer recurrences"], (346, 800), "good")}
""")

save(43, "Subaortic stenosis", "43", [
 Q("The question. Which statements about subvalvular aortic stenosis are true?", "**Subaortic stenosis**: which are true?"),
 A("The answers are {reveal}C and D. {state}The membrane is reached through the aorta and the aortic valve, and a myectomy lowers recurrence.",
   ["Most present in early infancy with failure", "An ejection click is specific", "Approached via the aorta and aortic valve", "Septal myectomy decreases recurrence"], [2, 3], "**C** and **D**."),
 DIV,
 D("A shelf below the valve",
   "{m}Discrete subaortic stenosis is usually a fibromuscular membrane, just below the aortic valve. {a}The surgeon reaches it through the aorta, working through the valve, and cuts it out. {y}Adding a septal myectomy lowers the rate of recurrence.",
   svg,
   [show("#mem", "m", dur=0.6, note="A discrete subaortic membrane."), show("#l-m", at=0.4),
    drw("#ap", "a", dur=1.2, note="Transaortic approach through the valve."), show("#l-a", at=0.6), hide("#mem", at=1.6, dur=0.6),
    show("#my", "y", dur=0.8, note="Septal myectomy reduces recurrence."), show("#l-y", at=0.5)],
   hidden=["#mem", "#ap", "#my", "#l-m", "#l-a", "#l-y"]),
 WN("{a}It seldom presents in infancy; it appears later in childhood and progresses. {b}An ejection click belongs to valvar stenosis, not subaortic.",
    [W("a", "Early infancy, failure", "Usually **later childhood**."), W("b", "Ejection click", "A sign of **valvar** stenosis.")]),
 R("Take home. {a}Through the valve to the shelf, and trim the septum too. {answer}C and D.",
   [("a", "Resect via the aorta, **add a myectomy**")],
   "C, D"),
])
