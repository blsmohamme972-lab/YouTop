from sb import *
from math import cos, sin, pi

def star(cx, cy, r=22, cls="sp"):
    pts = []
    for k in range(10):
        rr = r if k % 2 == 0 else r * 0.45
        a = -pi / 2 + k * pi / 5
        pts.append(f"{cx + rr * cos(a):.1f},{cy + rr * sin(a):.1f}")
    return f'<polygon class="{cls}" points="{" ".join(pts)}" fill="#FFD166" stroke="#0C0B0A" stroke-width="2"/>'
pv = [(232, 262), (206, 300), (228, 498), (668, 262), (672, 498)]
other = [(800, 300), (330, 196), (420, 370), (520, 440), (470, 600)]
VEIN = 'fill="none" stroke="#8A4A55" stroke-width="58" stroke-linecap="round"'

svg = SVG("30 60 840 700", f"""
  <path d="M800 130 L800 420" fill="none" stroke="#5B8DEF" stroke-width="46" stroke-linecap="round"/>
  <text class="mono" x="800" y="470" text-anchor="middle">SVC</text>
  <path d="M280 280 L150 222" {VEIN}/><path d="M280 480 L150 538" {VEIN}/><path d="M620 280 L750 222" {VEIN}/><path d="M620 480 L750 538" {VEIN}/>
  <path d="M300 230 C270 170 330 140 372 176 C392 196 380 226 356 236 Z" fill="#5A2A33" stroke="#B8707A" stroke-width="5"/>
  <rect x="250" y="220" width="400" height="340" rx="96" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <text class="mono" x="450" y="290" text-anchor="middle">LEFT ATRIUM</text>
  <text class="s" x="450" y="322" text-anchor="middle" style="font-size:23px">seen from behind</text>
  <path d="M300 596 C400 628 520 628 620 596" fill="none" stroke="#5B8DEF" stroke-width="22" stroke-linecap="round"/>
  <text class="mono" x="140" y="188" text-anchor="middle" style="font-size:22px">LEFT VEINS</text>
  <text class="mono" x="720" y="596" text-anchor="middle" style="font-size:22px">RIGHT VEINS</text>
  <g id="pvs">{"".join(star(x, y, 24, "sp pv") for x, y in pv)}</g>
  <g id="oth">{"".join(star(x, y, 24, "sp ot") for x, y in other)}</g>
  <ellipse class="abl" cx="246" cy="380" rx="62" ry="176" fill="none" stroke="#4ADE80" stroke-width="7" stroke-dasharray="16 10"/>
  <ellipse class="abl" cx="654" cy="380" rx="62" ry="176" fill="none" stroke="#4ADE80" stroke-width="7" stroke-dasharray="16 10"/>
  <g id="t-pv"><text class="hl" x="450" y="112" text-anchor="middle">In the pulmonary veins: about half</text></g>
  <g id="t-ot"><text class="bad" x="450" y="700" text-anchor="middle">Elsewhere: the other half</text></g>
  <g id="l-o"><text class="s" x="396" y="176" style="font-size:24px">appendage</text><text class="s" x="470" y="650" text-anchor="middle" style="font-size:24px">coronary sinus</text><text class="s" x="470" y="408" text-anchor="middle" style="font-size:24px">posterior wall</text></g>
  <g id="t-ab"><text class="good" x="450" y="112" text-anchor="middle">Vein isolation: half remain</text></g>
""")

save(212, "Atrial fibrillation", "43.2", [
 Q("The question. Which statement about the mechanisms of atrial fibrillation is correct?",
   "Which is **correct** regarding **mechanisms** of atrial fibrillation?"),
 A("The correct answer is {reveal}A: the triggers lie in the pulmonary veins only about 50 percent of the time. {state}Only about half of the triggers are in the veins.",
   ["Premature beats that trigger AF are only in the pulmonary veins about 50% of the time",
    "Conduction velocity within the pulmonary veins is faster than in surrounding atrial tissue",
    "The complex fiber orientation travels parallel within the pulmonary veins",
    "Circus movement reentry travels through the orifice of the pulmonary veins",
    "Leading circle reentry requires an anatomic obstacle for the circuit"], 0,
   "Triggers of AF lie in the **pulmonary veins** only about **half** the time."),
 DIV,
 D("Where the triggers are",
   "{pv}According to the book, only about half of the triggers come from the pulmonary veins. {els}The rest arise elsewhere: the superior vena cava, the left atrial appendage, the posterior wall, the coronary sinus. {pvi}So isolating the veins does not silence every trigger.",
   svg,
   [show(".pv", "pv", pop=True, stagger=0.12, dur=0.3, note="Triggers in the pulmonary veins: about half."), show("#t-pv", at=0.4),
    to("#pvs", opacity=0.45, dur=0.25, repeat=5, yoyo=True, at=0.9),
    show(".ot", "els", pop=True, stagger=0.35, dur=0.3, note="The rest: SVC, appendage, posterior wall, coronary sinus."), show("#l-o", at=0.6), show("#t-ot", at=0.8),
    hide("#t-pv", "pvi", dur=0.3), drw(".abl", dur=1.1, note="Isolating the veins silences only the first half."),
    hide("#pvs", dur=0.6, at=0.9), show("#t-ab", at=0.6), to("#oth", opacity=0.4, dur=0.3, repeat=9, yoyo=True, at=1.2)]),
 F("Why the veins fire", "{sl}Atrial muscle runs into the veins as sleeves. {slow}There, conduction is slower, and the fibres change direction abruptly: ground for re-entry.",
   "lib:images/sabiston-chest/fig-89.13.jpg", "Sabiston & Spencer Surgery of the Chest, Fig. 89.13",
   [M("ring", "sl", x=0.2, y=0.36, r=0.14, label="Muscle sleeve on a vein", tone="hl", side="bottom"),
    M("pointer", "slow", x=0.47, y=0.52, label="Fibres change direction", side="bottom")]),
 CMP("Two kinds of re-entry",
     "{a}Circus movement runs around an anatomical obstacle, such as a vein's orifice. {b}A leading circle needs no obstacle: it turns around a core of refractory tissue.",
     SIDE("a", "Circus movement", "hl", ["Around an anatomical obstacle", "For example the orifice of a vein"]),
     SIDE("b", "Leading circle", "sky", ["No obstacle needed", "Turns around a refractory core"])),
 R("Take home. {a}In paroxysmal fibrillation the veins dominate; later, other sites matter more. {answer}Overall, only about half of the triggers lie in the pulmonary veins.",
   [("a", "Paroxysmal AF: mostly the veins. Long-standing AF: **other sites** too")],
   "A · Triggers are in the pulmonary veins only **about 50%** of the time"),
])
