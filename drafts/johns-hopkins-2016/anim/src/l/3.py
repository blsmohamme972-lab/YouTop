from sb import *
from atlas import *

def flight(x, y, n=6, w=50, h=36):
    d = ""
    for i in range(n): d += f" L{x + i * w} {y - (i + 1) * h} L{x + (i + 1) * w} {y - (i + 1) * h}"
    return d, x + n * w, y - n * h
f1, x1, y1 = flight(120, 800); f2, x2, y2 = flight(x1 + 120, y1)
stairs = f"M60 800 L120 800{f1} L{x1 + 120} {y1}{f2} L960 {y2} L960 840 L60 840 Z"
edge = f"M120 800{f1} L{x1 + 120} {y1}{f2} L960 {y2}"
heart_i = lambda x, y: f'<path d="M{x} {y - 8} C{x - 18} {y - 36} {x - 56} {y - 8} {x} {y + 38} C{x + 56} {y - 8} {x + 18} {y - 36} {x} {y - 8} Z" fill="#D63C20" stroke="#8C2B21" stroke-width="3.5" stroke-linejoin="round"/>'
svg = SVG("0 120 1000 800", f"""
  {DEFS}{vol(stairs, "bone", "st", lx=.2, ly=.1)}<path d="{edge}" fill="none" stroke="#fff" stroke-width="5" opacity=".6" transform="translate(0 4)"/>
  <text class="mono" x="270" y="890" text-anchor="middle">FIRST FLIGHT</text><text class="mono" x="690" y="890" text-anchor="middle">SECOND FLIGHT</text>
  {person(90, 800, "walker", "ven", 150)}
  <g id="hb">{heart_i(900, 150)}</g>
  <g id="l-o"><text class="big" x="60" y="250">One flight...</text></g>
  <g id="l-t"><text class="big" x="60" y="250">...then a second</text></g>
  <g id="l-s"><text class="bad big" x="60" y="250">Cannot go further?</text><text class="good" x="60" y="300">Formal cardiology</text><text class="good" x="60" y="338">evaluation</text></g>
""")

save(3, "Preoperative assessment", "1.3", [
 Q("The question. Which is correct regarding cardiac assessment of the thoracic surgical patient?",
   "Which is correct regarding **cardiac assessment** of the thoracic surgical patient?"),
 A("The correct answer is {reveal}E. {state}A patient who cannot climb more than two flights of stairs should have a formal cardiology evaluation.",
   ["Cardiac complications are an uncommon cause of complications after surgery", "Patients with stable congestive heart failure do not require additional testing", "Cardiac catheterization is the initial screening modality",
    "Diabetes is not a risk factor for cardiac complications", "Cannot climb more than two flights of stairs: needs formal cardiology evaluation"], 4,
   "Cannot climb **two flights**: formal **cardiology evaluation**."),
 DIV,
 D("The staircase test",
   "{c}Stair climbing is a simple screen of the heart and the lungs together. {o}One flight, {t}then a second. {s}A patient who cannot climb more than two flights should have a formal cardiology evaluation.",
   svg,
   [pulse("#walker", "c", note="Stair climbing: a simple test of cardiopulmonary reserve."),
    to("#walker", "o", x=390, y=-216, dur=2.0, ease="none", note="The first flight."), show("#l-o", at=0.2),
    hide("#l-o", "t", dur=0.2), show("#l-t"), to("#walker", x=790, y=-432, dur=2.2, ease="none", note="The second flight."),
    hide("#l-t", "s", dur=0.2), show("#l-s", note="Unable to climb more than two flights: formal cardiology evaluation."), show("#hb", pop=True), to("#hb", at=0.4, scale=1.25, transformOrigin="50% 50%", repeat=7, yoyo=True, dur=0.28)],
   hidden=["#hb", "#l-o", "#l-t", "#l-s"]),
 P("Why the heart is checked",
   "{a}Cardiac complications are among the commonest serious complications after thoracic surgery. {b}Diabetes and heart failure are risk factors that call for further testing. {c}And the first tests are noninvasive: catheterization is not the initial screen.",
   [I("a", "Cardiac complications are **common**", icon="alert"), I("b", "**Diabetes**, **heart failure**: test further"), I("c", "First tests are **noninvasive**")]),
 R("Take home. {a}Two flights of stairs screen the heart before a lung resection. {answer}A patient who cannot climb more than two flights needs a formal cardiology evaluation.",
   [("a", "Risk factors: **diabetes**, heart failure")],
   "E · **Two flights, or a cardiology evaluation**"),
])
