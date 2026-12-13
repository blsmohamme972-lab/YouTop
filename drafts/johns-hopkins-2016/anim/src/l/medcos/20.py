from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="hb" d="M404 520 C420 570 450 600 500 604 C540 606 560 600 580 590" fill="none" stroke="#E0A92C" stroke-width="9" stroke-linecap="round"/>
  <g id="vp"><path {PATCH} d="M454 524 L476 524 L476 592 L454 592 Z"/><path {STITCH} d="M450 526 L450 590"/></g>
  {lab("l-p", 130, 300, ["perimembranous: at the", "membranous septum, by", "the tricuspid valve"], (470, 540), "", anchor="end", frm=(150, 288))}
  {lab("l-b", 130, 700, ["conduction bundle:", "the posteroinferior rim"], (480, 603), "hl", anchor="end", frm=(150, 690))}
  {lab("l-s", 870, 560, ["sutures kept away", "from that edge"], (452, 560), "good")}
  {badge("b-c", 700, 60, "isolated VSD: the commonest defect", "#2F7D5B")}
""")

save(20, "Facts about VSDs", "20", [
 Q("The question. Which statements about ventricular septal defects are correct?", "**VSDs**: which statements are correct?"),
 A("The answers are {reveal}A, C and D. {state}Perimembranous defects lie by the tricuspid valve; an isolated VSD is the commonest defect; and the bundle runs on the posteroinferior rim.",
   ["Perimembranous: membranous septum, near the tricuspid commissure", "Muscular: muscle on three sides, valve annuli above", "Isolated VSD: the commonest congenital defect", "The bundle runs along the posteroinferior rim"], [0, 2, 3],
   "**A, C, D**."),
 DIV,
 D("The defect and the bundle",
   "{p}A perimembranous defect lies at the membranous septum, close to the tricuspid valve. {c}In its isolated form, a ventricular septal defect is the commonest congenital heart defect. {b}The conduction bundle runs along the posteroinferior rim of the defect. {s}So the sutures of the patch are kept away from that edge.",
   svg,
   [show("#h-vsd", "p", pop=True, note="Perimembranous VSD, near the tricuspid valve."), show("#l-p", at=0.3),
    show("#b-c", "c", pop=True, note="Isolated VSD: the commonest congenital heart defect."),
    drw("#hb", "b", dur=1.2, note="The bundle along the posteroinferior rim."), show("#l-b", at=0.6),
    show("#vp", "s", dur=0.6, note="Patch sutures placed away from the bundle."), show("#l-s", at=0.4)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#hb", "#vp", "#l-p", "#l-b", "#l-s", "#b-c"]),
 WN("{b}A muscular defect has muscle on all sides. A defect with the aortic and pulmonary valves above it is a doubly committed, subarterial defect.",
    [W("b", "Muscle on three sides, valves above", "That is **doubly committed**; muscular has muscle **all round**.")]),
 R("Take home. {a}By the tricuspid valve, the bundle below, the commonest defect. {answer}A, C and D.",
   [("a", "Bundle on the **posteroinferior rim**")],
   "A, C, D"),
])
