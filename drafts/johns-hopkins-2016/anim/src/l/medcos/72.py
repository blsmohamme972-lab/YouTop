from sb import *
from atlas import *
from h4 import h4
from parts import af

svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="mvt"><path d="M540 470 L780 470" stroke="#7A6520" stroke-width="16" stroke-linecap="round" stroke-dasharray="80 30"/></g>
  <ellipse id="clot" cx="740" cy="300" rx="34" ry="24" fill="#7B2D26" stroke="#3E1410" stroke-width="3"/>
  <path id="emb" d="M740 300 C760 220 780 140 800 40" fill="none" stroke="none"/>
  <g id="veg"><circle cx="600" cy="560" r="16" fill="#E6D57A" stroke="#7A6520" stroke-width="3"/><circle cx="618" cy="578" r="10" fill="#E6D57A" stroke="#7A6520" stroke-width="3"/></g>
  <path id="af" d="{af(-180, 860, 300, 10)}" fill="none" stroke="#25282D" stroke-width="4"/>
  {lab("l-e", 870, 70, ["clot in the left atrium:", "systemic embolism"], (740, 300), "bad")}
  {lab("l-v", 870, 600, ["infective endocarditis", "on the valve"], (606, 566), "bad")}
  {lab("l-f", 130, 760, ["new atrial fibrillation"], cls="bad", anchor="end")}
  {lab("l-p", 870, 196, ["back pressure: worsening", "pulmonary hypertension"], (900, 310), "bad")}
""")

save(72, "Mitral stenosis: reasons to operate", "72", [
 Q("The question. Which may be indications for operation in mitral stenosis?", "**Mitral stenosis**: indications for operation?"),
 A("The answers are {reveal}A, B, C and D. {state}Embolism, endocarditis, new atrial fibrillation and worsening pulmonary hypertension.",
   ["Systemic embolization", "Infective endocarditis", "Onset of atrial fibrillation", "Worsening pulmonary hypertension"], [0, 1, 2, 3], "**All four**."),
 DIV,
 D("Complications, not only symptoms",
   "{f}A tight mitral valve stretches the left atrium, and atrial fibrillation begins. {e}Blood pools, a clot forms, and it can embolize to the brain or a limb. {v}The damaged valve can be infected. {p}And the back pressure raises the pressure in the lungs. Each of these is a reason to operate.",
   svg,
   [show("#mvt", "f", dur=0.6), drw("#af", at=0.4, dur=1.4, note="Onset of atrial fibrillation."), show("#l-f", at=0.8),
    show("#clot", "e", pop=True), flow("#emb", at=0.6, count=3, dur=1.4, color="#7B2D26", r=10, note="Left atrial thrombus: systemic embolization."), show("#l-e", at=0.6),
    show("#veg", "v", pop=True, note="Infective endocarditis."), show("#l-v", at=0.4),
    pulse("#pvs", "p", times=3, scale=1.06, note="Worsening pulmonary hypertension."), show("#l-p", at=0.4)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#mvt", "#clot", "#veg", "#af", "#l-e", "#l-v", "#l-f", "#l-p"]),
 P("Four reasons to operate",
   "{a}Systemic embolization. {b}Infective endocarditis. {c}The onset of atrial fibrillation. {d}Worsening pulmonary hypertension. All four mark advancing disease.",
   [I("a", "Systemic embolization", "", "bad"), I("b", "Infective endocarditis", "", "bad"), I("c", "New atrial fibrillation", "clot risk rises", "bad"), I("d", "Worsening pulmonary hypertension", "", "bad")]),
 R("Take home. {a}In mitral stenosis, complications are indications. {answer}A, B, C and D.",
   [("a", "**Complications** call for surgery")],
   "A, B, C, D"),
])
