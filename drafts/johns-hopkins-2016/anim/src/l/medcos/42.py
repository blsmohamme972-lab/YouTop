from sb import *
from atlas import *
from parts import badge

LO, RO = cusp_d(450, 640, 78, "open")
svg = SVG("60 60 1180 900", DEFS + root() + f"""
  <g id="fus"><path d="M440 584 L460 584" stroke="#8C7A46" stroke-width="16" stroke-linecap="round"/></g>
  <path id="cut" d="M450 540 L450 610" stroke="#25282D" stroke-width="5" stroke-dasharray="8 6"/>
  <g id="kp"><path {PATCH} d="M352 560 L384 556 L392 760 L360 764 Z"/><path {STITCH} d="M356 566 L364 756 M384 562 L390 752"/></g>
  {lab("l-c", 760, 160, ["fused commissures:", "incise them,", "a commissurotomy"], (452, 590), "good")}
  {lab("l-a", 760, 420, ["a small annulus:", "enlarge it (Konno,", "Nicks)"], (372, 660), "good")}
  {lab("b-r", 760, 640, ["Ross: the child's own", "pulmonary valve moved", "to the aortic position"], cls="good")}
  {lab("l-r", 760, 780, ["it can grow with the child;", "a homograft replaces it"], cls="hl")}
""")

save(42, "Aortic valve surgery in a child", "42", [
 Q("The question. Surgical management of aortic valve disease in an older child may include which?", "Aortic valve surgery in an **older child**: which?"),
 A("The answers are {reveal}A, B and D. {state}Enlarging the annulus, incising fused commissures, and moving the pulmonary valve to the aortic position.",
   ["Enlargement of the aortic annulus", "Incision of fused commissures", "Porcine valve prosthesis", "Pulmonary valve to the aortic position"], [0, 1, 3],
   "**A, B, D**."),
 DIV,
 D("Repair, enlarge, or move a valve",
   "{c}When fused commissures are the problem, they are incised: a commissurotomy. {a}When the annulus is small, it is enlarged with a patch, so an adequate valve fits. {r}The Ross operation moves the child's own pulmonary valve to the aortic position, where it can grow, and a homograft replaces the pulmonary valve.",
   svg,
   [show("#fus", "c", dur=0.3), drw("#cut", at=0.4, dur=0.6, note="Commissurotomy."), hide("#fus", at=1.0, dur=0.3), to("#rootL path", at=1.1, attr={"d": LO}, dur=0.8), to("#rootR path", at=1.1, attr={"d": RO}, dur=0.8), show("#l-c", at=0.6),
    show("#kp", "a", dur=0.8, note="Annular enlargement with a patch."), show("#l-a", at=0.6),
    show("#b-r", "r", pop=True, note="Ross: pulmonary autograft, which grows."), show("#l-r", at=0.6)],
   hidden=["#fus", "#cut", "#kp", "#l-c", "#l-a", "#b-r", "#l-r"]),
 WN("{c}A porcine valve is avoided in children: it calcifies and degenerates fast.",
    [W("c", "Porcine valve", "**Calcifies** quickly in children.")]),
 R("Take home. {a}Open the commissures, widen the annulus, or give the child a valve that grows. {answer}A, B and D.",
   [("a", "Commissurotomy, **annular enlargement**, Ross")],
   "A, B, D"),
])
