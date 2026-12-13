from sb import *
from atlas import *
from parts import vf

NUMB = lambda i, x, y, n, c="#2D6CB0": f'<g id="{i}"><circle cx="{x}" cy="{y}" r="30" fill="{c}"/><text x="{x}" y="{y + 12}" text-anchor="middle" style="font-size:34px;font-weight:700;fill:#FBF9F4">{n}</text></g>'
svg = SVG("60 140 1160 760", f"""
  <rect x="120" y="560" width="760" height="22" rx="10" fill="#DDD8CF"/>
  <g transform="rotate(-90 600 500)">{person(600, 600, "pt", "ven", 420)}</g>
  <g id="ph"><rect x="150" y="250" width="70" height="120" rx="14" fill="#4E545B"/><rect x="160" y="266" width="50" height="80" rx="6" fill="#AEC8EC"/><text x="240" y="300" style="font-size:30px;font-weight:700;fill:#2D6CB0">help!</text></g>
  <g id="tilt"><path d="M330 400 C290 360 240 360 210 400" fill="none" stroke="#2D6CB0" stroke-width="9" stroke-linecap="round"/><path d="M200 384 L206 414 L232 400 Z" fill="#2D6CB0"/></g>
  <path id="br" d="M120 470 C160 470 200 478 236 486" fill="none" stroke="none"/>
  <g id="hn"><ellipse cx="440" cy="440" rx="54" ry="26" fill="#E9B89C" stroke="#A9574A" stroke-width="4"/><ellipse cx="440" cy="414" rx="54" ry="26" fill="#E9B89C" stroke="#A9574A" stroke-width="4"/><path d="M440 388 L440 300" stroke="#E9B89C" stroke-width="40" stroke-linecap="round"/></g>
  {NUMB("n1", 120, 220, 1)}{NUMB("n2", 300, 330, 2)}{NUMB("n3", 110, 420, 3)}{NUMB("n4", 520, 300, 4, "#2F7D5B")}
  <g id="aed"><rect x="940" y="330" width="170" height="190" rx="22" fill="#E6B94F" stroke="#7A6520" stroke-width="5"/><path d="M1025 360 L995 430 L1030 430 L1005 490" fill="none" stroke="#C0392B" stroke-width="10" stroke-linejoin="round"/>
    <path d="M940 470 C780 540 560 540 470 480" fill="none" stroke="#4E545B" stroke-width="5"/>
    <text class="s" x="1025" y="560" text-anchor="middle">a shock: only</text><text class="s" x="1025" y="596" text-anchor="middle">with a machine</text></g>
  <path id="vf" d="{vf(940, 700, 180, 6)}" fill="none" stroke="#C0392B" stroke-width="5"/>
  <text id="t-v" class="s" x="1030" y="770" text-anchor="middle">and a shockable rhythm</text>
""")

save(2, "Basic life support", "2", [
 Q("The question. In basic life support outside hospital, which manoeuvre is generally not performed early, before chest compression?", "Basic life support outside hospital: which is **not** done before compressions?"),
 A("The answer is {reveal}C. {state}Electrical cardioversion.", ["Call for help", "Obtain airway", "Electrical cardioversion", "Ventilation"], 2, "**Cardioversion** is not an early step."),
 DIV,
 D("Steps with bare hands",
   "{a}Basic life support starts with steps that need no equipment, done in a fixed order. Check that the victim does not respond, and call for help, so a defibrillator is on its way. {b}Open the airway, {c}give breaths, {d}then compress the chest without stopping. {e}A shock needs a defibrillator and a shockable rhythm, so it is not an early step.",
   svg,
   [show("#ph", "a", pop=True, note="No equipment: unresponsive? call for help."), show("#n1", at=0.3, pop=True),
    show("#tilt", "b", dur=0.5, note="Airway: head tilt."), show("#n2", at=0.3, pop=True),
    flow("#br", "c", count=4, dur=1.0, color="#AEC8EC", r=12, note="Breathing (the book's A-B-C order)."), show("#n3", at=0.3, pop=True),
    show("#hn", "d", dur=0.4, note="Compressions, uninterrupted."), to("#hn", at=0.4, y=24, dur=0.3, repeat=9, yoyo=True), show("#n4", at=0.3, pop=True),
    show("#aed", "e", pop=True, note="Defibrillation needs a machine and a shockable rhythm."), drw("#vf", at=0.6, dur=1.0), show("#t-v", at=1.2)],
   hidden=["#ph", "#tilt", "#hn", "#n1", "#n2", "#n3", "#n4", "#aed", "#t-v"]),
 P("Today's order", "{a}Current guidelines start compressions even earlier, before airway and breathing: C A B. {b}And they give a shock as soon as a defibrillator arrives.",
   [I("a", "Now **C-A-B**: compressions first", tone="hl"), I("b", "Shock **as soon as** the defibrillator arrives")]),
 R("Take home. {a}The first steps need only hands. {answer}Electrical cardioversion is not one of them.",
   [("a", "Call, airway, breaths, **compressions**")],
   "C · **Cardioversion** is not early"),
])
