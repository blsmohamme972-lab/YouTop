from sb import *
from atlas import *
from parts import axes

AB, BC, CD, DA = "M700 760 L700 420", "M700 420 C640 300 470 290 380 340", "M380 340 L380 790", "M380 790 C500 806 620 800 700 760"
LOOP = "M700 760 L700 420 C640 300 470 290 380 340 L380 790 C500 806 620 800 700 760"
seg = lambda i, d, c: f'<path id="{i}" d="{d}" fill="none" stroke="{c}" stroke-width="9" stroke-linecap="round"/>'
dot = lambda i, x, y, t, dx, dy: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="15" fill="#25282D"/><text x="{x + dx}" y="{y + dy}" style="font-size:40px;font-weight:700;fill:#25282D" text-anchor="middle">{t}</text></g>'
svg = SVG("120 160 860 800", DEFS + axes(260, 880, 900, 200, "volume", "pressure") + seg("ab", AB, "#C0392B") + seg("bc", BC, "#C0392B") + seg("cd", CD, "#5B6EBA") + seg("da", DA, "#5B6EBA") + f"""
  {dot("pa", 700, 760, "A", -44, -14)}{dot("pb", 700, 420, "B", -44, 58)}{dot("pc", 380, 340, "C", 44, 58)}{dot("pd", 380, 790, "D", 44, -14)}
  <path id="loop" d="{LOOP}" fill="none" stroke="none"/>
  <g id="sv"><path d="M380 236 L700 236 M380 222 L380 250 M700 222 L700 250" stroke="#2F7D5B" stroke-width="5" fill="none"/><text class="good" x="540" y="214" text-anchor="middle">stroke volume</text></g>
  {lab("l-a", 730, 830, ["end of filling:", "mitral valve closes"], cls="hl", lh=34)}
  {lab("l-ab", 730, 590, ["isovolumic", "contraction"], cls="", lh=34)}
  {lab("l-b", 730, 420, ["aortic valve", "opens"], cls="", lh=34)}
  {lab("l-c", 140, 300, ["aortic valve", "closes"], cls="", lh=34)}
  {lab("l-cd", 410, 560, ["isovolumic", "relaxation"], cls="", lh=34)}
  {lab("l-da", 430, 860, ["filling"], cls="")}
""")

save(24, "Cardiac physiology", "24", [
 Q("The question. In the left ventricular pressure-volume loop, point A corresponds to which part of the cycle?",
   "In the LV **pressure-volume loop**, point **A** corresponds to"),
 A("The correct answer is {reveal}A. {state}The end-diastolic point.",
   ["End-diastolic point", "Ejection", "End-systolic point", "Ventricular filling", "Diastolic filling phase"], 0,
   "Point A: the **end-diastolic** point."),
 DIV,
 D("Once round the loop",
   "{a}Point A: filling is complete, the ventricle is at its largest, and the mitral valve closes. This is end-diastole. {ab}From A to B the ventricle contracts with both valves shut, so pressure rises and volume stays the same. {b}At B the aortic valve opens, and the ventricle ejects, from B to C. {c}At C the aortic valve closes: end-systole. {cd}Pressure falls at constant volume, {da}until the mitral valve opens at D and the ventricle fills back to A. {s}The width of the loop is the stroke volume.",
   svg,
   [show("#pa", "a", pop=True, note="A: end-diastole. The mitral valve closes."), show("#l-a", at=0.3),
    drw("#ab", "ab", dur=1.4, note="A to B: isovolumic contraction."), show("#l-ab", at=0.4), show("#pb", "b", pop=True, note="B: the aortic valve opens; ejection, B to C."), show("#l-b", at=0.3), drw("#bc", at=0.8, dur=1.6),
    show("#pc", "c", pop=True, note="C: end-systole. The aortic valve closes."), show("#l-c", at=0.3),
    drw("#cd", "cd", dur=1.4, note="C to D: isovolumic relaxation."), show("#l-cd", at=0.4),
    show("#pd", "da", pop=True, note="D: the mitral valve opens; filling, D to A."), drw("#da", at=0.4, dur=1.6), show("#l-da", at=0.8),
    show("#sv", "s", dur=0.6, note="Width of the loop = stroke volume. The loop runs anticlockwise."), flow("#loop", at=0.6, count=1, dur=4.0, color="#25282D", r=12)],
   hidden=["#ab", "#bc", "#cd", "#da", "#pa", "#pb", "#pc", "#pd", "#sv", "#l-a", "#l-ab", "#l-b", "#l-c", "#l-cd", "#l-da"]),
 P("The four corners",
   "{a}A, end-diastole: the mitral valve closes. {b}B: the aortic valve opens. {c}C, end-systole: the aortic valve closes. {d}D: the mitral valve opens.",
   [I("a", "**A** · end-diastole: mitral closes", tone="good"), I("b", "**B** · aortic opens"), I("c", "**C** · end-systole: aortic closes"), I("d", "**D** · mitral opens")]),
 R("Take home. {a}Each corner is a valve opening or closing. {answer}Point A is the end-diastolic point.",
   [("a", "Corners = **valves**; width = **stroke volume**")],
   "A · **End-diastolic point**"),
])
