from sb import *
from atlas import *

svg = SVG("100 30 1200 940", heart("dorv") + f"""
  <path id="fa" d="M640 640 C580 600 530 560 500 530 C470 500 440 470 428 420 C430 340 470 220 560 160" fill="none" stroke="none"/>
  {lab("l-b", 900, 300, ["both great arteries", "arise from the right", "ventricle"], (440, 420), "bad")}
  {lab("l-v", 900, 560, ["the VSD is the left", "ventricle's only outlet"], (500, 528), "")}
""")

save(30, "Double-outlet right ventricle", "30", [
 Q("The question. Which statements about double-outlet right ventricle are true?", "**DORV**: which statements are true?"),
 A("The answers are {reveal}A, C and D. {state}A VSD is usually present; a subaortic VSD usually comes with pulmonary stenosis; and the Taussig-Bing heart behaves like transposition.",
   ["A VSD is usually present", "Taussig-Bing: the VSD is usually noncommitted", "Subaortic VSD: usually pulmonary stenosis", "Taussig-Bing mimics transposition with VSD"], [0, 2, 3],
   "**A, C, D**."),
 DIV,
 D("Both from the right",
   "{b}In double-outlet right ventricle, both great arteries arise from the right ventricle. {v}So the left ventricle's only outlet is the ventricular septal defect, which is almost always present.",
   svg,
   [show("#l-b", "b", at=0.2), pulse("#ao", at=0.3, times=2, scale=1.02, note="Both great arteries from the RV."),
    pulse("#vsd", "v", times=2, scale=1.06, note="The VSD: the LV's only outlet."), show("#l-v", at=0.3), flow("#fa", at=0.6, count=7, dur=2.0, color="#C0392B", r=8)],
   hidden=["#l-b", "#l-v"]),
 CMP("Where the hole lies",
   "{a}With the defect under the aorta, there is usually pulmonary stenosis, and it looks like tetralogy. {p}With the defect under the pulmonary artery, the Taussig-Bing heart, red blood streams to the lungs and blue to the body, as in transposition.",
   SIDE("a", "Subaortic VSD", "good", ["LV blood → aorta", "Usually **pulmonary stenosis**", "Like **tetralogy**"]),
   SIDE("p", "Subpulmonary VSD (Taussig-Bing)", "bad", ["LV blood → pulmonary artery", "Blue blood → aorta", "Like **transposition** + VSD"])),
 WN("{b}In the Taussig-Bing heart the defect is subpulmonary, not noncommitted.",
    [W("b", "Taussig-Bing: noncommitted VSD", "It is **subpulmonary**.")]),
 R("Take home. {a}The hole's position sets the picture. {answer}A, C and D.",
   [("a", "Subaortic: **tetralogy-like**; subpulmonary: **TGA-like**")],
   "A, C, D"),
])
