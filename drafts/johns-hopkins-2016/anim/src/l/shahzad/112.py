from sb import *
from atlas import *

svg = SVG("-190 30 1120 900", ext() + f"""
  <path id="fp" d="M620 520 C640 420 660 360 652 318 C700 300 800 310 870 338" fill="none" stroke="none"/>
  {lab("l-p", -170, 110, ["mean pulmonary pressure:", "15 + (25 − 15) ÷ 3 ≈ 18"], (652, 330), "", frm=(200, 130))}
  {lab("l-w", -170, 110, ["wedge, standing for the", "left atrium: 5"], (790, 470), "hl", frm=(200, 130))}
  {lab("l-q", -170, 110, ["flow through the lungs:", "6.25 L/min"], cls="")}
  {lab("l-r", -170, 760, ["(18 − 5) ÷ 6.25 ≈ 2.1"], cls="good")}
""")

save(112, "Pulmonary vascular resistance", "112", [
 Q("The question. With pulmonary artery pressures of 25 over 15, a wedge of 5, and a cardiac output of 6.25 litres a minute, what is the pulmonary vascular resistance?",
   "PA **25/15**, wedge **5**, output **6.25 L/min**. **PVR**?", facts=["PA systolic 25, diastolic 15 mmHg", "Wedge 5 mmHg", "Cardiac output 6.25 L/min"]),
 A("The correct answer is {reveal}B. {state}About 2 resistance units.",
   ["1.5 units", "2.0 units", "2.5 units", "3.0 units", "3.5 units"], 1,
   "About **2 units**."),
 DIV,
 D("Pressure drop over flow",
   "{p}The mean pulmonary artery pressure is the diastolic plus a third of the difference: 15 plus 10 divided by 3, about 18. {w}The wedge pressure, which stands for the left atrium, is 5. {q}The flow is the cardiac output, 6.25 litres a minute. {r}So the resistance is 18 minus 5, divided by 6.25: about 2.1 units.",
   svg,
   [pulse("#pa", "p", times=2, scale=1.03, note="Mean PAP = diastolic + (systolic − diastolic)/3 ≈ 18 mmHg."), show("#l-p", at=0.3),
    pulse("#lvn", "w", times=2, scale=1.03, note="PCWP ≈ left atrial pressure = 5 mmHg."), hide("#l-p", dur=0.2), show("#l-w", at=0.3),
    flow("#fp", "q", count=6, dur=1.6, color="#3F4D94", r=9, note="Pulmonary blood flow = cardiac output."), hide("#l-w", dur=0.2), show("#l-q", at=0.3),
    show("#l-r", "r", note="PVR = (mPAP − PCWP) / CO.")],
   hidden=["#l-p", "#l-w", "#l-q", "#l-r"]),
 NUM("The resistance",
   "{n}13.3 divided by 6.25 is about 2.1: about 2 units. Using the systolic pressure instead of the mean would give 3.2, a wrong answer.",
   "n", "≈2", unit="units", caption="(18 − 5) ÷ 6.25", sub="use the mean, not the systolic"),
 R("Take home. {a}Resistance is the drop in pressure divided by the flow. {answer}About 2 units.",
   [("a", "**PVR = (mPAP − wedge) ÷ CO**")],
   "B · **2.0 units**"),
])
