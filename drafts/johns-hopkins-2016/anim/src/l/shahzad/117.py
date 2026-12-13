from sb import *
from atlas import *
from parts import badge

DISC = lambda i, x, y: f'<g id="{i}"><ellipse cx="{x}" cy="{y}" rx="50" ry="14" fill="#9AA0A8" stroke="#4E545B" stroke-width="5"/><path d="M{x - 40} {y} L{x + 40} {y}" stroke="#4E545B" stroke-width="4"/></g>'
svg = SVG("-190 30 1120 960", heart() + DISC("mm", 655, 456) + DISC("am", 572, 392) + f"""
  {badge("b-w", -170, 820, "warfarin for life", "#8E5C80")}
  {lab("l-m", -170, 110, ["A mechanical mitral", "valve is already there"], (655, 456), "", frm=(110, 130))}
  {lab("l-w", -170, 110, ["so he takes warfarin", "for life anyway"], cls="hl")}
  {lab("l-a", -170, 110, ["A mechanical aortic valve", "adds no new burden:", "Class I"], (572, 392), "good", frm=(110, 130))}
""")

save(117, "Choosing an aortic valve", "117", [
 Q("The question. Which is a Class I recommendation for choosing a valve for aortic valve replacement?",
   "Which is a **Class I** recommendation for **aortic valve choice**?"),
 A("The correct answer is {reveal}D. {state}A mechanical prosthesis when there is already a mechanical mitral or tricuspid valve.",
   ["Bioprosthesis at 65 or older, no thromboembolic risk", "Bioprosthesis in a woman of childbearing age", "Homograft for active prosthetic endocarditis", "Mechanical AVR with a mechanical mitral or tricuspid valve", "Mechanical AVR under 65, no contraindication"], 3,
   "**Mechanical**, with a mechanical valve already in place."),
 DIV,
 D("Warfarin anyway",
   "{m}This patient already has a mechanical mitral valve. {w}So he needs lifelong warfarin anyway. {a}A bioprosthesis in the aortic position would spare him nothing. A mechanical aortic valve is recommended: Class I.",
   svg,
   [show("#mm", "m", pop=True, note="Existing mechanical mitral (or tricuspid) prosthesis."), show("#l-m", at=0.3),
    show("#b-w", "w", pop=True, note="Lifelong anticoagulation already required."), hide("#l-m", dur=0.2), show("#l-w", at=0.3),
    show("#am", "a", pop=True, note="Mechanical AVR: Class I in this setting."), hide("#l-w", dur=0.2), show("#l-a", at=0.3)],
   hidden=["#mm", "#am", "#b-w", "#l-m", "#l-w", "#l-a"]),
 TB("The other choices are weaker",
   "{a}A bioprosthesis at 65 or older, and a homograft for active endocarditis, are Class two a. {b}A mechanical valve under 65 is also only two a, reasonable. {c}A bioprosthesis in a woman of childbearing age is two b.",
   ["Choice", "Class"],
   [ROW(["Mechanical AVR, mechanical MV/TV already", "**I**"], hi=True), ROW(["Bioprosthesis ≥ 65, no risk factors", "IIa"], "a"), ROW(["Homograft, active prosthetic endocarditis", "IIa"]), ROW(["Mechanical AVR < 65", "IIa"], "b"), ROW(["Bioprosthesis, childbearing age", "IIb"], "c")]),
 R("Take home. {a}If warfarin is needed anyway, a mechanical valve costs nothing more. {answer}Mechanical AVR with a mechanical mitral or tricuspid valve: Class I.",
   [("a", "Already on warfarin: **mechanical** AVR")],
   "D · **Mechanical, with a mechanical MV/TV**"),
])
