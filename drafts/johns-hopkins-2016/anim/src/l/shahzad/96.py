from sb import *
from atlas import *

TR = '<g id="tr">' + tube("M512 -160 L512 250 C512 290 420 330 300 380 M512 250 C512 290 610 330 740 380", 74, "neu", cap="round") + '</g>'
RINGS = "".join(f'<path d="M478 {y} L546 {y}" stroke="#BBB5A9" stroke-width="7"/>' for y in range(-140, 240, 36))
BIG = "M152 332 C300 312 520 300 650 318 C720 302 800 312 872 338"
svg = SVG("-190 -200 1120 1100", ext(back=TR + RINGS) + f"""
  <g id="big">{tube(BIG, 150, "ven", cap="round")}{tube("M592 506 C596 432 612 372 652 318", 150, "ven", cap="round")}</g>
  {lab("l-n", -170, -150, ["Usually in Fallot the", "pulmonary arteries", "are small"], cls="")}
  {lab("l-b", -170, -150, ["With an absent pulmonary", "valve they are huge,", "almost aneurysmal"], cls="hl")}
  {lab("l-t", -170, -150, ["They lie on the trachea", "and the bronchi, and", "squeeze them"], (512, 200), "bad", frm=(150, -80))}
  {lab("l-m", -170, 820, ["tracheomalacia; severe respiratory distress"], cls="s", lh=30)}
""")

save(96, "Tetralogy with absent pulmonary valve", "96", [
 Q("The question. In tetralogy of Fallot with dilated, tortuous pulmonary arteries, what causes the severe respiratory distress?",
   "Fallot with **huge, tortuous pulmonary arteries**: severe respiratory distress is due to"),
 A("The correct answer is {reveal}B. {state}Tracheal compression.",
   ["Vascular ring", "Tracheal compression", "Large VSD", "RV hypertrophy", "Pulmonary stenosis"], 1,
   "The arteries **compress the trachea**."),
 DIV,
 D("Arteries on the airway",
   "{n}In tetralogy of Fallot, the pulmonary arteries are usually small. {b}At the other extreme, as with an absent pulmonary valve, they are hugely dilated, almost aneurysmal. {t}These arteries lie across the trachea and the main bronchi, and compress them. {m}The result is tracheomalacia, and severe respiratory distress.",
   svg,
   [show("#l-n", "n", note="Typical TOF: small pulmonary arteries."),
    show("#big", "b", dur=1.2, note="TOF with absent pulmonary valve: aneurysmal pulmonary arteries."), hide("#l-n", dur=0.2), show("#l-b", at=0.3),
    pulse("#tr", "t", times=3, scale=0.97, note="Compression of the trachea and main bronchi."), hide("#l-b", dur=0.2), show("#l-t", at=0.3),
    show("#l-m", "m", note="Tracheobronchomalacia.")],
   hidden=["#big", "#l-n", "#l-b", "#l-t", "#l-m"]),
 WN("Why not the others? {a}A vascular ring also compresses the trachea, but it is an anomaly of the arch vessels encircling it; here the arteries are simply huge. {c}The VSD, the hypertrophy {e}and the stenosis are part of the tetralogy, but do not obstruct the airway.",
    [W("a", "A · vascular ring", "an **arch** anomaly"), W("c", "C, D · VSD, hypertrophy", "do not touch the **airway**"), W("e", "E · pulmonary stenosis", "makes the arteries **small**")]),
 R("Take home. {a}Huge pulmonary arteries sit on the airway. {answer}The distress is from tracheal compression.",
   [("a", "Absent pulmonary valve: **airway compression**")],
   "B · **Tracheal compression**"),
])
