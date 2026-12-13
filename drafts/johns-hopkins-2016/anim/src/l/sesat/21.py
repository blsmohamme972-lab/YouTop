from sb import *
from atlas import *
from aorta import aorta
from parts import badge

svg = SVG("60 0 1400 1000", aorta() + f"""
  <path id="flap" d="M650 190 C668 240 670 280 668 320 L668 940" fill="none" stroke="#2C2F34" stroke-width="5" stroke-dasharray="14 8"/>
  <g id="g1">{gauge("hr", 1080, 300, 90, 360, "#C0392B", "heart rate", 0.8)}</g>
  <g id="g2">{gauge("ws", 1240, 300, 90, 360, "#8E5C80", "wall stress", 0.8)}</g>
  {badge("bb", 1020, 200, "IV beta-blocker, ICU", "#2F7D5B", 340)}
  {lab("l-d", 770, 520, ["uncomplicated", "type B: pulses", "equal, no", "malperfusion"], (690, 560), "bad")}
""")

save(21, "Calm the aorta", "21", [
 Q("The question. A fifty-one-year-old hypertensive has an acute type B dissection from the left subclavian to below the kidneys. He has equal pulses and no malperfusion. What is the best next step?", "**Uncomplicated type B** dissection: next step?"),
 A("The answer is {reveal}A. {state}Beta-blockade in the ICU, with blood pressure monitoring and pain control.", ["Beta-blockade in the ICU", "Vasodilators in the ICU", "Endovascular repair", "Open replacement"], 0, "**A**."),
 DIV,
 D("Slower, softer beats",
   "{d}The tear starts beyond the left subclavian artery. With equal pulses, no malperfusion, and controllable pain, it is uncomplicated. {b}An intravenous beta-blocker lowers the heart rate {w}and the force of each ejection, so the stress on the torn wall falls.",
   svg,
   [drw("#flap", "d", dur=1.6, note="Type B, uncomplicated."), show("#l-d", at=0.8),
    show("#bb", "b", pop=True), show("#g1", at=0.3, dur=0.4), to("#hrf", at=0.6, attr=gset(300, 360, 0.4), dur=1.4, note="The rate falls."),
    show("#g2", "w", dur=0.4), to("#wsf", at=0.4, attr=gset(300, 360, 0.35), dur=1.4, note="Wall stress falls.")],
   hidden=["#flap", "#g1", "#g2", "#bb", "#l-d"]),
 P("When to repair",
   "{m}Repair is kept for complications: malperfusion, {r}rupture, {p}pain or hypertension that does not respond, or rapid expansion.",
   [I("m", "Malperfusion", "", "bad"), I("r", "Rupture", "", "bad"), I("p", "Refractory pain or BP, expansion", "", "bad")]),
 WN("{b}A vasodilator alone causes a reflex tachycardia that raises wall stress; it is added only after beta-blockade. {c}Endovascular {d}or open repair waits for a complication.",
    [W("b", "Vasodilator first", "**Reflex tachycardia**."), W("c", "TEVAR", "For **complications**."), W("d", "Open repair", "For **complications**.")]),
 R("Take home. {a}Uncomplicated type B: beta-blocker first, in the ICU. {answer}A.",
   [("a", "Type B uncomplicated: **beta-blockade**")],
   "A"),
])
