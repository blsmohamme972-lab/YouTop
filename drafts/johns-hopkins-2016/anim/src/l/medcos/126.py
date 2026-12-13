from sb import *
from atlas import *
from h4 import h4
from parts import af

svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="mvt"><path d="M540 470 L780 470" stroke="#7A6520" stroke-width="16" stroke-linecap="round" stroke-dasharray="80 30"/></g>
  <path id="af" d="{af(-180, 860, 300, 10)}" fill="none" stroke="#25282D" stroke-width="4"/>
  <ellipse id="clot" cx="740" cy="300" rx="34" ry="24" fill="#7B2D26" stroke="#3E1410" stroke-width="3"/>
  <path id="emb" d="M740 300 C760 220 780 140 800 40" fill="none" stroke="none"/>
  {lab("l-f", 130, 660, ["atrial fibrillation: the", "atrium quivers, blood", "stagnates"], cls="bad", anchor="end")}
  {lab("l-t", 870, 70, ["mural thrombus, then", "embolism"], (740, 300), "bad")}
  {lab("l-c", 870, 560, ["critical stenosis:", "about 1 cm² of orifice"], (660, 470), "")}
""")

save(126, "Mitral stenosis and clots", "126", [
 Q("The question. A forty-two-year-old with an opening snap and fatigue probably has mitral stenosis. Which statement is true?", "**Mitral stenosis**: which is true?"),
 A("The answer is {reveal}C. {state}Mural thrombi and embolism are directly related to atrial fibrillation.",
   ["Critical stenosis: 2 cm²", "AF barely changes the output", "Thrombi and emboli: tied to AF", "Low output from weak muscle"], 2, "**C**."),
 DIV,
 D("A quivering atrium",
   "{c}In mitral stenosis, the orifice narrows; about one square centimetre is critical. {f}The stretched left atrium starts to fibrillate. It quivers instead of contracting, and blood stagnates. {t}Clots form on the atrial wall, and can embolize.",
   svg,
   [show("#mvt", "c", dur=0.6, note="Critical MS: about 1 cm²."), show("#l-c", at=0.4),
    drw("#af", "f", dur=1.4, note="Atrial fibrillation: stagnant blood."), pulse("#la", at=0.2, times=4, scale=1.02), show("#l-f", at=0.8),
    show("#clot", "t", pop=True, note="Mural thrombus and embolism."), flow("#emb", at=0.6, count=3, dur=1.4, color="#7B2D26", r=10), show("#l-t", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#mvt", "#af", "#clot", "#l-f", "#l-t", "#l-c"]),
 WN("{a}Critical stenosis is about one square centimetre, not two. {b}With a fixed orifice, atrial fibrillation lowers the output markedly. {d}The low output comes from the obstruction, not from weak muscle.",
    [W("a", "Critical: 2 cm²", "About **1 cm²**."), W("b", "AF barely matters", "Output falls **markedly**."), W("d", "Weak muscle", "The **obstruction**.")]),
 R("Take home. {a}Fibrillation brings the clots. {answer}C.",
   [("a", "MS: **AF** brings thrombi")],
   "C · **AF and thrombi**"),
])
