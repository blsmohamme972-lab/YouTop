from sb import *
from atlas import *
from parts import badge

GY, GH = 520, 300
svg = SVG("-190 0 1120 980", ext() + f"""
  {gauge("ci", -170, GY, 80, GH, "#2F7D5B", "index", 0.3)}
  {gauge("sv", -60, GY, 80, GH, "#C0392B", "SVR", 0.9)}
  {gauge("wp", 50, GY, 80, GH, "#2D6CB0", "wedge", 0.55)}
  {badge("b-m", -170, 920, "milrinone", "#2F7D5B")}
  {lab("l-l", -170, 110, ["Index 1.8, pressure 80:", "low output"], cls="bad")}
  {lab("l-s", -170, 110, ["SVR 2,800: the ventricle", "pushes against a", "heavy afterload"], cls="bad")}
  {lab("l-w", -170, 110, ["Wedge 15: filled", "enough; no more fluid"], cls="hl")}
  {lab("l-m", -170, 110, ["Milrinone: stronger", "beat, lower afterload,", "lower wedge"], cls="good")}
""")

save(105, "Low cardiac output after CABG", "105", [
 Q("The question. After CABG, a patient has a cardiac index of 1.8, systolic pressure 80, systemic vascular resistance 2,800 and a wedge of 15, on renal dopamine. What would you do?",
   "Post-CABG: **CI 1.8**, SBP 80, **SVR 2,800**, wedge 15. You would", facts=["CI 1.8", "SBP 80", "SVR 2,800", "Wedge 15", "On renal dopamine"]),
 A("The correct answer is {reveal}A. {state}Start milrinone.",
   ["Start milrinone", "Start dobutamine", "Give fluids", "Start epinephrine", "Insert a balloon pump"], 0,
   "**Milrinone**."),
 DIV,
 D("Reading the numbers",
   "{l}A cardiac index of 1.8 with a pressure of 80 is a low output state. {s}A resistance of 2,800 is very high: the ventricle is working against a heavy afterload. {w}A wedge of 15 shows that filling is adequate, so more fluid will not help. {m}Milrinone gives both inotropy and afterload reduction: the output rises, and the resistance and the wedge fall.",
   svg,
   [pulse("#cif", "l", times=2, note="Low cardiac output state."), show("#l-l", at=0.3),
    pulse("#svf", "s", times=2, note="High systemic vascular resistance: high afterload."), hide("#l-l", dur=0.2), show("#l-s", at=0.3),
    pulse("#wpf", "w", times=2, note="Adequate filling: wedge 15."), hide("#l-s", dur=0.2), show("#l-w", at=0.3),
    show("#b-m", "m", pop=True, note="Milrinone (PDE-3 inhibitor): inodilator."), to("#cif", at=0.4, attr=gset(GY, GH, 0.65), dur=2.0), to("#svf", at=0.4, attr=gset(GY, GH, 0.5), dur=2.0), to("#wpf", at=0.4, attr=gset(GY, GH, 0.4), dur=2.0), hide("#l-w", dur=0.2), show("#l-m", at=0.3)],
   hidden=["#b-m", "#l-l", "#l-s", "#l-w", "#l-m"]),
 WN("Why not the others? {b}Dobutamine is the tempting choice, {d}and adrenaline the forceful one, but here the afterload must come down. {c}Fluids will not help a full ventricle. {e}A balloon pump is kept for when drugs fail.",
    [W("b", "B · dobutamine", "less **afterload** reduction"), W("d", "D · epinephrine", "raises the **afterload**"), W("c", "C · fluids", "wedge already **15**"), W("e", "E · balloon pump", "when **drugs fail**")]),
 R("Take home. {a}Low output, high resistance, adequate filling: an inodilator. {answer}Start milrinone.",
   [("a", "Low CI + high SVR: **milrinone**")],
   "A · **Milrinone**"),
])
