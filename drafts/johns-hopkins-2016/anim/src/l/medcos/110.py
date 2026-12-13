from sb import *
from atlas import *

RIBS = "".join(f'<path d="M80 {y} C200 {y - 30} 300 {y - 30} 380 {y}" fill="none" stroke="#D8D2C4" stroke-width="16" stroke-linecap="round"/>' for y in (300, 400, 500, 600, 700))
svg = SVG("-420 40 1680 880", RIBS + coarct() + f"""
  <g id="col">{"".join(f'<path d="M380 {y} C320 {y - 6} 220 {y - 10} 120 {y - 4}" fill="none" stroke="#C0392B" stroke-width="10" stroke-linecap="round"/><path d="M200 {y + 2} q12 10 24 0 q12 10 24 0" fill="none" stroke="#8C3B30" stroke-width="4"/>' for y in (330, 430, 530, 630))}</g>
  <path id="duf" d="M616 606 C650 574 688 534 714 494 C730 580 740 700 740 860" fill="none" stroke="none"/>
  <path id="up" d="M330 820 C310 600 330 400 430 300 C430 220 420 150 410 110" fill="none" stroke="none"/>
  {lab("l-c", 860, 380, ["the narrowing,", "opposite the duct"], (740, 480), "bad")}
  {lab("l-r", -400, 820, ["big intercostal collaterals", "notch the lower rib borders"], (220, 640), "bad")}
  {lab("l-i", 860, 640, ["infant: the duct feeds", "the lower body: pink", "above, blue below"], (740, 760), "")}
""")

save(110, "Coarctation in a child", "110", [
 Q("The question. A nine-year-old with hypertension has no femoral pulses; coarctation is suspected. Which statements are true?", "**Coarctation**, 9-year-old: which are true?"),
 A("The answers are {reveal}A, B and D. {state}A bicuspid aortic valve is the commonest association, the chest film shows rib notching, and an infant may be pink above and blue below.",
   ["Commonest association: bicuspid valve", "Rib notching on the chest film", "Caused by inflammatory aortitis", "Infant: pink upper, blue lower body", "Paradoxical hypertension: residual stenosis"], [0, 1, 3], "**A, B, D**."),
 DIV,
 D("Around the narrowing",
   "{c}Coarctation is a congenital narrowing of the aorta, opposite the duct. Its commonest companion is a bicuspid aortic valve. {r}In an older child, blood bypasses the narrowing through enlarged intercostal arteries, which notch the lower borders of the ribs. {i}In an infant with an open duct, blue blood from the duct feeds the lower body: pink above, blue below.",
   svg,
   [pulse("#co", "c", times=2, scale=1.08, note="Coarctation; often a bicuspid aortic valve."), show("#l-c", at=0.4),
    show("#col", "r", dur=1.0, note="Intercostal collaterals: rib notching."), show("#l-r", at=0.6),
    flow("#duf", "i", count=6, dur=1.6, color="#2D6CB0", r=9, note="Ductal flow to the lower body: differential cyanosis."), show("#l-i", at=0.6)],
   hidden=["#col", "#l-c", "#l-r", "#l-i"]),
 WN("{c}Coarctation is a congenital narrowing, not an inflammatory aortitis. {e}Paradoxical hypertension after repair is a reflex response, not a sign of residual stenosis.",
    [W("c", "Inflammatory aortitis", "**Congenital** narrowing."), W("e", "Paradoxical hypertension", "A **reflex**, not residual stenosis.")]),
 R("Take home. {a}Bicuspid valve, notched ribs, pink above and blue below. {answer}A, B and D.",
   [("a", "Coarctation: **rib notching**, **bicuspid** valve")],
   "A, B, D"),
])
