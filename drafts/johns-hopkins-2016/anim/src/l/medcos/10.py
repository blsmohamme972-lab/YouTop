from sb import *
from atlas import *
from parts import badge, axes

def pw(x0, ys, yd, n=3, p=230, fall=0.45):
    m = ys + (yd - ys) * fall; d = f"M{x0} {yd}"
    for k in range(n):
        x = x0 + k * p
        d += f" C{x + 18} {yd} {x + 26} {ys} {x + 52} {ys} C{x + 82} {ys} {x + 92} {m:.0f} {x + 106} {m:.0f} C{x + 150} {m + 8:.0f} {x + 190} {yd} {x + p} {yd}"
    return d
WAV = "".join(f'<path d="M{850 + k * 26} 560 C{872 + k * 26} 590 {872 + k * 26} 640 {850 + k * 26} 670" fill="none" stroke="#2D6CB0" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
svg1 = SVG("-60 40 1300 920", coarct() + tube("M330 900 C400 800 500 690 604 622", 64, "ven", "pa") + f"""
  <path id="fd" d="M724 470 C696 520 656 566 620 600 C560 650 480 740 400 840" fill="none" stroke="none"/>
  <g id="mur">{WAV}</g>
  {lab("l-d", 940, 380, ["the duct stays open:", "aorta → pulmonary", "artery"], (660, 560), "bad", frm=(934, 374))}
  {badge("b-l", -40, 120, "lungs flooded: cannot wean", "#C0392B")}
  {lab("l-m", 940, 560, ["continuous", "machinery murmur"], cls="hl")}
  <text class="s" x="330" y="950" text-anchor="middle">pulmonary artery</text>
""")
svg2 = SVG("80 60 1060 860", axes(140, 820, 1100, 120, "time", "pressure") + f"""
  <path id="wn" d="{pw(170, 200, 380)}" fill="none" stroke="#8F8A80" stroke-width="7" stroke-linecap="round"/>
  <path id="wp" d="{pw(170, 470, 780, fall=0.75)}" fill="none" stroke="#C0392B" stroke-width="8" stroke-linecap="round"/>
  <text class="s" x="900" y="250">normal pulse</text>
  {lab("l-w", 880, 520, ["wide pulse pressure:", "the diastolic run-off", "into the duct"], cls="bad")}
  {badge("b-b", 200, 860, "bounding pulses · hyperactive precordium", "#C0392B")}
""")

save(10, "A significant PDA", "10", [
 Q("The question. A premature infant with hyaline membrane disease cannot be weaned from the ventilator. Which findings suggest a haemodynamically significant patent ductus?",
   "Premature infant who **cannot be weaned**: which findings suggest a **significant PDA**?"),
 A("The answers are {reveal}A and B. {state}A continuous murmur, and a hyperactive precordium with bounding pulses.",
   ["Continuous murmur", "Hyperactive precordium, bounding pulses", "Jaundice", "Diminished femoral pulses"], [0, 1],
   "**Continuous murmur**, **bounding pulses**."),
 DIV,
 D("Aorta into lung",
   "{d}The duct stays open, and blood runs from the aorta into the pulmonary artery. {l}The extra flow floods the lungs, so the infant cannot be weaned. {m}Flow through the duct in systole and diastole gives a continuous, machinery murmur.",
   svg1,
   [show("#l-d", "d", at=0.3), flow("#fd", at=0.2, count=8, dur=2.0, color="#C0392B", r=8, note="Left-to-right shunt through the duct."),
    show("#b-l", "l", pop=True, note="Pulmonary overcirculation: ventilator dependence."), pulse("#pa", at=0.3, times=2, scale=1.03),
    show("#mur", "m", dur=0.4, note="Continuous machinery murmur."), pulse("#mur", at=0.5, times=3, scale=1.1), show("#l-m", at=0.4)],
   hidden=["#co", "#mur", "#l-d", "#b-l", "#l-m"]),
 D("Bounding pulses",
   "{n}A normal pulse falls gently in diastole. {w}With a large duct, blood runs off into the lungs in diastole. The diastolic pressure falls low, so the pulse pressure is wide. {b}The pulses bound, and the precordium is hyperactive.",
   svg2,
   [drw("#wn", "n", dur=1.6), drw("#wp", "w", dur=1.8, note="Diastolic run-off: wide pulse pressure."), show("#l-w", at=1.0),
    show("#b-b", "b", pop=True, note="Bounding pulses, hyperactive precordium.")],
   hidden=["#wn", "#wp", "#l-w", "#b-b"]),
 WN("{c}Jaundice has nothing to do with the duct. {d}Weak femoral pulses point to coarctation, not to a duct.",
    [W("c", "Jaundice", "**Unrelated** to the duct."), W("d", "Diminished femoral pulses", "Points to **coarctation**.")]),
 R("Take home. {a}A duct that steals from the aorta floods the lungs. {answer}A continuous murmur and bounding pulses.",
   [("a", "Duct open: **lungs flooded**, cannot wean")],
   "A, B · **murmur** and **bounding pulses**"),
])
