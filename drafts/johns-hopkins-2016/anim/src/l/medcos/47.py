from sb import *
from atlas import *
from parts import plaque

svg = SVG("-60 30 1420 900", ext() + plaque("pq", 645, 540, 16) + f"""
  {lab("l-l", 910, 300, ["proximal left anterior", "descending: the most", "often seriously diseased"], (645, 540), "bad")}
  {lab("l-r", 910, 640, ["right coronary and", "circumflex: less often"], (400, 600), "")}
""")

save(47, "The artery most often diseased", "47", [
 Q("The question. Which artery is most likely to have serious atherosclerosis?", "Which coronary is **most often** seriously diseased?"),
 A("The answer is {reveal}C. {state}The anterior descending artery.", ["Right coronary", "Left main coronary", "Anterior descending", "Circumflex"], 2, "**Anterior descending**."),
 DIV,
 D("Front and centre",
   "{l}Serious atherosclerosis is found most often in the proximal left anterior descending artery. {r}The right coronary and the circumflex are involved less often. {s}Because the anterior descending feeds much of the left ventricle and the septum, its disease is the most dangerous.",
   svg,
   [pulse("#lad", "l", times=2, scale=1.03), show("#pq", at=0.3, pop=True, note="Proximal LAD: the commonest serious lesion."), show("#l-l", at=0.5),
    pulse("#rca", "r", times=2, scale=1.03, note="RCA and circumflex: less often."), show("#l-r", at=0.3),
    pulse("#vent", "s", times=2, scale=1.02, note="The LAD supplies much of the LV and septum.")],
   hidden=["#pq", "#l-l", "#l-r"]),
 WN("{a}The right coronary is the next most often diseased, but less than the anterior descending. {b}Serious left main disease is less common. {d}The circumflex is involved least of the three.",
    [W("a", "Right coronary", "**Less often** than the LAD."), W("b", "Left main", "**Less common**."), W("d", "Circumflex", "Least of the three.")]),
 R("Take home. {a}The front artery, near its start. {answer}The anterior descending.",
   [("a", "**Proximal LAD**")],
   "C · **Anterior descending**"),
])
