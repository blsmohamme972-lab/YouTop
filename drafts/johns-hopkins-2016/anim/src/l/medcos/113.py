from sb import *
from atlas import *

svg = SVG("60 60 1180 900", DEFS + root() + f"""
  <g id="mem"><path d="M372 720 L470 712" stroke="#8C7A46" stroke-width="14" stroke-linecap="round"/><path d="M372 720 L470 712" stroke="#F1E6CB" stroke-width="7" stroke-linecap="round"/><path d="M536 724 L500 722" stroke="#8C7A46" stroke-width="12" stroke-linecap="round"/></g>
  <path id="jet" d="M450 840 L450 700 L452 560 L450 300" fill="none" stroke="none"/>
  {lab("l-v", 760, 200, ["valvar stenosis: operate", "at a peak gradient of", "about 80 mm Hg"], (450, 620), "")}
  {lab("l-m", 760, 560, ["a membrane below: operate", "at about 40, because it", "progresses and hurts the valve"], (420, 716), "bad")}
""")

save(113, "Aortic stenosis in a child: when to operate", "113", [
 Q("The question. A twelve-year-old has an aortic ejection murmur with a thrill and a normal heart size. Which statements are true?", "Child with **aortic stenosis**: which are true?"),
 A("The answers are {reveal}D and E. {state}Operate on valvar stenosis at a gradient of 80, and on a subvalvar membrane at 40.",
   ["Ejection click: supravalvar", "Catheterization needed for the gradient", "Syncope: an intracranial lesion", "Valvar: 80 mm Hg, operate", "Subvalvar membrane: 40 mm Hg, operate"], [3, 4], "**D** and **E**."),
 DIV,
 D("Two thresholds",
   "{v}In valvar aortic stenosis, a peak gradient of about eighty millimetres of mercury is an indication for intervention, whatever the symptoms. {m}A discrete membrane below the valve is operated on at a lower gradient, about forty, because it progresses, and its jet damages the aortic valve.",
   svg,
   [flow("#jet", "v", count=6, dur=1.4, color="#C0392B", r=9, note="Valvar AS: intervene at about 80 mm Hg."), show("#l-v", at=0.6),
    show("#mem", "m", dur=0.6, note="Subvalvar membrane: operate at about 40 mm Hg."), pulse("#mem", at=0.6, times=2, scale=1.06), show("#l-m", at=0.6)],
   hidden=["#mem", "#l-v", "#l-m"]),
 WN("{a}An ejection click points to a valvar stenosis, not a supravalvar one. {b}Echocardiography, not catheterization, measures the gradient. {c}Syncope means severe obstruction, not a brain lesion.",
    [W("a", "Click: supravalvar", "Click: **valvar**."), W("b", "Catheterization needed", "**Echo** measures it."), W("c", "Syncope: brain", "Severe **obstruction**.")]),
 R("Take home. {a}Eighty for the valve, forty for the membrane. {answer}D and E.",
   [("a", "**80** valvar, **40** subvalvar")],
   "D, E"),
])
