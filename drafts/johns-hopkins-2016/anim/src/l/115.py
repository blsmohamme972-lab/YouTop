from sb import *
from atlas import *
from parts import sarcomere

SR = "M190 150 L810 150 C860 150 860 236 810 236 L190 236 C140 236 140 150 190 150 Z"
ca = lambda x, y: f'<circle cx="{x}" cy="{y}" r="11" fill="#E6B94F" stroke="#9A7420" stroke-width="3"/>'
atp = lambda i, x, y: f'<g id="{i}"><rect x="{x}" y="{y}" width="92" height="44" rx="22" fill="#2F7D5B"/><text x="{x + 46}" y="{y + 31}" text-anchor="middle" style="fill:#FBF9F4;font-size:26px;font-weight:600">ATP</text></g>'
svg = SVG("0 60 1000 860", f"""
  {DEFS}{vol(SR, "tis", "sr", lx=.3, ly=.1)}<text class="mono" x="500" y="120" text-anchor="middle">SARCOPLASMIC RETICULUM</text>
  <g id="store">{"".join(ca(x, y) for x, y in ((250, 180), (310, 206), (380, 178), (450, 208), (520, 180), (590, 206), (650, 180)))}</g>
  {sarcomere(500, 500, 300)}
  <g id="free">{"".join(ca(x, y) for x, y in ((330, 420), (420, 470), (520, 440), (600, 500), (380, 560), (560, 580), (660, 430), (470, 530)))}</g>
  <g id="pump"><circle cx="760" cy="238" r="34" fill="#F4F1EA" stroke="#2F7D5B" stroke-width="6"/><path d="M760 258 L760 220 M746 232 L760 216 L774 232" fill="none" stroke="#2F7D5B" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>
  {atp("a1", 820, 262)}{atp("a2", 870, 316)}{atp("a3", 820, 370)}
  <path id="fd" d="M430 236 L430 400" fill="none" stroke="none"/><path id="fu" d="M760 420 L760 250" fill="none" stroke="none"/>
  {lab("l-s", 60, 800, ["Systole: calcium runs out of its store,", "down its gradient"])}
  {lab("l-d", 60, 800, ["Diastole: calcium is pumped back,", "uphill, by ATP"], cls="hl")}
  {lab("l-i", 60, 800, ["No ATP: calcium stays,", "the muscle cannot relax"], cls="bad")}
""")
IN = 62
save(115, "Myocardial energetics", "23.5", [
 Q("The question. Which is true for myocardial function?",
   "Which is true for **myocardial function**?"),
 A("The correct answer is {reveal}B. {state}Diastole is more energy dependent than systole.",
   ["The primary energy source for the myocardium is glucose", "Diastole is more energy dependent than systole", "LV hypertrophy compromises perfusion solely by increasing capillary distance",
    "Increased wall thickness increases wall stress", "Uniform distribution of ion channels stabilizes electrical activity"], 1,
   "**Diastole** is more energy dependent than systole."),
 DIV,
 D("Relaxing costs more",
   "{s}In systole, calcium pours out of the sarcoplasmic reticulum, down its gradient, and the filaments slide together. {d}To relax, the cell must pump that calcium back, uphill, and every cross-bridge needs ATP to let go. Diastole is the expensive part. {i}So when coronary flow runs short and ATP falls, calcium stays in the filaments, and relaxation fails before contraction does.",
   svg,
   [flow("#fd", "s", until="d", count=5, dur=1.0, color="#E6B94F", r=10, note="Systole: calcium leaves the sarcoplasmic reticulum, down its gradient."), hide("#store", dur=0.8), show("#free", at=0.5, stagger=0.06), to("#scl", at=0.6, x=IN, dur=0.6), to("#scr", x=-IN, dur=0.6), show("#l-s"),
    hide("#l-s", "d", dur=0.2), show("#l-d"), pulse("#pump", times=3, note="Diastole: an ATP pump returns calcium, and ATP releases the cross-bridges."), flow("#fu", until="i", count=5, dur=1.2, color="#E6B94F", r=10),
    hide("#a1", at=0.8, dur=0.4), hide("#a2", at=1.6, dur=0.4), hide("#free", at=1.2, dur=1.2), show("#store", dur=1.2), to("#scl", at=2.0, x=0, dur=0.8), to("#scr", x=0, dur=0.8),
    hide("#l-d", "i", dur=0.2), hide("#a3", dur=0.4), show("#l-i", at=0.3), hide("#store", at=0.6, dur=0.6), show("#free", stagger=0.06, note="Ischaemia: without ATP the calcium stays and the muscle stays stiff. Relaxation fails first."), to("#scl", at=1.0, x=IN, dur=0.6), to("#scr", x=-IN, dur=0.6), to("#pump circle", at=1.4, stroke="#C4412A", dur=0.5), to("#pump path", stroke="#C4412A", dur=0.5)],
   hidden=["#free", "#l-s", "#l-d", "#l-i"]),
 WN("{a}The main fuel of the heart is fatty acids, not glucose. {c}Hypertrophy compromises perfusion in more than one way, not by capillary distance alone. {d}A thicker wall lowers wall stress. {e}And ion channels are not uniformly distributed.",
    [W("a", 0, "Main fuel: **fatty acids**"), W("c", 2, "Not by distance **alone**"), W("d", 3, "Thicker wall: **lower** wall stress"), W("e", 4, "Channels are **not uniform**")]),
 R("Take home. {a}Relaxation needs ATP, to pump calcium back and to release the cross-bridges. {answer}Diastole is more energy dependent than systole.",
   [("a", "Ischaemia: **relaxation fails first**")],
   "B · **Diastole** is more energy dependent"),
])
