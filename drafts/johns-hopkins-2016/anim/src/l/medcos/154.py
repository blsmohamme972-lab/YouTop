from sb import *
from atlas import *
from pace import torso
from parts import ecg, vt, vf

def spikes(x0, y, n, gap=22):
    return "".join(f'<path d="M{x0 + k * gap} {y - 70} L{x0 + k * gap} {y + 10}" stroke="#2D6CB0" stroke-width="5"/>' for k in range(n))
svg = SVG("160 80 1440 860", torso() + f"""
  <path id="hrt" d="M500 470 C440 420 380 470 410 540 C430 590 480 630 500 660 C520 630 580 590 600 540 C620 470 560 420 500 470 Z" fill="#E8A598" stroke="#B4544A" stroke-width="5"/>
  <g id="icd"><rect x="560" y="250" width="140" height="100" rx="30" fill="#B9BEC6" stroke="#565A61" stroke-width="4"/><path d="M600 340 C560 400 520 470 500 600" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/><circle cx="500" cy="600" r="10" fill="#2C2F34"/></g>
  <path id="t-vt" d="{vt(860, 300, 260, 5)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  <g id="atp">{spikes(1130, 300, 6)}</g>
  <path id="t-s1" d="{ecg(1260, 300, 300, 2)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  <path id="t-vf" d="{vf(860, 620, 300, 16)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  <path id="zap" d="M1200 520 L1170 610 L1210 610 L1180 700" fill="none" stroke="#E3A33B" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>
  <path id="t-s2" d="{ecg(1260, 620, 300, 2)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  {lab("l-a", 860, 200, ["VT: antitachycardia pacing"], cls="good")}
  {lab("l-f", 860, 760, ["VF: a shock"], cls="good")}
""")

save(154, "The implantable defibrillator", "154", [
 Q("The question. A sixty-two-year-old woman, non-inducible at EP study, has poor left ventricular function without an aneurysm. Which statements about the implantable defibrillator are true?", "**AICD**: which are true?"),
 A("The answers are {reveal}B and E. {state}In the book, it halves mortality compared with drugs, and it can pace a tachycardia away as well as shock.",
   ["Only recognizes VF, not VT", "50% better mortality than drugs", "Poor LV function: contraindication", "Not for transplant candidates", "Antitachycardia pacing and shocks"], [1, 4], "**B** and **E**."),
 DIV,
 D("A guard in the chest",
   "{i}The device sits under the skin of the chest, with a lead in the right ventricle. {v}When it sees ventricular tachycardia, it can first try a quick burst of pacing, which often ends it, painlessly. {f}When it sees fibrillation, it delivers a shock.",
   svg,
   [show("#hrt", "i", dur=0.4), show("#icd", at=0.4, dur=0.8),
    drw("#t-vt", "v", dur=1.0), show("#atp", at=1.0, dur=0.4), drw("#t-s1", at=1.4, dur=0.8, note="Antitachycardia pacing."), show("#l-a", at=0.6),
    drw("#t-vf", "f", dur=1.2), show("#zap", at=1.2, pop=True), drw("#t-s2", at=1.5, dur=0.8, note="A shock for fibrillation."), show("#l-f", at=0.6)],
   hidden=["#hrt", "#icd", "#t-vt", "#atp", "#t-s1", "#t-vf", "#zap", "#t-s2", "#l-a", "#l-f"]),
 NUM("Against drugs",
   "{n}In the book, when a defibrillator is appropriate, it improves mortality by about half compared with drug therapy.",
   "n", "50", "%", None, "better mortality than drug therapy"),
 WN("{a}It recognises tachycardia, not only fibrillation. {c}Poor ventricular function is a reason to fit one, not a contraindication. {d}And it is often used as a bridge while patients wait for a transplant.",
    [W("a", "Only recognizes VF", "It treats **VT** too."), W("c", "Poor LV: contraindication", "**Not** a contraindication."), W("d", "Not for transplant waiting", "Often a **bridge**.")]),
 R("Take home. {a}Pace the tachycardia, shock the fibrillation. {answer}B and E.",
   [("a", "AICD: **pacing** for VT, **shock** for VF")],
   "B, E"),
])
