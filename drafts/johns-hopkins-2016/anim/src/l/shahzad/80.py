from sb import *
from atlas import *
import math

def ions(cls, n, r, col, txt, ident, start=0):
    o = f'<g id="{ident}">'
    for i in range(n):
        a = start + i * 2 * math.pi / n; x, y = 450 + r * math.cos(a), 470 + r * math.sin(a)
        o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="{col}"/><text x="{x:.0f}" y="{y + 8:.0f}" text-anchor="middle" style="font-size:20px;font-weight:700;fill:#FBF9F4">{txt}</text>'
    return o + '</g>'
LEAK = "".join(f'<path id="lk{i}" d="M{450 + 150 * math.cos(a):.0f} {470 + 150 * math.sin(a):.0f} L{450 + 360 * math.cos(a):.0f} {470 + 360 * math.sin(a):.0f}" fill="none" stroke="none"/>' for i, a in enumerate([0.3, 1.6, 2.9, 4.2, 5.4]))
svg = SVG("-190 60 1120 900", f"""
  <circle id="cyt" cx="450" cy="470" r="230" fill="#F3D3C7"/>
  <circle id="mem" cx="450" cy="470" r="230" fill="none" stroke="#B0584C" stroke-width="22"/>
  <circle cx="450" cy="470" r="230" fill="none" stroke="#F8E9E2" stroke-width="6" stroke-dasharray="4 10"/>
  <text x="450" y="480" text-anchor="middle" class="mono">HEART MUSCLE CELL</text>
  {ions("", 6, 300, "#2D6CB0", "K", "g0")}
  {ions("", 5, 300, "#2F7D5B", "Mg", "g1", 0.6)}
  {ions("", 8, 230, "#8E5C80", "Ca", "g2", 0.2)}
  {LEAK}
  {lab("l-k", -170, 120, ["potassium:", "the heart stops"], cls="")}
  {lab("l-m", -170, 120, ["magnesium: fewer", "action potentials"], cls="")}
  {lab("l-c", -170, 120, ["calcium: holds", "the membrane stable"], cls="good")}
  {lab("l-x", -170, 120, ["no calcium: the", "membrane fails,", "cells break up"], cls="bad")}
""")
IDS = ["#g%d" % i for i in range(3)]

save(80, "Cardioplegia solutions", "80", [
 Q("The question. Which ion, if absent from the induction cardioplegia solution, can worsen myocardial injury after induction?",
   "Which ion, if **absent** from **induction** cardioplegia, worsens injury?"),
 A("The correct answer is {reveal}A. {state}Calcium.",
   ["Ca", "Mg", "Mn", "K", "Na"], 0,
   "Induction needs a little **calcium**."),
 DIV,
 D("What each ion does",
   "{k}Potassium in the solution stops the heart. {m}Magnesium decreases the action potentials. {c}And calcium stabilises the cell membrane. {x}Without calcium, the membrane is thought to become unstable, and the cells lyse. So the induction solution must contain some calcium.",
   svg,
   [show("#" + "g0", "k", stagger=0.1, note="Potassium: depolarised arrest."), show("#l-k", at=0.3),
    show("#g1", "m", stagger=0.1, note="Magnesium: decreases action potentials."), hide("#l-k", dur=0.2), show("#l-m", at=0.3),
    show("#g2", "c", pop=True, note="Calcium: membrane stability."), hide("#l-m", dur=0.2), show("#l-c", at=0.3),
    hide("#g2", "x", dur=0.6, note="Calcium-free induction: membrane instability and cell lysis."), hide("#l-c", dur=0.2), show("#l-x", at=0.3),
    to("#mem", at=0.8, attr={"stroke-dasharray": "60 40"}, dur=1.2),
    flow("#lk0", at=1.4, count=2, dur=1.4, color="#B0584C", r=10), flow("#lk1", at=1.5, count=2, dur=1.4, color="#B0584C", r=10), flow("#lk2", at=1.6, count=2, dur=1.4, color="#B0584C", r=10), flow("#lk3", at=1.7, count=2, dur=1.4, color="#B0584C", r=10), flow("#lk4", at=1.8, count=2, dur=1.4, color="#B0584C", r=10)],
   hidden=["#g0", "#g1", "#g2", "#l-k", "#l-m", "#l-c", "#l-x"]),
 CMP("Calcium: in, then out",
   "{a}The induction solution is given cold, with potassium, magnesium, procaine, steroids, oxygen, glucose, and calcium. {b}In the reperfusate, calcium is left out, to prevent reperfusion injury.",
   SIDE("a", "Induction", "good", ["**calcium present**", "potassium, magnesium", "cold"]),
   SIDE("b", "Reperfusate", "bad", ["**calcium left out**", "prevents reperfusion injury"])),
 R("Take home. {a}The arrest needs potassium; the membrane needs calcium. {answer}Calcium must not be absent at induction.",
   [("a", "Induction: **some calcium**; reperfusion: **none**")],
   "A · **Calcium**"),
])
