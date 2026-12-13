from sb import *
from atlas import *
from parts import badge

svg = SVG("-190 0 1120 980", heart() + f"""
  <path id="cath" d="M300 0 L300 360" stroke="#F4F1EA" stroke-width="10" stroke-linecap="round"/><path d="M300 0 L300 360" stroke="#8F8A80" stroke-width="3" stroke-dasharray="6 6"/>
  <ellipse id="clot" cx="300" cy="300" rx="16" ry="34" fill="#7C3A30"/>
  <path id="asd" d="M384 408 C440 386 520 376 584 380" fill="none" stroke="#6B4160" stroke-width="7" stroke-dasharray="4 13" stroke-linecap="round"/>
  <path id="em" d="M300 300 C300 360 320 400 384 408 C440 386 520 376 600 380 C650 420 640 520 620 600 C600 560 570 500 552 456 C476 410 430 350 432 296 C438 196 520 136 612 160 C722 190 750 300 742 396 L742 980" fill="none" stroke="none"/>
  {badge("b-e", -170, 820, "echocardiogram", "#2F7D5B")}
  {lab("l-c", -170, 120, ["A long-term line:", "a clot forms on it"], (300, 300), "", frm=(60, 130))}
  {lab("l-p", -170, 120, ["It crosses a PFO or", "an atrial septal defect"], cls="hl")}
  {lab("l-l", -170, 120, ["and lodges in a leg", "artery: a cold leg"], cls="bad")}
  {lab("l-e", -170, 900, ["shows the hole in the septum"], cls="s", lh=30)}
""")

save(77, "Paradoxical embolism", "77", [
 Q("The question. A young woman with a long-term jugular venous catheter develops a cold left leg. What is the best test now?",
   "A **long-term venous line**, then a **cold leg**. The best test now?", facts=["Long-term internal jugular catheter", "Cold left leg"]),
 A("The correct answer is {reveal}C. {state}An echocardiogram.",
   ["Femoral angiogram", "Cardiac catheterization", "Echocardiogram", "Septic screen", "Venogram"], 2,
   "Look for the hole in the heart: **echo**."),
 DIV,
 D("A venous clot in an artery",
   "{c}A long-term venous line usually carries a clot. {p}A venous clot can reach a leg artery only by crossing from the right heart to the left: through a patent foramen ovale or an atrial septal defect. {l}It then travels down the aorta and blocks a leg artery. {e}The test that shows the crossing is an echocardiogram.",
   svg,
   [show("#cath", "c", dur=0.6, note="Catheter-related venous thrombus."), show("#clot", at=0.6, pop=True), show("#l-c", at=0.3),
    show("#asd", "p", dur=0.6, note="Paradoxical embolism through a PFO or ASD."), flow("#em", at=0.4, count=2, dur=5.0, color="#7C3A30", r=14), hide("#clot", at=0.6, dur=0.3), hide("#l-c", dur=0.2), show("#l-p", at=0.3),
    hide("#l-p", "l", dur=0.2, note="Arterial embolism to the leg."), show("#l-l", at=0.3),
    show("#b-e", "e", pop=True, note="Echocardiography (bubble study) shows the interatrial communication."), show("#l-e", at=0.4)],
   hidden=["#cath", "#clot", "#asd", "#b-e", "#l-c", "#l-p", "#l-l", "#l-e"]),
 WN("Why not the others? {a}An angiogram or a venogram looks at the leg or the vein, and misses the hole. {b}A full catheterization is not the first test. {d}And this is not infection.",
    [W("a", "A, E · angiogram, venogram", "miss the **hole**"), W("b", "B · catheterization", "not the **first** test"), W("d", "D · septic screen", "not **infection**")]),
 R("Take home. {a}A venous clot in an artery means a hole between the atria. {answer}The best test is an echocardiogram.",
   [("a", "Paradoxical embolus: **find the PFO/ASD**")],
   "C · **Echocardiogram**"),
])
