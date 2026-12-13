from sb import *
from atlas import *
from parts import cor_tri

svg = SVG("-190 60 1100 900", cor_tri() + f"""
  <path id="f1" d="M854 326 L770 344 C720 350 680 370 662 408 L660 440 C650 480 630 520 620 580" fill="none" stroke="none"/>
  <path id="f2" d="M854 412 L776 404 C730 396 690 396 664 408 L660 440 C650 480 630 520 620 580" fill="none" stroke="none"/>
  {lab("l-m", -170, 150, ["Cor triatriatum:", "a membrane divides", "the left atrium"], (610, 402), "hl", frm=(110, 200))}
  {lab("l-u", -170, 150, ["Above: the", "pulmonary veins.", "Below: the", "mitral valve"], cls="")}
  {lab("l-o", -170, 700, ["A small opening:", "the veins are", "obstructed"], (661, 411), "bad", frm=(60, 720))}
""")

save(380, "Cor triatriatum", "80.1", [
 Q("The question. Which is not associated with subdivided left atrium?",
   "Which is **not** associated with **subdivided left atrium**?"),
 A("The correct answer is {reveal}E. {state}Pulmonary stenosis.",
   ["VSD", "Partial atrioventricular septal defect", "Tetralogy of Fallot", "Left superior vena cava", "Pulmonary stenosis"], 4,
   "**Pulmonary stenosis** is not an association of cor triatriatum."),
 DIV,
 D("A third atrium",
   "{m}In a subdivided left atrium, also called cor triatriatum, a membrane divides the atrium in two. {u}The upper chamber receives the pulmonary veins. The lower one leads to the mitral valve. Blood must pass through an opening in the membrane. {o}The smaller the opening, the more the veins are obstructed.",
   svg,
   [show("#mem", "m", pop=True, note="Cor triatriatum sinister: a membrane across the left atrium."), show("#l-m", at=0.3),
    flow("#f1", "u", count=5, dur=2.2, color="#C0392B", r=8, note="Pulmonary venous blood reaches the mitral valve only through the opening."), flow("#f2", at=0.5, count=5, dur=2.2, color="#C0392B", r=8), hide("#l-m", dur=0.2), show("#l-u", at=0.3),
    show("#up", "o", opacity=0.8, dur=1.0, note="The size of the opening decides the degree of pulmonary venous obstruction."), show("#l-o", at=0.3), pulse("#pvs", at=0.5, times=2, scale=1.04)],
   hidden=["#mem", "#up", "#way", "#l-m", "#l-u", "#l-o"]),
 P("What comes with it",
   "{a}A ventricular septal defect. {b}A partial atrioventricular septal defect. {c}Tetralogy of Fallot. {d}A left superior vena cava, and anomalous pulmonary veins. {e}But not pulmonary stenosis.",
   [I("a", "**VSD**", icon="check"), I("b", "Partial **AV septal defect**", icon="check"), I("c", "**Tetralogy** of Fallot", icon="check"), I("d", "**Left SVC**, anomalous pulmonary veins", icon="check"),
    I("e", "Pulmonary stenosis: **not** associated", tone="bad", icon="cross")]),
 R("Take home. {a}A membrane between the pulmonary veins and the mitral valve. {answer}Pulmonary stenosis is not one of its associations.",
   [("a", "Cor triatriatum: a **membrane** in the left atrium")],
   "E · **Pulmonary stenosis**"),
])
