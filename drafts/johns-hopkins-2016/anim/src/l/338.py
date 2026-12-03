from sb import *
from atlas import *

svg = SVG("-110 40 1030 950", f"""
  {DEFS}{heart("dorv")}
  <path id="fa" fill="none" stroke="none" d="M400 720 C420 600 424 500 424 430 C430 330 440 220 560 172 C660 150 730 240 742 380"/>
  <path id="fp" fill="none" stroke="none" d="M430 720 C452 600 470 470 478 404 C486 350 520 308 566 270 L780 248"/>
  <g id="pinch"><path class="accent" d="M446 446 L468 438 L462 462 Z"/><path class="accent" d="M510 452 L488 444 L494 468 Z"/></g>
  <g id="l-s"><path class="lead" d="M452 450 L60 450"/><circle class="dot" cx="60" cy="450" r="5"/><text class="s" x="48" y="412" text-anchor="end">infundibular</text><text class="s" x="48" y="444" text-anchor="end">septum pushed</text><text class="s" x="48" y="476" text-anchor="end">forward</text></g>
  <g id="l-c"><text class="bad big" x="-96" y="860">Cyanosis</text><text class="s" x="-96" y="900">the Fallot type</text></g>
""")

save(338, "Double outlet right ventricle", "71.3", [
 Q("The question. Which is true regarding the clinical features of double outlet right ventricle?",
   "Which is true regarding **clinical features of DORV**?"),
 A("The correct answer is {reveal}A. {state}Anterior deviation of the infundibular septum with a subaortic defect presents with cyanosis.",
   ["Anterior deviation of the infundibular septum and a subaortic VSD presents with cyanosis", "Clinical presentation of a subpulmonary VSD is usually congestive heart failure",
    "Subpulmonary VSDs are associated with arch hypoplasia in less than 10 percent", "A doubly committed VSD almost always presents with cyanosis", "A remote VSD presents with cyanosis due to the distance from the PA"], 0,
   "Anterior deviation + subaortic VSD: **cyanosis**."),
 DIV,
 D("The Fallot type",
   "{d}Both arteries leave the right ventricle, and the defect lies under the aorta. {s}When the infundibular septum is pushed forward, it narrows the way to the lungs. {c}Less blood reaches the lungs, more blue blood enters the aorta: the child is cyanotic, as in tetralogy.",
   svg,
   [flow("#fa", "d", until="s", count=4, dur=2.4, color="#FBF9F4", r=8, note="DORV with a subaortic VSD."), flow("#fp", at=0.3, until="s", count=4, dur=2.4, color="#FBF9F4", r=8), pulse("#vsd", at=1.2),
    to("#rv", "s", attr={"d": RV_DORV_F}, dur=1.4, note="Anterior deviation of the infundibular septum narrows the pulmonary outflow."), show("#pinch", at=0.8, pop=True), show("#l-s", at=0.4),
    flow("#fa", "c", count=7, dur=2.2, color="#7F92D6", r=9, note="Reduced pulmonary flow, blue blood to the aorta: cyanosis."), flow("#fp", at=0.4, count=2, dur=3.0, color="#FBF9F4", r=7),
    to("#ao .body, #neck .body", at=0.8, stroke="#B07A9E", dur=1.4), to("#ao .hi, #neck .hi", at=0.8, stroke="#C9A0C4", dur=1.4), to("#ao .dk, #neck .dk", at=0.8, stroke="#8E5C80", dur=1.4), show("#l-c", at=1.0)],
   hidden=["#pinch", "#l-s", "#l-c"]),
 TB("Presentation follows the anatomy",
    "{a}A subaortic defect with no pulmonary stenosis: high lung flow, heart failure. {b}With pulmonary stenosis: cyanosis. {c}A subpulmonary defect, the Taussig Bing heart: cyanosis and failure together, and arch obstruction is common. {d}Doubly committed or remote defects depend on pulmonary stenosis, not on distance.",
    ["VSD", "Presents with"],
    [ROW(["Subaortic, no PS", "Heart failure"], "a"), ROW(["Subaortic + PS (Fallot type)", "**Cyanosis**"], "b", hi=True),
     ROW(["Subpulmonary (Taussig-Bing)", "Cyanosis + failure; arch obstruction common"], "c"), ROW(["Doubly committed, remote", "Depends on PS"], "d")]),
 R("Take home. {a}Narrow the road to the lungs, and the child turns blue. {answer}Anterior deviation of the infundibular septum with a subaortic defect presents with cyanosis.",
   [("a", "Subaortic VSD **plus** pulmonary stenosis = Fallot type")],
   "A · **Cyanosis**"),
])
