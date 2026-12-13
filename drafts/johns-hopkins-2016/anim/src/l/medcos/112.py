from sb import *
from atlas import *

svg = SVG("-100 40 1420 1010", heart("tof") + f"""
  <path id="sp" d="M468 404 C500 360 540 320 566 270" fill="none" stroke="#C0392B" stroke-width="10" stroke-dasharray="6 10" stroke-linecap="round"/>
  <path id="rl" d="M380 640 C420 600 460 560 500 527 C540 480 560 420 600 350" fill="none" stroke="none"/>
  <g id="pr"><rect x="900" y="560" width="230" height="70" rx="35" fill="#2F7D5B"/><text x="1015" y="606" text-anchor="middle" style="fill:#FBF9F4;font-size:30px;font-weight:700">propranolol</text></g>
  {lab("l-s", 900, 200, ["a spell: the outflow", "muscle squeezes shut;", "blue blood crosses the VSD"], (520, 330), "bad")}
  {lab("l-p", 900, 700, ["relaxes the spasm;", "more spells: operate"], cls="good")}
""")

save(112, "Tetralogy in a blue infant", "112", [
 Q("The question. A two-month-old with cyanosis, a pulmonary ejection murmur and a boot-shaped heart. Which statements are true?", "Cyanotic infant, **boot-shaped heart**: which are true?"),
 A("The answers are {reveal}A, B and D. {state}Echo alone confirms it, propranolol treats spells, and increasing spells mean operation.",
   ["Echo alone confirms tetralogy", "Spells treated with propranolol", "BT shunt: RV to pulmonary artery", "More spells: operate", "Never patch across the pulmonary valve"], [0, 1, 3], "**A, B, D**."),
 DIV,
 D("A spell",
   "{s}In tetralogy of Fallot, the muscular outflow of the right ventricle can squeeze shut. More blue blood then crosses the ventricular septal defect into the aorta, and the infant has a cyanotic spell. {p}Propranolol relaxes the spasm. When spells become more frequent, it is time to operate.",
   svg,
   [drw("#sp", "s", dur=0.8), pulse("#sp", at=0.8, times=3, scale=1.04, note="Infundibular spasm: a hypercyanotic spell."), flow("#rl", at=0.8, count=6, dur=1.6, color="#2D6CB0", r=9), show("#l-s", at=0.8),
    show("#pr", "p", pop=True, note="Propranolol relaxes the infundibulum."), to("#sp", at=0.4, attr={"opacity": 0.2}, dur=1.0), show("#l-p", at=0.6)],
   hidden=["#sp", "#pr", "#l-s", "#l-p"]),
 WN("{c}The Blalock-Taussig shunt joins the subclavian artery to the pulmonary artery, not the right ventricle. {e}And the outflow repair is often carried across the pulmonary valve with a transannular patch.",
    [W("c", "BT shunt from the RV", "**Subclavian** to pulmonary artery."), W("e", "Never transannular", "Often **transannular**.")]),
 R("Take home. {a}Echo for the diagnosis, propranolol for spells, more spells mean surgery. {answer}A, B and D.",
   [("a", "TOF: **spells** drive the operation")],
   "A, B, D"),
])
