from sb import *
from atlas import *

svg = SVG("-60 40 1160 900", coarct() + f"""
  <path id="wire" d="M760 940 L760 520 C756 440 730 380 690 330" fill="none" stroke="#4E545B" stroke-width="7" stroke-linecap="round"/>
  <g id="flap"><path d="M698 486 L736 456" stroke="#25282D" stroke-width="8" stroke-linecap="round"/></g>
  <path id="fd" d="M760 300 C770 380 776 440 760 500 L740 900" fill="none" stroke="none"/>
  {lab("l-w", 820, 300, ["the wire lifts", "a 2-mm flap"], (720, 468), "bad", frm=(816, 310))}
  {lab("l-f", 820, 300, ["flow pushes", "the flap back:", "it closes"], cls="good")}
  {lab("l-o", -40, 120, ["stable, no symptoms:", "stop the study,", "observe, follow up"], cls="good")}
""")

save(73, "Iatrogenic dissection", "73", [
 Q("The question. During an elective catheterization, the femoral guide wire raises a two-millimetre flap just past the left subclavian artery. The patient is stable, with no symptoms. What is best now?",
   "A **2-mm wire flap** past the left subclavian; stable, no symptoms. Best now?", facts=["Elective catheterization", "0.2 cm flap distal to the left subclavian", "Stable, asymptomatic"]),
 A("The correct answer is {reveal}D. {state}Observe the patient.",
   ["Continue the catheterization", "Left thoracotomy", "CT scan to size the tear", "Observe patient", "Emergency TEVAR"], 3,
   "A small wire flap in a well patient: **observe**."),
 DIV,
 D("The flow closes it",
   "{w}The wire comes up from the femoral artery, against the flow, and lifts a tiny flap. {f}But blood in the aorta flows downward, so it pushes the flap back against the wall, and it closes. Most such tears seal by themselves. {o}So the catheterization is stopped and repeated later, and the patient is watched.",
   svg,
   [hide("#co", at=0.0, dur=0.1), drw("#wire", "w", dur=1.4, note="Retrograde wire from the femoral artery."), show("#flap", at=1.2, pop=True), show("#l-w", at=1.4),
    hide("#wire", "f", dur=0.4, note="Antegrade flow folds the flap back: most iatrogenic flaps seal."), flow("#fd", at=0.3, count=6, dur=1.4, color="#C0392B", r=8), to("#flap", at=0.8, rotation=40, svgOrigin="698 486", dur=1.4), hide("#l-w", dur=0.2), show("#l-f", at=0.4),
    show("#l-o", "o", note="Abandon and reschedule the study; observe and follow up.")],
   hidden=["#wire", "#flap", "#l-w", "#l-f", "#l-o"]),
 WN("Why not the others? {a}Going on risks enlarging the tear. {b}Surgery, {e}or an emergency stent, are not needed for a small, stable flap. {c}And the patient is well: observation is enough for now.",
    [W("a", "A · continue", "**stop**, repeat later"), W("b", "B · thoracotomy", "**not** needed"), W("e", "E · emergency TEVAR", "**not** needed")]),
 R("Take home. {a}Retrograde flap, antegrade flow: it seals. {answer}Observe the patient.",
   [("a", "Small wire flap, stable: **watch**")],
   "D · **Observe**"),
])
