from sb import *
from atlas import *

svg = SVG("-190 60 1120 880", f"""
  <path d="{trefoil(400, 450, 300)}" fill="#F3D3C7" stroke="#A9574A" stroke-width="10"/>
  <path d="M400 450 L260 370 M400 450 L540 370 M400 450 L400 610" stroke="#C9B67E" stroke-width="14" stroke-linecap="round"/>
  <ellipse id="ori" cx="400" cy="450" rx="150" ry="150" fill="#C0392B" opacity=".75"/>
  <text x="400" y="830" text-anchor="middle" class="mono">THE VALVE FROM ABOVE</text>
  {gauge("jv", 800, 300, 90, 340, "#C0392B", "jet velocity", 0.3)}
  {lab("l-m", -170, 110, ["Moderate: area 1.0-1.5,", "jet 3-4 m/s,", "gradient 25-40"], cls="hl")}
  {lab("l-s", -170, 110, ["Severe: area under 1.0,", "index under 0.6 per m²,", "jet over 4, gradient over 40"], cls="bad")}
""")

save(118, "Grading aortic stenosis", "118", [
 Q("The question. Which criterion is characteristic of severe aortic stenosis?",
   "Which criterion marks **severe aortic stenosis**?"),
 A("The correct answer is {reveal}C. {state}A valve area index below 0.6 square centimetres per square metre.",
   ["Jet velocity 3.5 m/s", "Mean gradient 35 mmHg", "Valve area index < 0.6 cm²/m²", "Valve area index < 1.6 cm²/m²", "Valve area 1.2 cm²"], 2,
   "**Index under 0.6 cm²/m²**."),
 DIV,
 D("The opening shrinks, the jet speeds up",
   "{m}As the opening narrows to a moderate stenosis, between 1 and 1.5 square centimetres, the jet speeds to 3 to 4 metres a second. {s}When the area falls below 1 square centimetre, or below 0.6 per square metre of body surface, the stenosis is severe: the jet is faster than 4 metres a second, and the mean gradient over 40.",
   svg,
   [to("#ori", "m", attr={"rx": 95, "ry": 95}, dur=1.8, note="Moderate AS (ACC/AHA 2006 cut-offs)."), to("#jvf", at=0.3, attr=gset(300, 340, 0.6), dur=1.8), show("#l-m", at=0.3),
    to("#ori", "s", attr={"rx": 55, "ry": 55}, dur=1.8, note="Severe AS: AVA < 1.0 cm², AVAi < 0.6 cm²/m², Vmax > 4 m/s, mean gradient > 40 mmHg."), to("#jvf", at=0.3, attr=gset(300, 340, 0.92), dur=1.8), hide("#l-m", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#l-m", "#l-s"]),
 TB("Moderate and severe",
   "{a}Every other option falls in the moderate range. {b}Only an index below 0.6 marks a severe stenosis.",
   ["", "Moderate", "Severe"],
   [ROW(["Jet velocity, m/s", "3.0-4.0", "> 4.0"], "a"), ROW(["Mean gradient, mmHg", "25-40", "> 40"]), ROW(["Valve area, cm²", "1.0-1.5", "< 1.0"]), ROW(["Area index, cm²/m²", "", "**< 0.6**"], "b", hi=True)]),
 R("Take home. {a}Severe means an area under 1, an index under 0.6, a jet over 4, a gradient over 40. {answer}A valve area index under 0.6.",
   [("a", "Severe AS: **AVAi < 0.6**")],
   "C · **Index < 0.6 cm²/m²**"),
])
