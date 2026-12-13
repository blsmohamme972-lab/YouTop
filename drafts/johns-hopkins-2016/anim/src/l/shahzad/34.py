from sb import *
from atlas import *

PL = lambda i, cx: f'<g id="{i}"><ellipse cx="{cx}" cy="420" rx="170" ry="120" fill="#EBD3DF" stroke="#8E5C80" stroke-width="4"/><ellipse cx="{cx - 40}" cy="400" rx="30" ry="22" fill="#B07A9E" opacity=".5"/><ellipse cx="{cx + 40}" cy="450" rx="22" ry="16" fill="#B07A9E" opacity=".5"/></g>'
REC = lambda i, x, y, rot: f'<g id="{i}" transform="rotate({rot} {x} {y})"><path d="M{x} {y} L{x} {y - 34} M{x} {y - 34} L{x - 16} {y - 58} M{x} {y - 34} L{x + 16} {y - 58}" stroke="#2F7D5B" stroke-width="8" stroke-linecap="round" fill="none"/></g>'
svg = SVG("0 160 1000 640", DEFS + PL("p1", 230) + PL("p2", 770) + REC("r1", 398, 420, 90) + REC("r2", 602, 420, -90) + REC("r3", 230, 300, 0) + REC("r4", 770, 300, 0) + f"""
  <g id="fib"><path d="M456 420 L544 420" stroke="#C3952E" stroke-width="16" stroke-linecap="round"/><circle cx="456" cy="420" r="14" fill="#E6B94F"/><circle cx="544" cy="420" r="14" fill="#E6B94F"/></g>
  <g id="small"><circle cx="230" cy="230" r="15" fill="#5B6EBA" stroke="#3F4D94" stroke-width="3"/><circle cx="770" cy="230" r="15" fill="#5B6EBA" stroke="#3F4D94" stroke-width="3"/></g>
  <g id="big"><path d="M500 300 L500 360 M500 300 L456 240 M500 300 L544 240" stroke="#9A7420" stroke-width="26" stroke-linecap="round" fill="none"/><path d="M500 300 L500 360 M500 300 L456 240 M500 300 L544 240" stroke="#E6B94F" stroke-width="16" stroke-linecap="round" fill="none"/></g>
  {lab("l-f", 380, 560, ["fibrinogen bridges", "two platelets"], cls="", anchor="start", lh=34)}
  {lab("l-s", 40, 760, ["tirofiban, eptifibatide: small, specific, on and off in hours"], cls="good")}
  {lab("l-b", 40, 760, ["abciximab: a big antibody, sticks for 1 to 2 days"], cls="hl")}
""")

save(34, "Antiplatelet drugs", "34", [
 Q("The question. Which statement about the glycoprotein two B three A inhibitors is correct?",
   "Which statement about the **GP IIb/IIIa inhibitors** is correct?"),
 A("The correct answer is {reveal}C. {state}Tirofiban binds to the receptor in a rapidly reversible manner.",
   ["Tirofiban is a large mouse-human antibody fragment", "Abciximab binding is specific", "Tirofiban binds to the GP IIb/IIIa receptors in a rapidly reversible manner",
    "Abciximab has an elimination half-life of 7 days", "Eptifibatide and tirofiban act longer than abciximab"], 2,
   "**Tirofiban**: rapidly **reversible** binding."),
 DIV,
 D("Holding platelets apart",
   "{f}Platelets stick together when fibrinogen bridges their glycoprotein two B three A receptors. {s}Tirofiban and eptifibatide are small, specific molecules. They take the receptor and let it go quickly, so their effect fades in hours. {b}Abciximab is a large antibody fragment. It binds tightly and less specifically, and platelets stay inhibited for one to two days, although its half-life in the blood is only thirty minutes.",
   svg,
   [show("#p1, #p2", "f", dur=0.6, note="GP IIb/IIIa: the final common pathway of platelet aggregation."), show("#r1, #r2, #r3, #r4", at=0.4, pop=True, stagger=0.15), show("#fib", at=1.2, pop=True), show("#l-f", at=1.2),
    hide("#fib", "s", dur=0.4, note="Low affinity, highly specific, rapidly reversible."), show("#small", at=0.3, pop=True), to("#small", at=0.9, y=50, dur=0.6, repeat=3, yoyo=True), show("#l-s", at=0.4), hide("#l-f", dur=0.2),
    hide("#small", "b", dur=0.3, note="High affinity, nonspecific, slowly reversible: 24 to 48 hours."), show("#big", at=0.3, pop=True), pulse("#big", at=1.2, times=2, scale=1.05), hide("#l-s", dur=0.2), show("#l-b", at=0.3)],
   hidden=["#p1", "#p2", "#r1", "#r2", "#r3", "#r4", "#fib", "#small", "#big", "#l-f", "#l-s", "#l-b"]),
 TB("Three drugs", "{a}Abciximab: one to two days. {b}Tirofiban: four to eight hours. {c}Eptifibatide: two to four hours.",
    ["Drug", "Binding", "Effect lasts"],
    [ROW(["Abciximab", "nonspecific, slowly reversible", "24-48 h"], "a"), ROW(["Tirofiban", "specific, **rapidly reversible**", "4-8 h"], "b", hi=True), ROW(["Eptifibatide", "specific, rapidly reversible", "2-4 h"], "c")]),
 R("Take home. {a}Small molecules come off fast. {answer}Tirofiban binds to the receptors in a rapidly reversible manner.",
   [("a", "Abciximab lasts; the small ones **wear off**")],
   "C · **Tirofiban**: rapidly reversible"),
])
