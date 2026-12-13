from sb import *
from atlas import *

svg = SVG("60 100 1180 820", f"""
  <g id="g1">{gauge("gk", 160, 240, 90, 420, "#2D6CB0", "kidney", 0.8)}</g>
  <g id="g2">{gauge("gp", 320, 240, 90, 420, "#2F7D5B", "K+", 0.8)}</g>
  <g id="g3">{gauge("gm", 480, 240, 90, 420, "#C3952E", "Mg++", 0.8)}</g>
  <g id="g4">{gauge("gd", 680, 240, 90, 420, "#C0392B", "digoxin", 0.3)}</g>
  {lab("l-a", 840, 300, ["after surgery, the", "kidneys, potassium and", "magnesium shift"], cls="")}
  {lab("l-t", 840, 560, ["digoxin builds up:", "toxicity is common", "in the elderly"], cls="bad")}
""")

save(97, "Inotropes in the elderly after surgery", "97", [
 Q("The question. Which inotropes are safe for elderly patients with mild congestive heart failure after an operation?", "Elderly, mild **postoperative heart failure**: safe inotropes?"),
 A("The answers are {reveal}B, C, D and E. {state}Dopamine, amrinone, milrinone and dobutamine.", ["Digitalis compounds", "Dopamine", "Amrinone", "Milrinone", "Dobutamine"], [1, 2, 3, 4],
   "All but **digitalis**."),
 DIV,
 D("A narrow margin",
   "{a}After an operation, an elderly patient's kidney function, potassium and magnesium all shift. {t}Digitalis has a narrow margin of safety: it builds up, and low potassium and magnesium make the heart more sensitive to it. Toxicity is common.",
   svg,
   [show("#g1", "a", dur=0.3), show("#g2", at=0.2, dur=0.3), show("#g3", at=0.4, dur=0.3),
    to("#gkf", at=0.8, attr=gset(240, 420, 0.45), dur=1.0), to("#gpf", at=1.0, attr=gset(240, 420, 0.4), dur=1.0), to("#gmf", at=1.2, attr=gset(240, 420, 0.4), dur=1.0, note="Renal function, K+ and Mg++ fall."), show("#l-a", at=1.0),
    show("#g4", "t", dur=0.3), to("#gdf", at=0.4, attr=gset(240, 420, 0.95), dur=1.6, note="Digoxin accumulates: toxicity."), show("#l-t", at=1.0)],
   hidden=["#g1", "#g2", "#g3", "#g4", "#l-a", "#l-t"]),
 CMP("Which to use",
   "{s}Dopamine, dobutamine, and the phosphodiesterase inhibitors amrinone and milrinone can be used safely, at the lowest effective dose, with monitoring. {d}Digitalis compounds are best avoided.",
   SIDE("s", "Safe, monitored", "good", ["Dopamine", "Dobutamine", "Amrinone, milrinone"]),
   SIDE("d", "Avoid", "bad", ["Digitalis: narrow margin"])),
 R("Take home. {a}The elderly kidney and shifting salts make digoxin dangerous. {answer}B, C, D and E.",
   [("a", "Avoid **digitalis** post-op in the elderly")],
   "B, C, D, E"),
])
