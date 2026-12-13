from sb import *
from atlas import *

ROWS = [("empty, beating", 1.0), ("fibrillating", 0.86), ("arrested, warm", 0.52), ("arrested, cold", 0.34), ("potassium arrest", 0.16)]
X0, W = 400, 520
bar = lambda i, y, f, c: f'<rect id="{i}" x="{X0}" y="{y}" width="{W * f:.0f}" height="64" rx="12" fill="{c}"/>'
body = "".join(f'<text class="s" x="{X0 - 20}" y="{250 + k * 110}" text-anchor="end">{t}</text>' + bar(f"r{k}", 208 + k * 110, f, "#C97868" if k < 4 else "#2F7D5B") for k, (t, f) in enumerate(ROWS))
svg = SVG("40 120 920 760", DEFS + f"""
  <text class="s" x="{X0}" y="170">myocardial oxygen demand</text>{body}
  {lab("l-k", X0, 830, ["the least: arrested with potassium"], cls="good")}
""")

save(66, "Myocardial protection", "66", [
 Q("The question. Which leads to the greatest reduction in myocardial oxygen demand?",
   "Which gives the **greatest fall in myocardial O₂ demand**?"),
 A("The correct answer is {reveal}C. {state}Hyperkalaemic cardiac arrest.",
   ["Empty beating heart", "Fibrillating heart", "Hyperkalaemic cardiac arrest", "Hypothermic arrest", "Normothermic arrest"], 2,
   "**Potassium arrest** needs the least oxygen."),
 DIV,
 D("How much oxygen each heart needs",
   "{a}An empty beating heart still needs a lot of oxygen, {b}and a fibrillating heart about as much. {c}Stopping the heart lowers the need, {d}and cooling lowers it further. {k}But the least of all is the heart arrested with potassium: this is why cardioplegia is used.",
   svg,
   [show("#r0", "a", dur=0.8, note="The empty beating heart: high demand."), show("#r1", "b", dur=0.8, note="Ventricular fibrillation: also high."),
    show("#r2", "c", dur=0.8, note="Arrest lowers demand."), show("#r3", "d", dur=0.8, note="Hypothermia lowers it further."),
    show("#r4", "k", dur=0.8, note="Hyperkalaemic (cardioplegic) arrest: the lowest demand."), pulse("#r4", at=0.8, times=2, scale=1.03), show("#l-k", at=0.6)],
   hidden=["#r0", "#r1", "#r2", "#r3", "#r4", "#l-k"]),
 P("The weak layer",
   "{a}The inner layer of the left ventricle, the subendocardium, is fed only in diastole. {b}So it is the first to suffer if the heart is short of oxygen during the operation, and function is depressed afterwards.",
   [I("a", "LV **subendocardium**: fed only in diastole"), I("b", "Too little O₂: subendocardial **injury**", tone="bad", icon="alert")]),
 R("Take home. {a}Stop it with potassium, and it barely needs oxygen. {answer}Hyperkalaemic cardiac arrest gives the greatest reduction.",
   [("a", "Cardioplegia = **least demand**")],
   "C · **Hyperkalaemic arrest**"),
])
