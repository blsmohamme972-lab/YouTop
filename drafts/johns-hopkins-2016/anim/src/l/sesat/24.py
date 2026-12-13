from sb import *
from atlas import *
from aorta import aorta

svg = SVG("60 0 1300 1000", aorta() + f"""
  <ellipse id="echo" cx="360" cy="560" rx="110" ry="110" fill="#E3A33B" fill-opacity=".25" stroke="#E3A33B" stroke-width="5" stroke-dasharray="10 8"/>
  <rect id="scan" x="100" y="20" width="840" height="30" fill="#2D6CB0" fill-opacity=".3"/>
  {lab("l-e", 900, 560, ["echo: the root", "and the valve only"], (470, 560), "")}
  {lab("l-c", 900, 300, ["CT: the whole aorta,", "chest and abdomen"], cls="good")}
""")

save(24, "Marfan: map the whole aorta", "24", [
 Q("The question. A tall, thin twenty-one-year-old with long fingers and a pectus has moderate aortic regurgitation, and a mutation at fifteen q twenty-one. What is the best next step?", "New **Marfan** with AR: next step?"),
 A("The answer is {reveal}B. {state}A CT scan.", ["Carotid duplex", "CT scan", "Chest X-ray", "Pulmonary function tests"], 1, "**B**."),
 DIV,
 D("The disease is the whole aorta",
   "{m}A mutation at fifteen q twenty-one, the fibrillin-one gene, means Marfan syndrome, which weakens the entire aorta. {e}Echocardiography sees the root and the valve, but not the rest. {c}So a baseline CT of the chest and abdomen measures the root, the ascending aorta and everything beyond, and finds any silent dilation or dissection.",
   svg,
   [pulse("#ao", "m", times=2, scale=1.01),
    show("#echo", "e", dur=0.6, note="Echo: root and valve only."), show("#l-e", at=0.4),
    show("#scan", "c", dur=0.3), to("#scan", at=0.3, y=920, dur=3.0, ease="none", note="CT: the whole aorta."), show("#l-c", at=1.2)],
   hidden=["#echo", "#scan", "#l-e", "#l-c"]),
 WN("{a}A carotid duplex, {c}a chest X-ray {d}or lung function tests do not answer the aortic question.",
    [W("a", "Carotid duplex", "**Not** the aorta."), W("c", "Chest X-ray", "**Too crude**."), W("d", "Lung function", "**Irrelevant** here.")]),
 R("Take home. {a}New Marfan: image the whole aorta. {answer}B.",
   [("a", "Marfan: baseline **CT** of the whole aorta")],
   "B"),
])
