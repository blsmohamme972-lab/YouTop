from sb import *
from atlas import *

BACK = "M180 300 C220 200 780 200 820 300 C880 460 760 760 500 860 C240 760 120 460 180 300 Z"
svg = SVG("60 100 1220 820", f"""
  <path d="{BACK}" fill="#F0B9A8" stroke="#B0584C" stroke-width="5"/>
  <path d="M160 420 C300 400 700 400 840 420" fill="none" stroke="#E8D2B0" stroke-width="30" opacity=".7"/>
  <text class="s" x="500" y="260" text-anchor="middle">heart from behind</text>
  <g id="rca">{tube("M160 420 C280 410 420 408 500 412", 14, "art", cap="round")}</g>
  <g id="cx">{tube("M840 420 C740 410 620 408 560 412", 12, "art", cap="round")}</g>
  <g id="pda">{tube("M500 412 C500 540 510 680 500 820", 12, "art", cap="round")}</g>
  <g id="avn">{tube("M500 412 C496 370 492 340 488 310", 7, "art", cap="round")}<circle cx="488" cy="300" r="14" fill="#F2CB5C" stroke="#7A5A12" stroke-width="3"/></g>
  {lab("l-r", 860, 220, ["in 80-85%, the right", "coronary reaches the crux:", "right dominance"], (420, 410), "")}
  {lab("l-p", 860, 520, ["it gives the posterior", "descending artery"], (505, 640), "")}
  {lab("l-a", 860, 720, ["and at the crux, the", "AV nodal artery"], (490, 320), "good")}
""")

save(133, "The artery to the AV node", "133", [
 Q("The question. Which statement about the heart's vascular anatomy is true?", "Cardiac **vascular anatomy**: which is true?"),
 A("The answer is {reveal}B. {state}The posterior descending artery region gives off the AV nodal artery.",
   ["PDA from the circumflex in 80-85%", "The PDA gives off the AV nodal artery", "Great cardiac vein runs with the RCA", "Thebesian veins: ventricles only"], 1, "**B**."),
 DIV,
 D("At the crux",
   "{r}In eighty to eighty-five percent of hearts, the right coronary runs around the back to the crux: right dominance. {p}There it gives the posterior descending artery. {a}And at the crux, close to that origin, the artery to the atrioventricular node arises, as the book puts it, from the posterior descending artery.",
   svg,
   [show("#rca", "r", dur=0.8), show("#cx", at=0.3, dur=0.6, note="Right dominance in 80-85%."), show("#l-r", at=0.6),
    show("#pda", "p", dur=0.8, note="The posterior descending artery."), show("#l-p", at=0.6),
    show("#avn", "a", dur=0.6, note="The AV nodal artery at the crux."), pulse("#avn", at=0.6, times=2, scale=1.08), show("#l-a", at=0.6)],
   hidden=["#rca", "#cx", "#pda", "#avn", "#l-r", "#l-p", "#l-a"]),
 WN("{a}The posterior descending artery comes from the right coronary in most hearts, not the circumflex. {c}The great cardiac vein runs with the left anterior descending. {d}Thebesian veins drain into all four chambers.",
    [W("a", "PDA from the circumflex", "From the **right** in most."), W("c", "Great cardiac vein with the RCA", "With the **LAD**."), W("d", "Thebesian: ventricles only", "**All four** chambers.")]),
 R("Take home. {a}The dominant artery feeds the node at the crux. {answer}B.",
   [("a", "**AV nodal artery** at the crux")],
   "B · **AV nodal artery**"),
])
