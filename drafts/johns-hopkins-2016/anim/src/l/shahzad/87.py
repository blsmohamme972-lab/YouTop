from sb import *
from atlas import *
from parts import LIMA, badge

ADH = "".join(f'<path d="M{x} {y} C{x + 40} {y - 30} {x + 80} {y + 30} {x + 120} {y}" fill="none" stroke="#A39B8E" stroke-width="7" stroke-linecap="round"/>' for x, y in ((300, 200), (420, 160), (560, 220), (360, 420), (520, 380), (640, 300), (300, 560), (560, 600)))
svg = SVG("-190 0 1120 980", ext() + f"""
  <g id="old">{tube(LIMA, 12, "art", cap="round")}</g>
  <g id="adh">{ADH}</g>
  <g id="st"><rect x="470" y="40" width="70" height="880" rx="30" fill="#EDE6D6" stroke="#9C9384" stroke-width="5" opacity=".9"/></g>
  {gauge("bp", -150, 560, 96, 300, "#C97868", "blood pressure", 0.8)}
  {lab("l-a", -170, 110, ["A second operation:", "adhesions everywhere"], cls="")}
  {lab("l-g", -170, 110, ["a working old graft", "lies under the", "breastbone"], (700, 200), "bad", frm=(100, 200))}
  {lab("l-e", -170, 110, ["An emergency: low", "blood pressure, no", "time for a safe entry"], cls="bad")}
""")

save(87, "Redo coronary bypass", "87", [
 Q("The question. Which factor is associated with the highest risk in redo coronary bypass surgery?",
   "Redo CABG: which factor carries the **highest risk**?"),
 A("The correct answer is {reveal}D. {state}Emergency surgery.",
   ["Female gender", "Age", "Decreased left ventricular function", "Emergency surgery", "COPD"], 3,
   "An **emergency** redo is the most dangerous."),
 DIV,
 D("Re-entering a scarred chest",
   "{a}A second bypass means reopening a chest full of adhesions. {g}Old grafts that still work lie in the way, close behind the breastbone, and can be injured at re-entry. {e}In an emergency, the patient is usually hypotensive, and there is no time for a slow, safe approach to the heart and the aorta.",
   svg,
   [show("#adh", "a", dur=0.8, note="Redo sternotomy: dense adhesions."), show("#st", at=0.4), show("#l-a", at=0.3),
    pulse("#old", "g", times=3, note="Patent grafts at risk during re-entry."), hide("#l-a", dur=0.2), show("#l-g", at=0.3),
    to("#bpf", "e", attr=gset(560, 300, 0.25), dur=2.0, note="Emergency: hypotension and difficult rapid access."), hide("#l-g", dur=0.2), show("#l-e", at=0.3)],
   hidden=["#adh", "#st", "#l-a", "#l-g", "#l-e"]),
 P("All add risk; one adds most",
   "{a}Female sex, age, poor ventricular function and lung disease all add risk to a redo operation. {b}But an emergency adds more than any of them.",
   [I("a", "Female sex, age, **poor LV**, COPD: add risk"), I("b", "**Emergency**: the highest", tone="bad", icon="alert")]),
 R("Take home. {a}A redo is hard; a rushed redo in a hypotensive patient is hardest. {answer}Emergency surgery carries the highest risk.",
   [("a", "Redo CABG: plan it, **don't rush it**")],
   "D · **Emergency surgery**"),
])
