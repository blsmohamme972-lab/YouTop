from sb import *
from atlas import *

op = SVG("-110 30 1090 900", ext() + """
  <g id="arr"><path d="M604 452 C590 408 520 404 492 446" fill="none" stroke="#25282D" stroke-width="6" stroke-linecap="round"/><path d="M480 424 L490 450 L516 440" fill="none" stroke="#25282D" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g id="l-p"><path class="lead" d="M640 470 L860 600"/><circle class="dot" cx="860" cy="600" r="5"/><text class="s" x="800" y="640">the patient's own</text><text class="s" x="800" y="672">pulmonary valve</text></g>
  <g id="l-a"><path class="lead" d="M460 440 L110 200"/><circle class="dot" cx="110" cy="200" r="5"/><text class="good" x="-96" y="118">moved to the</text><text class="good" x="-96" y="152">aortic position:</text><text class="good" x="-96" y="186">an autograft</text></g>
  <g id="l-h"><text class="s" x="-96" y="836">a donor valve takes its place</text><text class="s" x="-96" y="868">on the way to the lungs</text></g>
""")
K = 0.76
def small(cx, body): return f'<g transform="translate({cx} 640) scale({K}) translate({-cx} -640)">{body}</g>'
ST = 'stroke="#767D86" stroke-width="9" stroke-linecap="round" fill="none"'
stent = (f'<path d="M810 636 L818 520 M950 636 L942 520" {ST}/><rect x="786" y="624" width="34" height="30" rx="9" fill="#CBD0D5" stroke="#767D86" stroke-width="3"/><rect x="940" y="624" width="34" height="30" rx="9" fill="#CBD0D5" stroke="#767D86" stroke-width="3"/>')
Lk, Rk = cusp_d(880, 640, 78, "leak")
two = SVG("60 60 1160 900", f"""
  {DEFS}{small(330, '<g id="auto">' + root(cx=330, ident="ra", cor=False) + '</g>')}
  
  <g id="bio">{small(880, root(cx=880, ident="rb", cor=False, p=stent))}</g>
  <text x="330" y="930" text-anchor="middle">pulmonary autograft</text><text x="880" y="930" text-anchor="middle">bioprosthesis</text>
  <g id="l-g"><text class="good big" x="330" y="104" text-anchor="middle">Grows with the child</text></g>
  <g id="l-b"><text class="bad big" x="880" y="104" text-anchor="middle">Cannot grow</text></g>
  <g id="l-w"><text class="bad" x="1050" y="560">wears out</text><text class="bad" x="1050" y="594">early</text></g>
""")

save(373, "Ross operation", "78.4", [
 Q("The question. The Ross operation has which advantage, compared with valve replacement with a bioprosthetic valve?",
   "The **Ross operation**: which advantage over a **bioprosthetic valve**?"),
 A("The correct answer is {reveal}A. {state}The autograft possesses growth potential.",
   ["The autograft possesses growth potential", "Absence of need for long-term anticoagulation", "Shorter cross-clamp and cardiopulmonary bypass time", "Reduced need for further intervention"], 0,
   "The autograft has **growth potential**."),
 DIV,
 D("A living valve, moved",
   "{p}In the Ross operation, the patient's own pulmonary valve is lifted out, {a}and sewn into the aortic position, as an autograft. {h}A donor valve takes its place on the way to the lungs.",
   op,
   [pulse("#pa", "p", note="The pulmonary root is harvested as an autograft."), show("#l-p", at=0.3),
    show("#arr", "a", pop=True, note="It replaces the diseased aortic valve."), show("#l-a", at=0.4), pulse("#ao2", at=0.6),
    show("#l-h", "h", note="A homograft rebuilds the right ventricular outflow.")],
   hidden=["#arr", "#l-p", "#l-a", "#l-h"]),
 D("Ten years later",
   "{c}Now let the child grow. {g}The autograft is living tissue: it grows with the heart around it. {b}A bioprosthesis keeps the size it was sewn in with. The child outgrows it, {w}and in the young it also degenerates quickly.",
   two,
   [pulse("#auto", "c", note="As the child grows..."),
    to("#auto", "g", scale=1.2, svgOrigin="330 830", dur=2.4, note="The autograft is living tissue with growth potential."), show("#l-g", at=1.0),
    pulse("#bio", "b", note="A bioprosthesis is fixed in size: the child outgrows it."), show("#l-b", at=0.5),
    to("#rbL path", "w", attr={"d": Lk}, dur=1.2, note="Bioprostheses degenerate quickly in the young."), to("#rbR path", attr={"d": Rk}, dur=1.2), show("#l-w", at=0.5)],
   hidden=["#l-g", "#l-b", "#l-w"]),
 WN("{b}Neither valve needs long term anticoagulation, so that is no advantage. {c}The Ross takes longer on bypass. {d}And it brings later reinterventions, on the pulmonary conduit and sometimes the autograft.",
    [W("b", 1, "**Neither** needs anticoagulation"), W("c", 2, "The Ross takes **longer**"), W("d", 3, "Later reinterventions on **conduit and autograft**")]),
 R("Take home. {a}A living valve in the aortic position keeps pace with the child. {answer}The autograft possesses growth potential.",
   [("a", "A bioprosthesis is **outgrown** and wears out")],
   "A · **The autograft can grow**"),
])
