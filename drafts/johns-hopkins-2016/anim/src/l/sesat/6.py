from sb import *
from atlas import *
from h4 import h4
from parts import badge

svg = SVG("-40 30 1480 900", h4() + f"""
  <g id="veg"><circle cx="300" cy="590" r="34" fill="#9C8B4E" stroke="#5E5230" stroke-width="4"/><circle cx="286" cy="578" r="10" fill="#C8B676"/></g>
  <path id="emb" d="M300 560 C280 400 200 220 60 120" fill="none" stroke="none"/>
  <g id="lung"><text class="bad" x="20" y="90">to the lungs:</text><text class="bad" x="20" y="126">septic emboli</text></g>
  {badge("abx", 900, 640, "IV antibiotics first", "#2F7D5B", 360)}
  {lab("l-v", 900, 520, ["tricuspid vegetation,", "usually Staph. aureus"], (330, 590), "bad")}
""")

save(6, "Right-sided endocarditis", "6", [
 Q("The question. A twenty-five-year-old heroin user has fever, septic pulmonary emboli, severe tricuspid regurgitation and a one point seven centimetre vegetation. What is the best initial therapy?", "Tricuspid **endocarditis** in a drug user: first therapy?"),
 A("The answer is {reveal}A. {state}Antibiotic therapy.", ["Antibiotics", "Catheter suction of vegetation", "Valve repair or replacement", "Valvectomy"], 0, "**A**."),
 DIV,
 D("Start with the drug, not the knife",
   "{v}The vegetation sits on the tricuspid valve, most often from Staphylococcus aureus. {e}Pieces break off and lodge in the lungs as septic emboli, which by themselves do not call for surgery. {a}Intravenous antibiotics cure most right-sided endocarditis.",
   svg,
   [show("#veg", "v", pop=True), show("#l-v", at=0.4),
    show("#lung", "e", dur=0.4), flow("#emb", at=0.2, count=3, dur=1.6, color="#9C8B4E", r=12),
    show("#abx", "a", pop=True), to("#veg", at=0.5, scale=0.4, svgOrigin="300 590", dur=1.8, note="Antibiotics cure most.")],
   hidden=["#veg", "#lung", "#abx", "#l-v"]),
 P("When surgery comes",
   "{f}Surgery is for failure of antibiotics: bacteraemia that persists, {h}right heart failure from severe regurgitation, {r}or large vegetations with recurrent emboli despite treatment. {d}And in an active drug user, any new valve carries a high risk of reinfection.",
   [I("f", "Persistent bacteraemia", "", "bad"), I("h", "Right heart failure", "", "bad"), I("r", "Recurrent emboli on treatment", "", "bad"), I("d", "Active drug use", "high reinfection risk", "neutral")]),
 R("Take home. {a}Antibiotics first; surgery only when they fail. {answer}A.",
   [("a", "Right-sided IE: **antibiotics** first")],
   "A"),
])
