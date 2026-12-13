from sb import *
from atlas import *
from h4 import h4

WAV = "".join(f'<path d="M{880 + k * 26} 640 C{902 + k * 26} 670 {902 + k * 26} 720 {880 + k * 26} 750" fill="none" stroke="#2D6CB0" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="inf" d="M470 640 C480 700 500 760 520 820 C540 780 548 700 540 640 Z" fill="#7C3A30" opacity=".55"/>
  <path id="rup" d="M478 700 L540 692 L540 730 L482 740 Z" fill="#C9B6DA"/>
  <path id="fv" d="M650 700 C600 712 560 716 510 716 C460 716 420 700 380 690" fill="none" stroke="none"/>
  <g id="mur">{WAV}</g>
  {lab("l-r", 130, 600, ["the infarcted septum", "tears: a new VSD"], (500, 716), "bad", anchor="end")}
  {lab("l-m", 870, 520, ["harsh pansystolic murmur,", "sudden failure or shock"], cls="bad")}
""")

save(54, "Septal rupture after infarction", "54", [
 Q("The question. After acute myocardial infarction, how often does a ventricular septal defect occur?", "Post-infarction **VSD**: how often?"),
 A("The answer is {reveal}D. {state}Two percent or less.", ["20%", "10%", "15%", "2% or less"], 3, "**2% or less**."),
 DIV,
 D("A tear in the septum",
   "{i}An infarction can involve the ventricular septum. {r}Usually within the first week, the dead muscle tears, and a new defect opens. {f}Blood rushes from the left ventricle to the right. {m}A new, harsh pansystolic murmur appears, with sudden failure or shock.",
   svg,
   [show("#inf", "i", dur=1.0, note="Septal infarction."),
    show("#rup", "r", pop=True, note="Septal rupture, usually in the first week."), show("#l-r", at=0.3),
    flow("#fv", "f", count=8, dur=1.6, color="#C0392B", r=8),
    show("#mur", "m", dur=0.4, note="New pansystolic murmur, heart failure, shock."), pulse("#mur", at=0.4, times=3, scale=1.1), show("#l-m", at=0.4)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#inf", "#rup", "#mur", "#l-r", "#l-m"]),
 NUM("Rare, and rarer now",
   "{n}It complicates about one to two percent of infarctions, and fewer since early reperfusion. Most patients need urgent repair: the defect grows, and medical treatment alone carries a very high mortality.",
   "n", "2", "%", "≤", "of acute infarctions", "fewer since early reperfusion"),
 R("Take home. {a}Rare, early, and urgent. {answer}Two percent or less.",
   [("a", "Rare, but **repair urgently**")],
   "D · **≤ 2%**"),
])
