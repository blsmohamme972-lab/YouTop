from sb import *
from atlas import *

FI = "M456 482 C402 484 352 524 330 602 C300 640 250 640 240 600 C230 560 270 540 290 570"
svg = SVG("-190 30 1120 900", ext() + f"""
  <path id="fis" d="M352 712 C300 740 250 720 240 660 C230 600 280 560 300 520" fill="none" stroke="#C0392B" stroke-width="22" stroke-linecap="round"/>
  <path id="ff" d="M456 482 C402 484 352 524 330 602 C324 642 332 682 352 712 C300 740 250 720 240 660 C230 600 280 560 300 520" fill="none" stroke="none"/>
  {lab("l-f", -170, 110, ["A coronary artery opens", "straight into a chamber,", "skipping the capillaries"], (240, 660), "", frm=(110, 200))}
  {lab("l-r", -170, 110, ["up to 90% open into the", "right heart or its vessels"], cls="hl")}
  {lab("l-c", -170, 110, ["the right coronary is", "involved in at least", "half of cases"], (330, 600), "", frm=(110, 200))}
""")

save(123, "Coronary arteriovenous fistula", "123", [
 Q("The question. Which statement about coronary arteriovenous fistula is correct?",
   "**Coronary AV fistula**: which statement is correct?"),
 A("The correct answer is {reveal}A. {state}Most fistulae open into the right heart.",
   ["Most open into the right heart", "RCA involved in under 10%", "The coronary is usually anomalous", "Left heart fistulae give a left-to-right shunt", "Most are part of complex anomalies"], 0,
   "Most open into the **right heart**."),
 DIV,
 D("A short cut into the right heart",
   "{f}A coronary arteriovenous fistula is a direct connection from a coronary artery to a chamber or a vein, skipping the capillaries. {r}Up to 90% open into the right heart, or the vessels joined to it. {c}The right coronary artery is involved in at least half of cases.",
   svg,
   [show("#fis", "f", dur=0.8, note="Coronary artery to cardiac chamber or vein."), flow("#ff", at=0.4, until="c", count=6, dur=2.0, color="#F4C7BE", r=9), show("#l-f", at=0.3),
    pulse("#ra", "r", times=2, scale=1.03, note="Up to 90%: right atrium, right ventricle, pulmonary artery, coronary sinus, SVC."), hide("#l-f", dur=0.2), show("#l-r", at=0.3),
    pulse("#rca", "c", times=2, scale=1.03, note="RCA involved in ≥ 50%."), hide("#l-r", dur=0.2), show("#l-c", at=0.3)],
   hidden=["#fis", "#l-f", "#l-r", "#l-c"]),
 P("The other statements",
   "{a}The involved artery is usually normal in its origin. {b}Most fistulae are isolated lesions. {c}And a fistula into the left heart does not give a left-to-right shunt.",
   [I("a", "Origin usually **normal**"), I("b", "Usually **isolated**"), I("c", "Into the left heart: **no** left-to-right shunt")]),
 R("Take home. {a}The fistula drains to low pressure, on the right. {answer}Most open into the right heart.",
   [("a", "Coronary fistula: **right side**, RCA often")],
   "A · **Into the right heart**"),
])
