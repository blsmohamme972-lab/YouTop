from sb import *
from atlas import *

svg = SVG("-60 40 1080 900", coarct() + f"""
  <g id="cut"><path d="M640 236 L700 226" stroke="#25282D" stroke-width="8" stroke-linecap="round"/></g>
  <path id="flap" d="M650 262 C680 200 676 160 676 116" fill="none" stroke="#E7A193" stroke-width="40" stroke-linecap="round"/>
  <path id="flapd" d="M690 300 C720 380 730 450 728 540" fill="none" stroke="#E7A193" stroke-width="40" stroke-linecap="round" opacity="0"/>
  {lab("l-s", -40, 120, ["The left subclavian", "artery"], (676, 160), "", frm=(200, 130))}
  {lab("l-d", -40, 120, ["is divided, opened,", "and turned down"], cls="hl")}
  {lab("l-p", -40, 120, ["as a patch over the", "narrowing: best up", "to 10 years of age"], cls="good")}
""")

save(122, "Coarctation repair", "122", [
 Q("The question. A 6-year-old is considered for repair of a late-diagnosed coarctation. Which statement about coarctation surgery is correct?",
   "Coarctation surgery: which statement is **correct**?"),
 A("The correct answer is {reveal}C. {state}The subclavian flap suits children under 10 years.",
   ["A residual gradient is due to arch hypoplasia", "Declamping syndrome causes hypoxia from duct ligation", "Subclavian flap is best under 10 years", "Intercostals are best ligated and divided", "Distal arch hypoplasia: modified Norwood"], 2,
   "**Subclavian flap**: children under 10."),
 DIV,
 D("Turning the subclavian down",
   "{s}In the subclavian flap repair, the left subclavian artery {d}is divided, opened, and turned down {p}over the narrowed segment, as a patch. It suits children up to the age of 10. Older children and adults are better treated with an interposition graft.",
   svg,
   [pulse("#flap", "s", times=2, scale=1.0, note="Left subclavian artery."), show("#l-s", at=0.3),
    show("#cut", "d", pop=True, note="Divided distally and opened longitudinally."), hide("#flap", at=0.6, dur=0.5), show("#flapd", at=0.8, opacity=1, dur=0.8), hide("#l-s", dur=0.2), show("#l-d", at=0.3),
    hide("#co", "p", dur=1.0, note="Flap aortoplasty: best for children up to 10 years."), hide("#l-d", dur=0.2), show("#l-p", at=0.3)],
   hidden=["#cut", "#l-s", "#l-d", "#l-p"]),
 P("The other statements",
   "{a}Intercostal arteries are friable, and are best controlled with small temporary clamps, not divided. {b}The declamping syndrome is ventricular fibrillation, not hypoxia; release the clamp slowly. {c}A residual gradient usually means an incompletely resected shelf.",
   [I("a", "Intercostals: **temporary clamps**"), I("b", "Declamping: **VF**; release slowly", tone="bad", icon="alert"), I("c", "Residual gradient: a **shelf** left")]),
 R("Take home. {a}A child's own subclavian makes a living patch. {answer}The subclavian flap is best for children under 10.",
   [("a", "Older patients: **interposition graft**")],
   "C · **Subclavian flap under 10**"),
])
