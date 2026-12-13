from sb import *
from atlas import *
from parts import af
from spasm import ste

svg = SVG("60 100 1220 780", f"""
  <path id="fast" d="{af(100, 260, 1060, 22)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  <g id="g1">{gauge("gk", 140, 380, 80, 300, "#2F7D5B", "K+", 0.35)}</g>
  <g id="g2">{gauge("gm", 260, 380, 80, 300, "#C3952E", "Mg++", 0.35)}</g>
  <g id="st"><path d="{ste(440, 560, 360, 3)}" fill="none" stroke="#25282D" stroke-width="5"/><text class="s" x="440" y="460">look for infarction</text></g>
  <path id="slow" d="{af(100, 260, 1060, 9)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  {lab("l-d", 880, 460, ["digitalis slows the", "ventricular rate"], cls="good")}
""")

save(100, "Atrial fibrillation after abdominal surgery", "100", [
 Q("The question. A sixty-five-year-old develops atrial fibrillation with a fast rate and mild hypotension after a partial gastrectomy. Which steps are appropriate?", "**New AF** after gastric surgery: appropriate steps?"),
 A("The answers are {reveal}A, B and D. {state}Correct electrolytes, look for infarction, and slow the rate with digitalis.",
   ["Correct electrolytes and chemistry", "Evaluate for myocardial infarction", "IV lidocaine", "Limit the rate with digitalis", "Immediate cardioversion"], [0, 1, 3], "**A, B, D**."),
 DIV,
 D("Find the cause, slow the rate",
   "{f}New atrial fibrillation after an abdominal operation is often provoked. {e}Low potassium or magnesium, hypoxia, or ischaemia can set it off, so the electrolytes are corrected first. {m}A myocardial infarction must be looked for, because it can present this way. {d}Then the fast ventricular rate is slowed, for example with digitalis.",
   svg,
   [drw("#fast", "f", dur=1.6, note="AF with a rapid ventricular response."),
    show("#g1", "e", dur=0.3), show("#g2", at=0.2, dur=0.3), to("#gkf", at=0.6, attr=gset(380, 300, 0.8), dur=1.0), to("#gmf", at=0.8, attr=gset(380, 300, 0.8), dur=1.0, note="Correct electrolytes."),
    show("#st", "m", dur=0.6, note="Evaluate for myocardial infarction."),
    hide("#fast", "d", dur=0.4), drw("#slow", at=0.4, dur=1.6, note="Rate control with digitalis."), show("#l-d", at=0.8)],
   hidden=["#fast", "#g1", "#g2", "#st", "#slow", "#l-d"]),
 WN("{c}Lidocaine has no role in atrial fibrillation. {e}With only mild hypotension, immediate cardioversion is not needed; it is kept for an unstable patient.",
    [W("c", "IV lidocaine", "**No** role in AF."), W("e", "Immediate cardioversion", "Only if **unstable**.")]),
 R("Take home. {a}Correct, investigate, then control the rate. {answer}A, B and D.",
   [("a", "Electrolytes, **MI**, rate control")],
   "A, B, D"),
])
