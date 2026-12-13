from sb import *
from atlas import *

svg = SVG("100 30 1200 940", heart("dorv") + f"""
  <g id="tun"><path {PATCH} d="M462 560 C440 520 430 470 424 430 L452 430 C460 470 478 510 504 546 Z"/><path {STITCH} d="M466 554 C446 516 436 470 430 436"/></g>
  <path id="ft" d="M640 640 C580 600 530 570 490 545 C460 520 446 480 440 440 C440 340 470 220 560 160" fill="none" stroke="none"/>
  {lab("l-t", 900, 420, ["a tunnel from the VSD", "to the aorta: the left", "ventricle ejects there"], (452, 500), "good")}
""")

save(31, "Repairing DORV", "31", [
 Q("The question. Which statements about the repair of double-outlet right ventricle are true?", "**DORV repair**: which are true?"),
 A("The answers are {reveal}A, B and D. {state}A tunnel to the committed artery; for Taussig-Bing, a tunnel or a patch with an arterial switch; and a Fontan for some remote defects.",
   ["Subaortic or doubly committed: tunnel repair", "Taussig-Bing: tunnel, or patch plus arterial switch", "Mortality highest with a subaortic VSD", "Some noncommitted VSDs need a Fontan"], [0, 1, 3],
   "**A, B, D**."),
 DIV,
 D("A tunnel to the aorta",
   "{t}With a subaortic or doubly committed defect, a tunnel is built inside the ventricle, from the defect to the aorta. {f}Then the left ventricle ejects through the aorta.",
   svg,
   [show("#tun", "t", dur=0.8, note="Intraventricular tunnel: VSD to aorta."), show("#l-t", at=0.6),
    flow("#ft", "f", count=7, dur=2.0, color="#C0392B", r=8, note="LV output routed to the aorta.")],
   hidden=["#tun", "#l-t"]),
 TB("Repair by the hole's position",
   "{s}Subaortic: a tunnel. {p}Taussig-Bing: a tunnel, or a straight patch to the pulmonary artery with an arterial switch. {n}A noncommitted defect, far from both arteries, may need a modified Fontan.",
   ["VSD", "Repair"],
   [ROW(["Subaortic, doubly committed", "Intraventricular tunnel"], "s", hi=True), ROW(["Subpulmonary (Taussig-Bing)", "Tunnel, or patch + arterial switch"], "p"), ROW(["Noncommitted", "Some: modified Fontan"], "n")]),
 WN("{c}Mortality is lowest, not highest, with a subaortic defect: that is the simplest repair.",
    [W("c", "Mortality highest with subaortic VSD", "It is the **simplest** repair.")]),
 R("Take home. {a}Tunnel to the near artery, switch when needed, Fontan when too far. {answer}A, B and D.",
   [("a", "Tunnel, **switch**, or Fontan")],
   "A, B, D"),
])
