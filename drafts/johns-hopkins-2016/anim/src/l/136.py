from sb import *
from atlas import *
from parts import clamp, cannula, cool, stabilizer, LIMA

BEAT = dict(scale=1.035, svgOrigin="540 680", dur=0.32, yoyo=True, ease="sine.inOut")
svg = SVG("-130 30 1090 900", ext() + cool() + clamp() + cannula() + f"""
  <g id="lima">{tube(LIMA, 12, "art", cap="round")}</g>{stabilizer()}
  {lab("l-p", -112, 110, ["On pump:", "clamp, cannulas,", "an arrested heart"])}
  {lab("l-o", -112, 110, ["Off pump:", "the heart", "keeps beating"], cls="hl")}
  {lab("l-s", 800, 780, ["stabilizer"], (700, 720), "s", frm=(840, 770))}
  {lab("l-g", -112, 760, ["Goal: lower", "morbidity and", "mortality"], cls="good")}
""")

save(136, "Off-pump coronary bypass", "28.1", [
 Q("The question. The primary goal of off-pump coronary artery bypass is which of the following?",
   "The **primary goal** of OPCAB is:"),
 A("The correct answer is {reveal}D. {state}Decreasing morbidity and mortality.",
   ["Achieving the greatest number of grafts", "Performing all-arterial grafting", "Reducing cost of CAB", "Decreasing morbidity and mortality", "Increasing patient referrals"], 3,
   "The goal of OPCAB: **less morbidity and mortality**."),
 DIV,
 D("Leaving the pump out",
   "{p}Conventional bypass surgery needs cannulas, a clamp on the aorta, and an arrested heart on the heart-lung machine. Each brings its own harm: inflammation, and emboli. {o}Off-pump surgery leaves them out. The heart keeps beating, a stabilizer holds the target artery still, and the graft is sewn. {g}Its purpose is simple: fewer complications, and fewer deaths.",
   svg,
   [show("#clamp", "p", pop=True, note="On pump: cannulation, an aortic clamp and cardioplegic arrest."), show("#cann", at=0.3), show("#cool", at=0.8, opacity=0.3, dur=1.0), show("#l-p", at=0.2),
    hide("#clamp, #cann", "o", dur=0.6, note="Off pump: the heart beats; a stabilizer steadies the target vessel."), hide("#cool", dur=0.8), hide("#l-p", dur=0.2), show("#l-o", at=0.4), to("#vent", at=0.8, **BEAT, repeat=23),
    show("#stab", at=1.2, pop=True), show("#l-s", at=1.6), drw("#lima path", at=2.2, dur=1.2),
    show("#l-g", "g", note="The primary goal: lower morbidity and mortality."), to("#vent", **BEAT, repeat=11)],
   hidden=["#cool", "#clamp", "#cann", "#stab", "#l-p", "#l-o", "#l-s", "#l-g"]),
 P("What it avoids",
   "{a}It avoids the inflammatory response to the bypass circuit. {b}It avoids emboli from cannulation and clamping, when the aorta is not handled. {c}It does not aim at more grafts, all-arterial grafting, lower cost or more referrals.",
   [I("a", "No **inflammatory response** to the circuit"), I("b", "Fewer **emboli**: less handling of the aorta"), I("c", "**Not** about graft number, cost or referrals", icon="cross")]),
 R("Take home. {a}Off-pump surgery exists to make coronary surgery safer. {answer}Its primary goal is to decrease morbidity and mortality.",
   [("a", "No pump, no arrest: **fewer complications**")],
   "D · **Decreasing morbidity and mortality**"),
])
