from sb import *
from atlas import *
from parts import badge

svg = SVG("-60 0 1440 1000", ext() + f"""
  <path id="flat" d="M80 920 L860 920" stroke="#C0392B" stroke-width="6"/>
  <path id="iv" d="M-40 40 C100 60 220 80 282 100 L282 260" fill="none" stroke="#B8C2CC" stroke-width="5"/>
  {badge("b-e", 940, 300, "epinephrine 1 mg, 3-5 min", "#2F7D5B")}
  {badge("b-p", 940, 380, "pacing, atropine: dropped", "#8F8A80")}
  <g id="b-c">{badge("b-c0", 940, 560, "calcium: no benefit", "#C0392B")}</g>
  {lab("l-a", 940, 130, ["asystole: no electrical", "activity at all,", "the worst outlook"], cls="bad")}
""")

save(3, "Asystole", "3", [
 Q("The question. Which treatment would be least effective for asystole?", "**Asystole**: which treatment is **least effective**?"),
 A("The answer is {reveal}C. {state}Intravenous calcium gluconate.",
   ["External pacemaker", "IV epinephrine, 10 mL of 1:10,000", "IV calcium gluconate, 10 mL of 10%", "IV atropine, 0.5 mg"], 2, "**Calcium** is the least effective."),
 DIV,
 D("A flat line",
   "{a}Asystole is a flat line: no electrical activity at all, and the worst outlook of all arrest rhythms. {e}Epinephrine is the main drug, one milligram, repeated every three to five minutes. {p}In the book's era a pacemaker and atropine were also tried; both have since been dropped from routine use. {c}Calcium has no benefit in asystole.",
   svg,
   [drw("#flat", "a", dur=2.0, note="Asystole: no electrical activity."), to("#vent", at=0.6, opacity=0.6, dur=1.0), show("#l-a", at=0.4),
    show("#b-e", "e", pop=True, note="Epinephrine 1 mg IV every 3-5 min."), flow("#iv", at=0.4, count=4, dur=1.4, color="#2F7D5B", r=10),
    show("#b-p", "p", pop=True, note="Pacing and atropine: older practice, no longer routine."),
    show("#b-c", "c", pop=True, note="Calcium: no benefit in asystole.")],
   hidden=["#b-e", "#b-p", "#b-c", "#l-a"]),
 TB("When calcium does help", "{a}Calcium is given for a high potassium, {b}a low calcium, {c}or an overdose of a calcium channel blocker. Not for asystole itself.",
    ["Give calcium for", "Why"],
    [ROW(["**Hyperkalaemia**", "steadies the membrane"], "a"), ROW(["**Hypocalcaemia**", "replaces what is missing"], "b"), ROW(["**Calcium-blocker** overdose", "overcomes the block"], "c")]),
 R("Take home. {a}Epinephrine is the drug of asystole. {answer}Calcium is the least effective: it does nothing here.",
   [("a", "Asystole: **epinephrine**")],
   "C · **Calcium gluconate**"),
])
