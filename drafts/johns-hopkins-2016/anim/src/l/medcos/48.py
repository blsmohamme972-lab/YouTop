from sb import *
from atlas import *
from parts import plaque

svg = SVG("-60 30 1420 900", ext() + f"""
  <path id="col" d="M630 830 C560 880 430 830 360 700" fill="none" stroke="#C0392B" stroke-width="3" stroke-dasharray="6 8" stroke-linecap="round"/>
  {plaque("pq", 645, 540, 16)}
  <path id="isch" d="M560 600 C600 640 660 700 640 860 C600 830 560 760 540 700 Z" fill="#F4E9D2" opacity=".85"/>
  {lab("l-c", 910, 760, ["tiny channels between", "the arteries"], (480, 836), "")}
  {lab("l-b", 910, 300, ["sudden block: they", "cannot protect the", "muscle"], (645, 540), "bad")}
  {lab("l-g", 910, 520, ["a slow narrowing:", "they can grow"], cls="good")}
""")

save(48, "Coronary collaterals", "48", [
 Q("The question. Which statement about collaterals in the normal coronary circulation is true?", "**Collaterals** in the normal coronary bed?"),
 A("The answer is {reveal}B. {state}The coronary bed has minimal effective collaterals.",
   ["A rich, effective collateral circulation", "Minimal effective collaterals", "Absolute anatomic end-arteries"], 1, "**Minimal effective** collaterals."),
 DIV,
 D("Channels too small to help",
   "{c}In the normal heart, tiny channels join the coronary arteries, so they are not absolute end-arteries. {b}But they carry little blood. When an artery is suddenly blocked, the muscle beyond it is not protected. {g}But when a narrowing develops slowly, over months, the channels can grow, and carry real flow around it.",
   svg,
   [drw("#col", "c", dur=1.2, note="Small collateral channels exist."), show("#l-c", at=0.6),
    show("#pq", "b", pop=True, note="Sudden occlusion: no effective protection."), show("#isch", at=0.6, dur=1.0), show("#l-b", at=0.6),
    hide("#isch", "g", dur=0.8), to("#col", at=0.2, attr={"stroke-width": 11}, dur=1.6, note="Gradual stenosis: collaterals enlarge."), show("#l-g", at=0.6)],
   hidden=["#col", "#pq", "#isch", "#l-c", "#l-b", "#l-g"]),
 WN("{a}They are not rich and effective. {c}Nor are the arteries absolute end-arteries: small channels exist.",
    [W("a", "Rich and effective", "**Minimal** in the normal heart."), W("c", "Absolute end-arteries", "Small channels **do** exist.")]),
 R("Take home. {a}Channels exist, but too small to save the muscle from a sudden block. {answer}Minimal effective collaterals.",
   [("a", "Present but **ineffective**")],
   "B · **Minimal effective**"),
])
