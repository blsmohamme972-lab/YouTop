from sb import *
from atlas import *
from parts import badge

svg = SVG("100 30 1200 940", heart("tof") + f"""
  {lab("b-1", 900, 560, ["1 · VSD"], (500, 528), "bad")}
  {lab("b-2", 900, 440, ["2 · overriding aorta"], (540, 450), "bad")}
  {lab("b-3", 900, 330, ["3 · pulmonary stenosis"], (500, 360), "bad")}
  {lab("b-4", 110, 950, ["4 · RV hypertrophy"], (250, 780), "bad", frm=(200, 920))}
  {lab("l-v", 900, 120, ["outlet septum", "pushed forward:", "all four follow"], cls="hl")}
""")

save(25, "The four of Fallot", "25", [
 Q("The question. Tetralogy of Fallot includes all of these features, except which?", "**Tetralogy of Fallot**: all of these **except**?"),
 A("The answer is {reveal}A. {state}An atrial septal defect.", ["ASD", "VSD", "Dextroposition of the aorta", "Pulmonary stenosis", "Right ventricular hypertrophy"], 0, "**ASD** is not one of the four."),
 DIV,
 D("Four from one",
   "{o}All four features follow from the outlet septum being pushed forward. {v}One: a large ventricular septal defect. {a}Two: the aorta shifted to the right, astride the defect. {p}Three: a narrow right ventricular outflow, pulmonary stenosis. {r}Four: the right ventricle thickens against it.",
   svg,
   [show("#l-v", "o", at=0.2),
    pulse("#vsd", "v", times=2, scale=1.06, note="1. A large, non-restrictive VSD."), show("#b-1", at=0.2, pop=True),
    pulse("#root", "a", times=2, scale=1.05, note="2. Dextroposed, overriding aorta."), show("#b-2", at=0.2, pop=True),
    pulse("#pa", "p", times=2, scale=1.08, note="3. Right ventricular outflow obstruction."), show("#b-3", at=0.2, pop=True),
    pulse("#vent", "r", times=2, scale=1.02, note="4. Right ventricular hypertrophy."), show("#b-4", at=0.2, pop=True)],
   hidden=["#b-1", "#b-2", "#b-3", "#b-4", "#l-v"]),
 WN("{a}An atrial septal defect is not one of the four. When it is present too, some call it the pentalogy of Fallot.",
    [W("a", "ASD", "Not one of the four; with it: **pentalogy**.")]),
 R("Take home. {a}VSD, overriding aorta, pulmonary stenosis, thick right ventricle. {answer}An ASD is not one of them.",
   [("a", "**VSD**, aorta over it, **narrow outflow**, thick RV")],
   "A · **ASD**"),
])
