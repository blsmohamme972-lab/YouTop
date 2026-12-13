from sb import *
from atlas import *
from parts import badge

svg = SVG("100 30 1200 940", heart("tof") + f"""
  <path id="fp" d="M340 680 C380 600 430 500 460 420 C490 350 530 300 566 270 C620 268 700 262 790 248" fill="none" stroke="none"/>
  <path id="fa" d="M340 680 C400 620 460 560 510 520 C540 480 520 440 506 406 C470 360 432 330 432 296 C440 200 520 140 612 160" fill="none" stroke="none"/>
  {lab("l-v", 900, 560, ["large VSD: one", "pressure in both", "ventricles"], (500, 528), "")}
  {lab("l-s", 900, 330, ["the outflow narrowing", "sets the resistance"], (500, 360), "bad")}
  {badge("b-m", 860, 820, "mild: pink tet", "#2F7D5B")}
  {badge("b-s", 860, 820, "severe: deep cyanosis", "#2D6CB0")}
""")

save(26, "What drives tetralogy", "26", [
 Q("The question. What has the greatest impact on the physiology of tetralogy of Fallot?", "What drives the **physiology** of tetralogy?"),
 A("The answer is {reveal}C. {state}The degree of pulmonary stenosis.", ["Size of the ASD", "Size of the VSD", "Degree of pulmonary stenosis", "Amount of aortic overriding"], 2,
   "Degree of **pulmonary stenosis**."),
 DIV,
 D("The narrowing decides",
   "{v}The defect is large, so both ventricles share one pressure. {s}Where the blood goes then depends on the resistance to flow into the lungs: the outflow narrowing. {m}If it is mild, most of the blood reaches the lungs, and the child stays pink: a pink tet. {b}If it is severe, blue blood is pushed across the defect into the aorta, and the child is deeply cyanosed.",
   svg,
   [show("#l-v", "v", at=0.2), pulse("#vsd", at=0.3, times=2, scale=1.06, note="Non-restrictive VSD: equal ventricular pressures."),
    show("#l-s", "s", at=0.2, note="RVOT obstruction sets the resistance to lung flow."), pulse("#pa", at=0.4, times=2, scale=1.06),
    flow("#fp", "m", count=8, dur=2.0, color="#2D6CB0", r=8, note="Mild stenosis: lung flow, a pink tet."), show("#b-m", at=0.4, pop=True),
    hide("#b-m", "b", dur=0.2), flow("#fa", at=0.2, count=8, dur=2.0, color="#2D6CB0", r=8, note="Severe stenosis: right-to-left into the aorta, cyanosis."), show("#b-s", at=0.4, pop=True)],
   hidden=["#l-v", "#l-s", "#b-m", "#b-s"]),
 WN("{a}The size of the defects, and the amount of overriding, change the picture much less.",
    [W("a", "ASD, VSD size, overriding", "Change the picture **much less**.")]),
 R("Take home. {a}One pressure, two outlets: the narrowing chooses. {answer}The degree of pulmonary stenosis.",
   [("a", "Mild: **pink**; severe: **blue**")],
   "C · **Pulmonary stenosis**"),
])
