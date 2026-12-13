from sb import *
from atlas import *
from parts import lv_long, LVN

PRO = "M600 300 C570 230 510 220 470 262"
svg = SVG("100 40 1300 880", DEFS + lv_long(LVN) + f"""
  <path id="jet" d="M470 320 C430 260 380 200 330 150" fill="none" stroke="#7F92D6" stroke-width="18" stroke-linecap="round" opacity=".8"/>
  <g id="g1">{gauge("ef", 900, 260, 90, 360, "#2D6CB0", "EF", 0.6)}<path d="M890 {260 + 6 + 348 * .4:.0f} L1000 {260 + 6 + 348 * .4:.0f}" stroke="#2C2F34" stroke-width="4" stroke-dasharray="8 6"/><text class="s" x="1010" y="{260 + 12 + 348 * .4:.0f}">60%</text></g>
  <g id="g2">{gauge("es", 1140, 260, 90, 360, "#C0392B", "LVESD", 0.5)}<path d="M1130 {260 + 6 + 348 * .5:.0f} L1240 {260 + 6 + 348 * .5:.0f}" stroke="#2C2F34" stroke-width="4" stroke-dasharray="8 6"/><text class="s" x="1250" y="{260 + 12 + 348 * .5:.0f}">40</text></g>
  {lab("l-p", 640, 140, ["posterior leaflet", "prolapse: severe MR"], (500, 250), "bad")}
""")

save(17, "Operate before symptoms", "17", [
 Q("The question. A healthy forty-five-year-old has severe mitral regurgitation from posterior leaflet prolapse, without symptoms. Her ejection fraction is forty-five percent, and the end-systolic diameter forty-five millimetres. What is the best next step?", "Asymptomatic severe MR, **EF 45%, LVESD 45 mm**?"),
 A("The answer is {reveal}C. {state}Proceed with mitral valve surgery.", ["Medicines, echo in 6 months", "Surgery when symptomatic", "Mitral valve surgery now", "Transcatheter repair"], 2, "**C**."),
 DIV,
 D("The ventricle is already failing",
   "{p}The posterior leaflet prolapses into the atrium, and the valve leaks badly. {e}An ejection fraction of sixty percent or less {s}or an end-systolic diameter of forty millimetres or more shows the ventricle is already failing. Either one is a class one indication to operate, with or without symptoms. {r}A posterior prolapse in a healthy woman is almost always repairable.",
   svg,
   [to("#post", "p", attr={"d": PRO}, dur=1.2, ease="power2.inOut"), show("#jet", at=1.0, dur=0.6, note="Prolapse: severe MR."), show("#l-p", at=0.6),
    show("#g1", "e", dur=0.4), to("#eff", at=0.4, attr=gset(260, 360, 0.45), dur=1.2, note="EF 45%: below 60."),
    show("#g2", "s", dur=0.4), to("#esf", at=0.4, attr=gset(260, 360, 0.56), dur=1.2, note="LVESD 45 mm: above 40."),
    to("#post", "r", attr={"d": LVN["post"]}, dur=1.2), hide("#jet", at=0.6, dur=0.6)],
   hidden=["#jet", "#g1", "#g2", "#l-p"]),
 WN("{a}Another echo in six months, {b}or waiting for symptoms, lets the ventricle decline, sometimes for good. {d}Transcatheter repair is for patients at high surgical risk, not for a healthy woman.",
    [W("a", "Echo in 6 months", "The ventricle **declines**."), W("b", "Wait for symptoms", "May be **too late**."), W("d", "Transcatheter repair", "For **high-risk** patients.")]),
 R("Take home. {a}EF sixty or less, or end-systolic diameter forty or more: operate, symptoms or not. {answer}C.",
   [("a", "Severe MR: **EF ≤60%** or **LVESD ≥40 mm** = surgery")],
   "C"),
])
