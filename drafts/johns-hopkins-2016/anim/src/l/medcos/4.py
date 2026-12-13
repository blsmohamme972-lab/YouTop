from sb import *
from atlas import *

svg = SVG("-60 0 1440 1000", ext() + f"""
  <path id="tear" d="M400 700 L430 650 L414 640 L450 600" fill="none" stroke="#25282D" stroke-width="9" stroke-linecap="round"/>
  <g id="sut">{"".join(f'<path d="M{x - 18} {y - 6} L{x + 18} {y + 6}" stroke="#2D6CB0" stroke-width="5"/>' for x, y in ((410, 690), (428, 660), (440, 624)))}</g>
  <path id="graze" d="M720 640 C736 690 742 730 736 780" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="10 8"/>
  <path id="isc" d="M640 560 C690 620 730 700 730 780 C700 840 660 860 630 860 C610 780 615 680 640 560 Z" fill="#7C8592" opacity=".55"/>
  <path id="cut" d="M622 580 L672 560" stroke="#25282D" stroke-width="10" stroke-linecap="round"/>
  {lab("l-t", 940, 160, ["a torn chamber, even", "several: often sutured", "if he reaches theatre"], (430, 650), "hl", frm=(934, 154))}
  {lab("l-g", 940, 160, ["a tangential graze:", "usually the least", "dangerous"], (736, 710), "good", frm=(934, 154))}
  {lab("l-c", 940, 160, ["a cut coronary artery:", "bleeding AND acute", "ischaemia downstream"], (650, 570), "bad", frm=(934, 154))}
""")

save(4, "Penetrating cardiac injury", "4", [
 Q("The question. What is the most important factor influencing the outcome of a penetrating cardiac injury?", "Penetrating cardiac injury: what **matters most** for outcome?"),
 A("The answer is {reveal}C. {state}Coronary artery injury.",
   ["Comminuted tear of a single chamber", "Multiple-chamber injuries", "Coronary artery injury", "Tangential injuries"], 2, "**Coronary artery injury**."),
 DIV,
 D("Where the blade goes",
   "{t}A torn chamber, even several, can often be repaired with sutures if the patient reaches the operating room quickly. {g}A tangential wound that only grazes the heart is usually the least dangerous. {c}A cut coronary artery adds acute ischaemia to the bleeding: the muscle beyond it starts to die. In the book's key, this weighs most on the outcome.",
   svg,
   [show("#tear", "t", pop=True, note="Chamber lacerations: often repairable."), show("#sut", at=1.0, dur=0.6), show("#l-t", at=0.3),
    drw("#graze", "g", dur=1.0, note="Tangential injury: least dangerous."), hide("#l-t", dur=0.2), show("#l-g", at=0.3),
    show("#cut", "c", pop=True, note="Coronary artery injury: ischaemia plus bleeding."), show("#isc", at=0.8, opacity=0.55, dur=1.4), hide("#l-g", dur=0.2), show("#l-c", at=0.3)],
   hidden=["#tear", "#sut", "#isc", "#cut", "#l-t", "#l-g", "#l-c"]),
 P("Repairing the artery", "{a}A small distal branch can simply be tied. {b}A major proximal artery needs repair or a bypass graft, often on cardiopulmonary bypass.",
   [I("a", "Small **distal** branch: ligate"), I("b", "Major **proximal** artery: repair or **bypass graft**", tone="hl")]),
 R("Take home. {a}Chambers can be sutured; a graze is minor. {answer}A coronary artery injury weighs most on the outcome.",
   [("a", "Coronary injury: **bleeding + ischaemia**")],
   "C · **Coronary artery injury**"),
])
