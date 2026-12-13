from sb import *
from atlas import *

AN = root_d(450, 640, 78, 176, 100); ST = root_d(450, 640, 78, 92, 92)
crimp = "".join(f'<path d="M{x} {y} l18 0" stroke="#8F8A80" stroke-width="3"/>' for x in (352, 530) for y in range(150, 640, 22))
svg = SVG("60 80 800 860", DEFS + root() + f"""
  <g id="graft"><rect x="350" y="130" width="22" height="528" rx="4" fill="#F2EFE9" stroke="#8F8A80" stroke-width="3"/><rect x="528" y="130" width="22" height="528" rx="4" fill="#F2EFE9" stroke="#8F8A80" stroke-width="3"/>{crimp}</g>
  <path id="sut" d="M346 676 L554 676" {STITCH}/>
  {lab("l-a", 80, 200, ["Aneurysm of", "the root"], cls="bad")}
  {lab("l-k", 80, 200, ["Sinuses removed,", "the valve is kept"], cls="hl")}
  {lab("l-t", 80, 200, ["David I:", "a straight", "tube graft"], cls="good")}
  {lab("l-n", 610, 500, ["no sinuses", "of Valsalva"], (552, 520), "s", frm=(606, 500), lh=30)}
  {lab("l-s", 600, 740, ["sutures below", "the annulus"], (554, 676), "hl", frm=(596, 730))}
""")

save(162, "Aortic root surgery", "33.2", [
 Q("The question. Which is correct concerning valve-sparing root replacement with the David one technique?",
   "Which is correct for valve-sparing root replacement, **David I**?"),
 A("The correct answer is {reveal}D. {state}It utilizes a straight tube graft.",
   ["Recreates the sinuses of Valsalva", "Precedes the Yacoub technique", "Stabilizes the root with sutures distal to the annulus", "Utilizes a straight tube graft", "More aortic insufficiency than the remodeling technique"], 3,
   "David I: the valve is reimplanted in a **straight tube graft**."),
 DIV,
 D("The valve inside a tube",
   "{a}The root has become an aneurysm, but the cusps themselves are healthy. {k}So the dilated sinuses are cut away, and the patient's own valve is kept. {t}In the original David operation, the valve is reimplanted inside a straight tube of Dacron. {n}Straight means no sinuses of Valsalva. Later versions added them. {s}The tube is anchored by sutures placed below the annulus, which holds the annulus against later dilatation.",
   svg,
   [to("#root path", "a", attr={"d": AN}, dur=1.6, ease="power1.inOut", note="A root aneurysm with normal cusps."), to("#rootlc", x=46, dur=1.6), to("#rootrc", x=-46, dur=1.6), show("#l-a", at=0.3),
    to("#root path", "k", attr={"d": ST}, dur=1.6, ease="power2.inOut", note="Valve-sparing: the sinuses are excised, the valve stays."), to("#rootlc", x=-30, dur=1.6), to("#rootrc", x=30, dur=1.6), hide("#l-a", dur=0.2), show("#l-k", at=0.4),
    show("#graft", "t", dur=0.8, note="David I, reimplantation: the valve inside a straight tube graft."), hide("#l-k", dur=0.2), show("#l-t", at=0.4),
    show("#l-n", "n", note="A straight graft does not recreate the sinuses of Valsalva."),
    drw("#sut", "s", dur=1.0, note="Sutures below the annulus stabilise it.")
    , show("#l-s", at=0.5)],
   hidden=["#graft", "#l-a", "#l-k", "#l-t", "#l-n", "#l-s"]),
 WN("Why not the others? {b}Yacoub's remodelling operation came first. {c}The sutures lie below the annulus, not distal to it. {e}And reimplantation does not leak more than remodelling.",
    [W("b", "B · precedes Yacoub", "Yacoub's remodelling came **first**"), W("c", "C · sutures distal to the annulus", "they are **below** it"), W("e", "E · more insufficiency", "not more than remodelling")]),
 R("Take home. {a}Reimplantation puts the patient's valve inside a graft. {answer}The David one technique uses a straight tube graft.",
   [("a", "Reimplantation: valve **inside** the graft")],
   "D · **A straight tube graft**"),
])
