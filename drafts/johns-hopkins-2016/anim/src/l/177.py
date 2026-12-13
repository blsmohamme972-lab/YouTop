from sb import *
from atlas import *

EL = lambda cx, cy, rx, ry: f"M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z"
LN = 'fill="none" stroke="#8C7A46" stroke-width="6" stroke-linecap="round"'
CUT = 'fill="#B4342A" fill-opacity=".85" stroke="#7A1F18" stroke-width="4" stroke-linejoin="round"'
T = lambda x, y, t: f'<text class="s" x="{x}" y="{y}" text-anchor="middle">{t}</text>'
svg = SVG("120 130 760 720", DEFS + wall3(EL(500, 450, 300, 220), "atr", "#F1E6CB", "an", 20) + f"""
  <path d="M250 430 C340 560 660 560 750 430" {LN}/><path d="M400 518 L372 640 M600 518 L628 640" {LN}/>
  {T(500, 370, "anterior leaflet")}{T(318, 560, "P1")}{T(682, 560, "P3")}
  <path id="bulge" d="M410 530 C440 494 560 494 590 530 C580 610 420 610 410 530 Z" fill="#E7C7A0" stroke="#8C7A46" stroke-width="4"/><text id="p2" class="s" x="500" y="570" text-anchor="middle">P2</text>
  <path id="quad" d="M430 528 L570 528 L590 668 L410 668 Z" {CUT}/>
  <path id="plic" d="M404 664 C470 682 530 682 596 664" fill="none" stroke="#25282D" stroke-width="9" stroke-dasharray="6 12" stroke-linecap="round"/>
  <path id="tri" d="M440 528 L560 528 L500 632 Z" {CUT}/>
  <path id="st" d="M500 528 L500 632" fill="none" stroke="#25282D" stroke-width="6" stroke-dasharray="5 9"/>
  <path id="ok" d="M404 664 C470 682 530 682 596 664" fill="none" stroke="#2F7D5B" stroke-width="12" stroke-linecap="round"/>
  {lab("l-p", 140, 180, ["P2 prolapses"], cls="bad")}
  {lab("l-q", 140, 180, ["Quadrangular:", "cut down to", "the annulus"], cls="hl")}
  {lab("l-g", 610, 800, ["annular plication", "sutures needed"], (560, 676), "bad", frm=(640, 770))}
  {lab("l-t", 140, 180, ["Triangular:", "stops short of", "the annulus"], cls="good")}
  {lab("l-n", 610, 800, ["annulus untouched:", "no plication"], (560, 676), "good", frm=(640, 770))}
""")
C = dict(scaleX=0.06, svgOrigin="500 600", dur=1.0, ease="power2.inOut")
save(177, "Mitral valve repair", "36.2", [
 Q("The question. An important advantage of the triangular resection technique over the quadrangular resection technique for mitral repair is which of the following?",
   "An advantage of **triangular** over **quadrangular** resection:"),
 A("The correct answer is {reveal}D. {state}It obviates the need for annular plication sutures.",
   ["A higher success rate of repair", "More consistent anatomic landmarks for resection", "Reduction in the risk of systolic anterior motion", "Obviates the need for annular plication sutures", "Can be performed for Barlow's pathology"], 3,
   "Triangular resection: **no annular plication** sutures."),
 DIV,
 D("How far the cut goes",
   "{p}This is the mitral valve seen from the atrium. The middle scallop of the posterior leaflet, P2, prolapses. {q}A quadrangular resection removes that segment all the way down to the annulus. {g}To close the gap, the annulus itself must be gathered with plication sutures. {t}A triangular resection removes a wedge that stops short of the annulus. {n}The two edges are simply sewn together. The annulus is left untouched.",
   svg,
   [pulse("#bulge", "p", times=3, scale=1.08, note="The surgeon's view: P2 prolapses."), show("#l-p", at=0.2),
    show("#quad", "q", dur=0.5, note="Quadrangular resection reaches the annulus."), hide("#bulge, #p2, #l-p", dur=0.3), show("#l-q", at=0.3),
    to("#quad", "g", **C, note="The gap in the annulus is closed with plication sutures (or a sliding repair)."), drw("#plic", at=0.6, dur=1.0), show("#l-g", at=0.8),
    hide("#quad, #plic, #l-g, #l-q", "t", dur=0.3, note="Triangular resection: the wedge stops short of the annulus."), show("#tri", at=0.4, dur=0.5), show("#l-t", at=0.4),
    to("#tri", "n", **C, note="No annular plication is needed."), drw("#st", at=0.8, dur=0.8), show("#ok", at=1.2, dur=0.6), show("#l-n", at=1.2)],
   hidden=["#quad", "#plic", "#tri", "#st", "#ok", "#l-p", "#l-q", "#l-g", "#l-t", "#l-n"]),
 P("What it does not claim",
   "{a}It is not more successful in itself, and it does not lower the risk of systolic anterior motion. {b}Its advantage is the untouched annulus.",
   [I("a", "Not a higher success rate; not less SAM", icon="cross"), I("b", "The gain: an **untouched annulus**", icon="check")]),
 R("Take home. {a}A wedge that stops short of the annulus leaves it alone. {answer}Triangular resection obviates the need for annular plication sutures.",
   [("a", "Triangle: **short of the annulus**")],
   "D · **No annular plication sutures**"),
])
