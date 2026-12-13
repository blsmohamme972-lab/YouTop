from sb import *
from atlas import *
from parts import badge

COLL = "".join(f'<path d="M{x} {y} C{x + 40} {y - 30} {x + 80} {y + 30} {x + 120} {y}" fill="none" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/>' for x, y in ((760, 600), (760, 680), (760, 760)))
WAV = "".join(f'<path d="M{860 + k * 24} 470 C{880 + k * 24} 490 {880 + k * 24} 530 {860 + k * 24} 550" fill="none" stroke="#2D6CB0" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
svg = SVG("-60 40 1300 920", coarct() + f"""
  <g id="col">{COLL}</g>
  <g id="mur">{WAV}</g>
  <g id="ars">{tube("M760 420 C800 360 820 280 860 160", 22, "art")}</g>
  {badge("b-a", -40, 120, "arms: high pressure", "#C0392B")}
  {badge("b-f", 560, 905, "femoral pulses: weak, late", "#2D6CB0")}
  {lab("l-m", 920, 420, ["a systolic murmur", "heard at the back,", "between the scapulae"], cls="hl")}
  {lab("l-s", 920, 120, ["an aberrant right", "subclavian below the", "narrowing: left arm", "higher than right"], (840, 200), "", frm=(914, 114))}
""")

save(9, "Coarctation in a young adult", "9", [
 Q("The question. Which may be physical findings in a young adult with coarctation of the aorta?", "Young adult with **coarctation**: which findings may be present?"),
 A("The answers are {reveal}A, B and C. {state}A murmur between the scapulae, weak femoral pulses, and a higher pressure in the left arm than the right.",
   ["Systolic murmur between the scapulae", "Diminished femoral pulses", "Left arm pressure higher than right", "Peripheral cyanosis"], [0, 1, 2],
   "**Murmur at the back**, **weak femorals**, **unequal arms**."),
 DIV,
 D("High above, low below",
   "{p}The narrowing keeps the pressure high above it, in the arms, and low below it: the femoral pulses are weak and late. {m}Flow through the narrowing and through large collateral arteries makes a systolic murmur, heard best at the back, between the scapulae. {s}The arm pressures may differ. If the right subclavian arises below the narrowing, the left arm reads higher.",
   svg,
   [pulse("#co", "p", times=2, scale=1.04), show("#b-a", at=0.4, pop=True, note="High pressure above the coarctation."), show("#b-f", at=1.0, pop=True, note="Weak, delayed femoral pulses."),
    show("#col", "m", dur=0.8, note="Collaterals and the narrowing: interscapular systolic murmur."), show("#mur", at=0.6, dur=0.4), pulse("#mur", at=1.0, times=3, scale=1.1), show("#l-m", at=0.4),
    show("#ars", "s", dur=0.8, note="Aberrant right subclavian below the coarctation: left arm higher."), show("#l-s", at=0.4)],
   hidden=["#col", "#mur", "#ars", "#b-a", "#b-f", "#l-m", "#l-s"]),
 WN("{d}Peripheral cyanosis is not a feature: the blood is fully oxygenated.",
    [W("d", "Peripheral cyanosis", "**Not** a feature of coarctation.")]),
 R("Take home. {a}High above, low below, with a murmur at the back. {answer}A, B and C may all be found.",
   [("a", "Arms high, **femorals weak**, murmur at the back")],
   "A, B, C · all may be found"),
])
