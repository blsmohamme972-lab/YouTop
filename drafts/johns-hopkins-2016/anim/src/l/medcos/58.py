from sb import *
from atlas import *
from parts import badge, SVG_RCA

DEB = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="#E8D9A0" stroke="#8C7A46" stroke-width="2"/>' for x, y in ((396, 380), (360, 440), (338, 520)))
svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="old">{tube(SVG_RCA, 16, "neu", cap="round")}{DEB}</g>
  <path id="fe" d="M420 340 C320 400 290 560 340 690" fill="none" stroke="none"/>
  <g id="nc">{"".join(f'<path d="M{x} 200 C{x + 20} 300 {x + 10} 420 {x + 40} 520" fill="none" stroke="#C0392B" stroke-width="3" stroke-dasharray="5 6"/>' for x in (560, 640, 720))}</g>
  {lab("l-v", 910, 160, ["old vein grafts: open", "but diseased; debris", "can embolize"], (360, 450), "bad")}
  {lab("l-c", 910, 420, ["noncoronary collaterals", "wash out cardioplegia"], (640, 380), "bad")}
  {lab("l-d", 910, 620, ["more diffuse", "coronary disease"], (645, 560), "bad")}
""")

save(58, "Results of coronary reoperation", "58", [
 Q("The question. Comparing coronary reoperation with a first bypass, which statement is incorrect?", "Coronary **reoperation** vs first CABG: which is **incorrect**?"),
 A("The answer is {reveal}D. {state}After reoperation, angina returns sooner, not later.",
   ["Morbidity and mortality are higher", "Deaths are mostly cardiac", "Survival after discharge is nearly equal", "Angina returns later after reoperation", "Protection is harder: collaterals, diseased grafts, diffuse disease"], 3,
   "**D** is incorrect."),
 DIV,
 D("A harder second time",
   "{v}At reoperation, old vein grafts are open but diseased, and their debris can embolize. {c}Noncoronary collaterals wash out the cardioplegia, so the heart is harder to protect. {d}And the coronary disease is more diffuse.",
   svg,
   [show("#old", "v", dur=0.6), flow("#fe", at=0.6, count=4, dur=1.8, color="#C3952E", r=7, note="Diseased vein grafts can embolize."), show("#l-v", at=0.6),
    drw("#nc path", "c", dur=1.2, note="Noncoronary collaterals warm the heart."), show("#nc", at=0.0, dur=0.2), show("#l-c", at=0.6),
    pulse("#lad", "d", times=2, scale=1.03, note="More diffuse coronary disease."), show("#l-d", at=0.3)],
   hidden=["#old", "#nc", "#l-v", "#l-c", "#l-d"]),
 P("What is true, and what is not",
   "{a}Morbidity and mortality are higher, and the deaths are mostly cardiac. {c}Once home, survival is close to that after a first bypass. {d}But angina returns sooner, not later: that statement is the wrong one.",
   [I("a", "Higher risk, cardiac deaths", "true", "bad"), I("c", "Survival after discharge", "nearly equal: true", "good"), I("d", "Angina returns later", "false: it returns sooner", "bad")]),
 R("Take home. {a}A harder operation, and angina back sooner. {answer}D is the incorrect statement.",
   [("a", "Angina returns **sooner**")],
   "D · **incorrect**"),
])
