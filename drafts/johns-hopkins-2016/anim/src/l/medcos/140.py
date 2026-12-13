from sb import *
from atlas import *
from h4 import h4

VW = "M-180 820 L-140 820 C-120 800 -110 800 -100 820 L-60 820 C-40 820 -30 700 -10 690 C10 690 20 800 40 820 L140 820"
svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="rup"><path d="M716 586 L700 640" stroke="#C0392B" stroke-width="7" stroke-linecap="round"/><path d="M690 660 C700 700 720 720 740 740" fill="none" stroke="#8C3B30" stroke-width="10" stroke-linecap="round"/></g>
  <path id="vw" d="{VW}" fill="none" stroke="#C0392B" stroke-width="5"/>
  <g id="bal"><rect x="960" y="560" width="240" height="70" rx="35" fill="#2D6CB0"/><text x="1080" y="606" text-anchor="middle" style="fill:#FBF9F4;font-size:28px;font-weight:700">balloon pump</text></g>
  {lab("l-r", 870, 140, ["day four: a papillary", "muscle tears; the mitral", "valve leaks acutely"], (716, 600), "bad")}
  {lab("l-v", 130, 640, ["giant V waves in the", "wedge, no O2 step-up"], cls="bad", anchor="end")}
  {lab("l-b", 870, 680, ["then catheterization", "and early repair"], cls="good")}
""")

save(140, "Shock four days after an infarction", "140", [
 Q("The question. Four days after a transmural infarction, a seventy-four-year-old develops hypotension and failure. Which statements are true?", "Shock **day 4** after MI: which are true?"),
 A("The answers are {reveal}A and C. {state}Place a balloon pump and catheterize; giant V waves without a step-up suggest papillary muscle rupture.",
   ["Balloon pump and catheterization", "Posterior MI: most likely a VSD", "Giant V waves, no step-up: papillary rupture", "Delay VSD repair"], [0, 2], "**A** and **C**."),
 DIV,
 D("A torn muscle",
   "{r}A few days after a transmural infarction, a papillary muscle can tear, and the mitral valve leaks suddenly. {v}The wedge tracing shows giant V waves, and there is no oxygen step-up in the right heart, which would point to a ventricular septal defect instead. {b}A balloon pump supports the patient through catheterization and early repair.",
   svg,
   [show("#rup", "r", dur=0.6, note="Papillary muscle rupture."), flow("#f-mr", at=0.6, count=6, dur=1.4, color="#C0392B", r=8), show("#l-r", at=0.6),
    drw("#vw", "v", dur=1.4, note="Giant V waves; no O2 step-up."), show("#l-v", at=0.6),
    show("#bal", "b", pop=True, note="IABP, then catheterization."), show("#l-b", at=0.4)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#rup", "#vw", "#bal", "#l-r", "#l-v", "#l-b"]),
 WN("{b}The book does not tie a posterior infarction most often to a septal rupture. {d}A post-infarction VSD is repaired early, not delayed.",
    [W("b", "Posterior: VSD", "**Not** the book's teaching."), W("d", "Delay VSD repair", "Repair **early**.")]),
 R("Take home. {a}Support, catheterize, and read the V waves. {answer}A and C.",
   [("a", "**Giant V**, no step-up: papillary rupture")],
   "A, C"),
])
