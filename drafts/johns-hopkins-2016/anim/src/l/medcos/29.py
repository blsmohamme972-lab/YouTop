from sb import *
from atlas import *

svg = SVG("100 30 1200 940", heart("paivs") + f"""
  {lab("l-p", 900, 300, ["the pulmonary valve", "is sealed: no outlet"], (468, 402), "bad")}
  {lab("l-r", 900, 600, ["the size of the right", "ventricle and the", "tricuspid valve varies"], (400, 640), "bad")}
  {lab("l-d", 900, 120, ["the lungs depend", "on the duct"], (656, 220), "")}
""")

save(29, "Pulmonary atresia, intact septum", "29", [
 Q("The question. In pulmonary atresia with an intact ventricular septum, what mainly determines the outcome?", "**PA-IVS**: what mainly determines outcome?"),
 A("The answer is {reveal}C. {state}The size of the right ventricular cavity and the tricuspid valve.",
   ["Size of the ASD", "Age at presentation", "Size of the RV cavity and tricuspid valve", "Tricuspid vs bicuspid pulmonary valve", "Level of hypoxaemia"], 2,
   "**RV cavity and tricuspid valve** size."),
 DIV,
 D("A ventricle with no way out",
   "{p}The pulmonary valve is sealed, and there is no ventricular defect, so the right ventricle has no outlet. {d}The lungs depend on the duct. {r}The right ventricle and the tricuspid valve are often small, sometimes tiny, and their size varies greatly.",
   svg,
   [pulse("#plate", "p", times=3, scale=1.2, note="Pulmonary atresia: the RV has no outlet."), show("#l-p", at=0.3),
    pulse("#pda", "d", times=2, scale=1.1, note="Duct-dependent pulmonary flow."), show("#l-d", at=0.3),
    pulse("#rv", "r", times=2, scale=1.06, note="Hypoplastic RV and tricuspid valve."), show("#l-r", at=0.3)],
   hidden=["#l-p", "#l-r", "#l-d"]),
 TB("The size sets the path",
   "{t}A good-sized ventricle and valve allow a two-ventricle repair. {h}A smaller one, a one-and-a-half repair. {s}The smallest lead to a single-ventricle path, and may hide coronary sinusoids, which add risk.",
   ["Right ventricle and tricuspid valve", "Path"],
   [ROW(["Good size", "Two-ventricle repair"], "t", hi=True), ROW(["Smaller", "One-and-a-half ventricle"], "h"), ROW(["Tiny, with sinusoids", "Single ventricle, higher risk"], "s")]),
 R("Take home. {a}No way out; the ventricle's size decides the road. {answer}The size of the right ventricle and the tricuspid valve.",
   [("a", "RV and tricuspid size **choose the repair**")],
   "C · **RV and tricuspid size**"),
])
