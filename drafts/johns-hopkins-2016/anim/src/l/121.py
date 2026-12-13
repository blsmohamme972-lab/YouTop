from sb import *
from atlas import *
from parts import clamp, cannula, cool, flows

BEAT = dict(scale=1.035, svgOrigin="540 680", dur=0.32, yoyo=True, ease="sine.inOut")
svg = SVG("-130 30 1090 900", ext() + cool() + clamp() + cannula() + flows() + f"""
  <g id="retro">{tube("M-90 700 C40 700 150 640 262 566", 12, "neu", cap="round")}<path d="M262 566 C310 540 360 560 420 600" fill="none" stroke="#6A665E" stroke-width="7" stroke-dasharray="6 12" stroke-linecap="round"/></g>
  {lab("l-c", -112, 110, ["aortic", "cross-clamp"], (250, 180), frm=(-10, 150))}
  {lab("l-k", -112, 330, ["cardioplegia", "into the root"], (120, 238), "hl", frm=(-20, 296))}
  {lab("l-a", 790, 150, ["arrested,", "quiet, dry"], cls="good")}
  {lab("l-r", -112, 800, ["retrograde route:", "an option"], cls="s", lh=30)}
""")

save(121, "Cardioplegia", "25.1", [
 Q("The question. Which of the following is not a basic requirement of cardioplegic arrest?",
   "Which is **not** a basic requirement of **cardioplegic arrest**?"),
 A("The correct answer is {reveal}D. {state}Retrograde cardioplegia is one way of delivery, not a basic requirement.",
   ["Creation of a dry, bloodless field", "Cessation of electromechanical activity", "Reduction of myocardial oxygen demand", "Retrograde cardioplegia", "Uniform delivery of cardioplegia"], 3,
   "**Retrograde** delivery is an option, **not a requirement**."),
 DIV,
 D("What arrest must achieve",
   "{c}The aorta is clamped, and the heart is cut off from the circulation. {k}Cardioplegia runs into the root and down the coronary arteries, to all of the myocardium. {a}Electrical and mechanical activity stop. The heart is still, the field is dry, and oxygen demand falls. {r}A retrograde catheter in the coronary sinus is only another route, helpful with severe coronary disease or aortic insufficiency.",
   svg,
   [to("#vent", **BEAT, repeat=9), show("#clamp", "c", pop=True, note="Cross-clamp: the heart is isolated from the circulation."), show("#l-c", at=0.2), to("#vent", **BEAT, repeat=9),
    drw("#cann path", "k", dur=0.9, note="Cardioplegia must reach all of the myocardium: uniform delivery."), show("#l-k", at=0.4), flow("#fr", at=0.7, until="r", count=5, dur=2.4, color="#2E6FB5", r=7), flow("#fl", at=0.7, until="r", count=6, dur=2.6, color="#2E6FB5", r=7), to("#vent", **BEAT, repeat=7),
    show("#cool", "a", opacity=0.3, dur=1.4, note="Arrest: no electromechanical activity, a dry bloodless field, a low oxygen demand."), hide("#l-c", dur=0.2), hide("#l-k", dur=0.2), show("#l-a", at=0.5),
    show("#retro", "r", dur=0.8, note="Retrograde delivery through the coronary sinus: an additional route, not a requirement."), show("#l-r", at=0.3)],
   hidden=["#cool", "#clamp", "#retro", "#l-c", "#l-k", "#l-a", "#l-r"]),
 P("The four basic requirements",
   "{a}A dry, bloodless field. {b}Rapid cessation of electromechanical activity. {c}A reduction of myocardial oxygen demand. {d}And uniform delivery of cardioplegia. Antegrade delivery alone meets all four in most patients.",
   [I("a", "A **dry, bloodless** field", icon="check"), I("b", "**Electromechanical arrest**", icon="check"), I("c", "**Lower oxygen demand**", icon="check"), I("d", "**Uniform delivery**", icon="check")]),
 R("Take home. {a}Arrest needs a dry field, a still heart, low demand and uniform delivery. {answer}Retrograde cardioplegia is not a basic requirement.",
   [("a", "Retrograde: for **severe coronary disease** or **aortic insufficiency**")],
   "D · **Retrograde cardioplegia**"),
])
