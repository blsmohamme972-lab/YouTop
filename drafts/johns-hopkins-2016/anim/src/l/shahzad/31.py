from sb import *
from atlas import *
from parts import badge

GY, GH = 260, 520
TOX = lambda y: f'M60 {y} L640 {y}'
svg = SVG("0 150 1000 780", DEFS + f"""
  {gauge("gd", 260, GY, 140, GH, "#E6B94F", "digoxin in the blood", 0.42)}
  <g id="tox"><path d="{TOX(420)}" stroke="#C0392B" stroke-width="5" stroke-dasharray="14 10"/><text class="bad" x="60" y="406">toxic</text></g>
  {badge("b-d", 640, 300, "digoxin", "#C3952E")}{badge("b-q", 640, 380, "+ quinidine", "#C0392B")}{badge("b-k", 640, 460, "low potassium", "#8E5C80")}
  {lab("l-s", 640, 590, ["the same dose", "was safe before"], cls="", lh=34)}
  {lab("l-q", 640, 590, ["quinidine raises", "the digoxin level"], cls="bad", lh=34)}
  {lab("l-k", 640, 690, ["low potassium:", "the heart is more", "sensitive"], cls="bad", lh=34)}
""")

save(31, "Antiarrhythmic drugs", "31", [
 Q("The question. Which class one antiarrhythmic drug enhances digitalis toxicity?",
   "Which **class I** antiarrhythmic **enhances digitalis toxicity**?"),
 A("The correct answer is {reveal}E. {state}Quinidine.",
   ["Lidocaine", "Flecainide", "Procainamide", "Disopyramide", "Quinidine"], 4,
   "**Quinidine** raises digoxin levels."),
 DIV,
 D("Over the line",
   "{s}A patient takes digoxin at a dose that keeps the level safely below the toxic line. {q}Add quinidine, a class one A drug, and the plasma digoxin concentration rises, though the dose has not changed. {k}With a low potassium, the heart becomes more sensitive to digitalis, so toxicity comes even sooner.",
   svg,
   [show("#b-d", "s", pop=True, note="A stable digoxin level, below the toxic range."), show("#l-s", at=0.4),
    show("#b-q", "q", pop=True, note="Quinidine increases plasma digoxin concentration."), to("#gdf", at=0.6, attr=gset(GY, GH, 0.78), dur=1.8), to("#gdf", at=1.6, fill="#E8472A", dur=0.6), hide("#l-s", dur=0.2), show("#l-q", at=0.4),
    show("#b-k", "k", pop=True, note="Hypokalaemia sensitises the myocardium to digitalis."), to("#tox", at=0.6, y=110, dur=1.6), show("#l-k", at=0.6)],
   hidden=["#b-d", "#b-q", "#b-k", "#l-s", "#l-q", "#l-k"]),
 P("Class I, in short",
   "{a}Class one drugs block the fast sodium channels. {b}Of these five, quinidine is the one that raises digoxin, and the danger is greatest with a low potassium.",
   [I("a", "Class I: **sodium-channel** blockers"), I("b", "**Quinidine** + digoxin: toxicity, worse with **low K⁺**", tone="bad", icon="alert")]),
 R("Take home. {a}Quinidine pushes digoxin up. {answer}Quinidine enhances digitalis toxicity.",
   [("a", "Digoxin + quinidine: **check the level and K⁺**")],
   "E · **Quinidine**"),
])
