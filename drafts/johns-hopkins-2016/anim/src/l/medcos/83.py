from sb import *
from atlas import *
from h4 import h4

LBBB = " ".join(f"M{-180 + k * 70} 820 L{-160 + k * 70} 820 L{-150 + k * 70} 760 C{-140 + k * 70} 740 {-130 + k * 70} 750 {-120 + k * 70} 770 L{-110 + k * 70} 860 L{-100 + k * 70} 820 L{-110 + k * 70 + 20} 820" for k in range(5))
svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="sc"><ellipse cx="320" cy="640" rx="60" ry="44" fill="#D9CFC4" stroke="#8F8A80" stroke-width="3"/></g>
  <path id="loop" d="M320 590 C390 590 400 690 320 690 C250 690 250 590 320 590" fill="none" stroke="#C0392B" stroke-width="5" stroke-dasharray="10 8"/>
  <path id="lb" d="{LBBB}" fill="none" stroke="#25282D" stroke-width="4"/>
  {lab("l-r", 130, 470, ["from the right", "ventricle, around a", "scarred area"], (270, 620), "", anchor="end")}
  {lab("l-e", 870, 560, ["re-entry, not", "automaticity: it can be", "induced and mapped"], (380, 640), "bad")}
  {lab("l-b", 130, 720, ["a left bundle branch", "block pattern"], cls="hl", anchor="end")}
""")

save(83, "Nonischaemic ventricular tachycardia", "83", [
 Q("The question. All of these statements about nonischaemic ventricular tachyarrhythmias are true except which?", "Nonischaemic **VT**: which is **false**?"),
 A("The answer is {reveal}D. {state}They come from re-entry, not from automaticity.",
   ["Usually in the right ventricle", "Left bundle branch block pattern", "More refractory to drugs", "Due to automaticity, not re-entry"], 3, "**D** is false."),
 DIV,
 D("A circuit in the right ventricle",
   "{r}Nonischaemic tachycardias, such as those of right ventricular dysplasia, usually arise in the right ventricle. {b}So during the tachycardia they show a left bundle branch block pattern. {e}They are caused by re-entry, a circuit around diseased muscle, not by automaticity. That is why they can be induced and mapped at an electrophysiological study.",
   svg,
   [show("#sc", "r", dur=0.6), show("#l-r", at=0.4, note="Origin: usually the right ventricle."),
    drw("#lb", "b", dur=1.4, note="LBBB pattern during VT."), show("#l-b", at=0.6),
    drw("#loop", "e", dur=1.2, note="Mechanism: re-entry."), to("#loop", at=1.2, attr={"stroke-dashoffset": -72}, dur=1.2, repeat=2), show("#l-e", at=0.8)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#sc", "#loop", "#lb", "#l-r", "#l-e", "#l-b"]),
 P("The true statements",
   "{a}They usually arise in the right ventricle. {b}They show a left bundle branch block pattern. {c}And they are often more refractory to drugs than ischaemic tachycardias.",
   [I("a", "Right ventricle", "true", "good"), I("b", "LBBB pattern", "true", "good"), I("c", "Drug-refractory", "true", "good")]),
 R("Take home. {a}Right ventricle, left bundle pattern, re-entry. {answer}D, automaticity, is false.",
   [("a", "Nonischaemic VT: **re-entry**")],
   "D · **false**"),
])
