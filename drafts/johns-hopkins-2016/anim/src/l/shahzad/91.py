from sb import *
from atlas import *

svg = SVG("-190 30 1120 960", heart() + f"""
  <path id="isch" d="M690 700 C660 780 610 840 552 858 C530 820 520 780 516 740 C560 760 620 740 690 700 Z" fill="#7C8592" opacity=".5"/>
  <g id="pmx"><circle cx="596" cy="670" r="46" fill="none" stroke="#E8472A" stroke-width="6" stroke-dasharray="8 8"/></g>
  <path id="jet" d="M630 600 C640 540 650 490 660 440 C670 390 680 340 690 300" fill="none" stroke="none"/>
  <g id="rca"><path d="M-160 300 C-60 300 40 420 120 560 C160 640 220 720 300 800" fill="none" stroke="#C0392B" stroke-width="14" stroke-linecap="round"/><path d="M-160 300 C-60 300 40 420 120 560 C160 640 220 720 300 800" fill="none" stroke="#F4C7BE" stroke-width="5" stroke-linecap="round"/></g>
  <g id="blk"><path d="M90 500 L150 560 M150 500 L90 560" stroke="#25282D" stroke-width="10" stroke-linecap="round"/></g>
  {lab("l-i", -170, 110, ["The inferior wall", "does not move"], (610, 780), "bad", frm=(100, 130))}
  {lab("l-p", -170, 110, ["The papillary muscle", "on it is not perfused:", "new mitral leak"], (596, 670), "bad", frm=(100, 200))}
  {lab("l-r", -170, 110, ["The inferior wall is fed", "by the right coronary:", "its graft has failed"], cls="hl")}
""")

save(91, "Failure to wean after CABG", "91", [
 Q("The question. After triple-vessel bypass grafting, the patient cannot be weaned from bypass. TOE shows moderate mitral regurgitation and poor motion of the inferior wall. What is the next step?",
   "After **CABG**, can't wean: **new moderate MR** and a still **inferior wall**. Next step?"),
 A("The correct answer is {reveal}D. {state}Redo the right coronary graft.",
   ["Repair the mitral valve", "Replace the mitral valve", "Balloon pump and try to wean", "Redo the right coronary graft", "Adrenaline and try to wean"], 3,
   "**Redo the right coronary graft**."),
 DIV,
 D("The leak is ischaemic",
   "{i}The inferior wall is not moving. {p}The papillary muscle that holds the mitral valve sits on it, and is not being perfused, so the valve now leaks. The valve itself is normal. {r}The inferior wall is usually supplied by the right coronary artery, so the right coronary graft has most likely failed. Redo it, while still on bypass.",
   svg,
   [show("#isch", "i", opacity=0.5, dur=1.0, note="Inferior wall akinesia."), show("#l-i", at=0.3),
    show("#pmx", "p", pop=True, note="Ischaemic papillary muscle: new (ischaemic) mitral regurgitation."), flow("#jet", at=0.4, until="r", count=6, dur=1.4, color="#C0392B", r=9), hide("#l-i", dur=0.2), show("#l-p", at=0.3),
    show("#rca", "r", dur=0.6, note="Inferior wall: right coronary territory; the graft has likely failed."), show("#blk", at=0.6, pop=True), hide("#l-p", dur=0.2), show("#l-r", at=0.3)],
   hidden=["#isch", "#pmx", "#rca", "#blk", "#l-i", "#l-p", "#l-r"]),
 WN("Why not the others? {a}Repairing {b}or replacing the valve treats a normal valve. {c}A balloon pump {e}or adrenaline support the heart, but do not remove the cause.",
    [W("a", "A, B · mitral surgery", "the valve is **normal**"), W("c", "C · balloon pump", "does not fix the **cause**"), W("e", "E · adrenaline", "does not fix the **cause**")]),
 R("Take home. {a}New MR with a still inferior wall means the right graft is not working. {answer}Redo the right coronary graft.",
   [("a", "Ischaemic MR after CABG: **fix the graft**")],
   "D · **Redo the right coronary graft**"),
])
