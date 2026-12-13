from sb import *
from atlas import *

T = lambda i, x, y, t, c="#25282D", sz=60: f'<text id="{i}" x="{x}" y="{y}" style="font-size:{sz}px;font-weight:700;fill:{c}">{t}</text>'
svg = SVG("120 80 1320 900", heart() + f"""
  <path id="jet" d="M330 520 C300 470 250 420 210 360 L250 340 C290 400 330 450 352 500 Z" fill="#5B6EBA"/>
  <path id="jf" d="M340 520 C300 460 260 410 228 350" fill="none" stroke="none"/>
  {lab("l-j", 900, 150, ["tricuspid jet:", "3 m/s"], cls="hl", lh=40)}
  {T("e1", 900, 330, "4 × V²")}{T("e2", 900, 430, "= 4 × 3 × 3")}{T("e3", 900, 530, "= 36", "#5B6EBA")}
  {T("e4", 900, 650, "+ 7  (CVP)", "#C3952E")}{T("e5", 900, 780, "= 43 mmHg", "#2F7D5B", 70)}
  {lab("l-n", 900, 860, ["36 alone forgets the atrium"], cls="bad")}
""")

save(37, "Echocardiography", "37", [
 Q("The question. A woman with severe mitral regurgitation has a tricuspid regurgitant jet of three metres per second, and a C V P of seven. What is her pulmonary artery systolic pressure?",
   "TR jet **3 m/s**, CVP **7 mmHg**. The PA systolic pressure?", facts=["Severe MR", "TR Vmax 3 m/s", "CVP 7 mmHg"]),
 A("The correct answer is {reveal}D. {state}Forty-three millimetres of mercury.",
   ["19 mmHg", "27 mmHg", "36 mmHg", "43 mmHg", "56 mmHg"], 3,
   "4 × 3² + 7 = **43 mmHg**."),
 DIV,
 D("From a jet to a pressure",
   "{j}In systole a jet leaks back through the tricuspid valve, here at three metres per second. {b}The simplified Bernoulli equation turns that velocity into the pressure difference between the right ventricle and the right atrium: four times the velocity squared. {g}Four times three times three is thirty-six. {c}But that is only the difference: add the right atrial pressure, the C V P, seven. {r}The pulmonary artery systolic pressure is forty-three.",
   svg,
   [show("#jet", "j", opacity=0.45, dur=0.6, note="TR jet velocity measured by continuous-wave Doppler."), flow("#jf", at=0.2, until="c", count=6, dur=1.0, color="#3F4D94", r=8), show("#l-j", at=0.4),
    show("#e1", "b", dur=0.5, note="Modified Bernoulli: gradient = 4 V²."), show("#e2", at=1.6, dur=0.5),
    show("#e3", "g", pop=True, note="RV to RA gradient: 36 mmHg."),
    show("#e4", "c", pop=True, note="Add the right atrial pressure (CVP)."), pulse("#ra", at=0.6, times=2, scale=1.03),
    show("#e5", "r", pop=True, note="PASP = 4 V² + RAP = 43 mmHg."), show("#l-n", at=1.2)],
   hidden=["#jet", "#l-j", "#e1", "#e2", "#e3", "#e4", "#e5", "#l-n"]),
 P("Three steps",
   "{a}Measure the peak velocity of the tricuspid jet. {b}Square it and multiply by four. {c}Then add the right atrial pressure.",
   [I("a", "Peak **TR velocity**"), I("b", "**4 × V²** = RV-RA gradient"), I("c", "**+ RAP** (CVP) = PA systolic", tone="good")]),
 R("Take home. {a}Four V squared, then add the atrium. {answer}The pulmonary artery systolic pressure is forty-three.",
   [("a", "PASP = **4V² + RAP**")],
   "D · **43 mmHg**"),
])
