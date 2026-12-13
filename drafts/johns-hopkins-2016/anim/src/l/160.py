from sb import *
from atlas import *

Lc, Rc = cusp_d(450, 640, 78, "closed"); Lo, Ro = cusp_d(450, 640, 78, "open")
BTN = lambda i, x: f'<g id="{i}"><circle cx="{x}" cy="512" r="26" fill="none" stroke="#25282D" stroke-width="4" stroke-dasharray="4 7"/></g>'
svg = SVG("60 80 800 860", DEFS + root() + f"""
  <g id="pig">{wall3(root_d(450, 640, 78, 128, 84, 300), "neu", RED, "pw")}{leaf("pL", Lc)}{leaf("pR", Rc)}</g>
  <path id="s1" d="M366 650 L534 650" {STITCH}/><path id="s2" d="M360 300 L540 300" {STITCH}/>{BTN("b1", 326)}{BTN("b2", 574)}
  <path id="fw" d="M450 860 L450 180" fill="none" stroke="none"/>
  {lab("l-o", 80, 200, ["The diseased", "root is removed"], cls="")}
  {lab("l-f", 80, 200, ["Freestyle:", "a pig's root,", "no stent"], cls="hl")}
  {lab("l-b", 620, 470, ["coronary", "buttons"], (598, 512), "s", frm=(616, 470), lh=30)}
  {lab("l-w", 600, 800, ["wide opening,", "no leak"], cls="good")}
""")

save(160, "Aortic valve disease", "32.5", [
 Q("The question. Which is true regarding aortic valve replacement?",
   "Which is true regarding **aortic valve replacement**?"),
 A("The correct answer is {reveal}B. {state}Full root replacement with a Freestyle bioprosthesis has nearly 100 percent freedom from aortic insufficiency and reoperation at 8 years.",
   ["Posterior annular enlargement treats patient-prosthesis mismatch", "Freestyle full root: nearly 100% freedom from AI and reoperation at 8 years", "Everting annular sutures allow the largest prosthesis",
    "Mismatch significantly reduces short and long-term survival", "Homografts calcify early and rapidly"], 1,
   "**Freestyle full root**: nearly 100% free of AI and reoperation at 8 years."),
 DIV,
 D("A whole root, with no frame",
   "{o}In a full root replacement, the patient's valve and sinuses are removed together. {f}The Freestyle is a pig's aortic root: its own valve, in its own sinuses, with no stent frame. {s}It is sewn in below and above, and the coronary arteries are joined to it as buttons. {w}With no frame, the valve opens wide, and closes without a leak.",
   svg,
   [to("#root, #rootL, #rootR", "o", opacity=0.25, dur=0.8, note="Full root replacement: valve and sinuses are excised."), show("#l-o", at=0.2),
    show("#pig", "f", dur=1.0, note="The Freestyle bioprosthesis: a stentless porcine aortic root."), hide("#l-o", dur=0.2), show("#l-f", at=0.4),
    drw("#s1", "s", dur=0.8, note="Sewn at the annulus and the aorta; the coronary arteries are reimplanted."), drw("#s2", at=0.6, dur=0.8), show("#b1, #b2", at=1.4, pop=True), show("#l-b", at=1.6),
    to("#pL path", "w", attr={"d": Lo}, dur=0.6, note="No stent: a wide orifice, and a competent valve."), to("#pR path", attr={"d": Ro}, dur=0.6), flow("#fw", at=0.3, count=6, dur=1.2, color="#C0392B", r=9),
    to("#pL path", at=3.0, attr={"d": Lc}, dur=0.5), to("#pR path", at=3.0, attr={"d": Rc}, dur=0.5), show("#l-w", at=0.6)],
   hidden=["#pig", "#b1", "#b2", "#l-o", "#l-f", "#l-b", "#l-w"]),
 NUM("At 8 years", "{n}Freedom from aortic insufficiency, and from reoperation: nearly 100 percent.", "n", "≈100", unit="%", caption="free of AI and of reoperation", sub="Freestyle full root, 8 years"),
 P("The other options",
   "{a}Everting sutures mean a smaller prosthesis, not a larger one. {b}Homografts fail late, by degeneration, not by early calcification.",
   [I("a", "Everting sutures: a **smaller** prosthesis", icon="cross"), I("b", "Homografts: **late** degeneration, not early calcification", icon="cross")]),
 R("Take home. {a}A stentless root keeps the whole opening. {answer}Full root replacement with a Freestyle bioprosthesis: nearly 100 percent freedom from insufficiency and reoperation at 8 years.",
   [("a", "No stent: **the whole opening**")],
   "B · **Freestyle full root: ≈100% at 8 years**"),
])
