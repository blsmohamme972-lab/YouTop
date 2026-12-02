from sb import *
from math import cos, sin, radians

CX, CY, RAD = 450, 380, 150
def pt(deg, r=RAD):
    return (round(CX + r * cos(radians(deg)), 1), round(CY - r * sin(radians(deg)), 1))
KA, KB, KC = pt(150), pt(-10), pt(250)          # the three commissures
PM = (443, 387)                                # where the leaflets meet
def toward(c, f):
    return (round(PM[0] + f * (c[0] - PM[0]), 1), round(PM[1] + f * (c[1] - PM[1]), 1))
a, b, c = toward(KA, .62), toward(KB, .62), toward(KC, .62)
gap = f"M{a[0]} {a[1]} Q{PM[0] + 6} {PM[1] - 4} {b[0]} {b[1]} Q{PM[0] + 2} {PM[1] + 8} {c[0]} {c[1]} Q{PM[0] - 8} {PM[1]} {a[0]} {a[1]} Z"
r0, r1 = pt(138, 163), pt(216, 163)
av = pt(166, 200)

svg = SVG("0 110 900 580", f"""
  <circle cx="{CX}" cy="{CY}" r="262" fill="#3A1820" stroke="#B8707A" stroke-width="5"/>
  <text class="mono" x="{CX}" y="598" text-anchor="middle">RIGHT ATRIUM</text>
  <g id="valve">
    <circle cx="{CX}" cy="{CY}" r="{RAD}" fill="#F1DFC0" stroke="#C98A8A" stroke-width="9"/>
    <g fill="none" stroke="#5A2A33" stroke-width="5" stroke-linecap="round">
      <path d="M{PM[0]} {PM[1]} L{KA[0]} {KA[1]}"/><path d="M{PM[0]} {PM[1]} L{KB[0]} {KB[1]}"/><path d="M{PM[0]} {PM[1]} L{KC[0]} {KC[1]}"/>
    </g>
    <text x="478" y="305" text-anchor="middle" style="fill:#8A6352;font-size:19px;letter-spacing:.1em">ANTERIOR</text>
    <text x="505" y="470" text-anchor="middle" style="fill:#8A6352;font-size:19px;letter-spacing:.1em">POSTERIOR</text>
    <text x="362" y="418" text-anchor="middle" style="fill:#8A6352;font-size:19px;letter-spacing:.1em">SEPTAL</text>
    <path id="gap" d="{gap}" fill="#B91C1C" stroke="#5A2A33" stroke-width="4" stroke-linejoin="round"/>
    <path id="ring" d="M{r0[0]} {r0[1]} A163 163 0 1 1 {r1[0]} {r1[1]}" fill="none" stroke="#4ADE80" stroke-width="15" stroke-linecap="round"/>
  </g>
  <circle id="ok" cx="{PM[0]}" cy="{PM[1]}" r="38" fill="none" stroke="#4ADE80" stroke-width="6"/>
  <circle cx="{av[0]}" cy="{av[1]}" r="10" fill="#FFD166"/>
  <text x="150" y="{av[1] - 30}" text-anchor="end" style="font-size:28px">AV node</text><path class="lead" d="M156 {av[1] - 34} L{av[0] - 14} {av[1] - 4}"/>
  <g id="l-dil"><text class="hl" x="748" y="250">Annulus</text><text class="hl" x="748" y="286">stretches</text><path class="lead hl" d="M742 262 L672 290"/></g>
  <g id="l-leak"><text class="bad" x="748" y="560">Leaflets</text><text class="bad" x="748" y="596">pulled apart</text><path class="lead bad" d="M742 560 L520 410"/></g>
  <g id="l-ring"><text class="good" x="748" y="250">Annuloplasty</text><text class="good" x="748" y="286">ring</text><path class="lead good" d="M742 262 L668 280"/></g>
  <g id="l-open"><text class="good" x="150" y="{av[1] + 40}" text-anchor="end" style="font-size:26px">ring left</text><text class="good" x="150" y="{av[1] + 72}" text-anchor="end" style="font-size:26px">open here</text></g>
""")

save(183, "Tricuspid valve surgery", "37.3", [
 Q("The question. Which of these is not an indication for tricuspid valve surgery?",
   "Which of the following is **not** an indication for **tricuspid valve surgery**?"),
 A("The correct answer is {reveal}E: regurgitation with a pulmonary artery systolic pressure below 60. {state}That alone is no reason to operate.",
   ["Severe TR in patients with mitral disease requiring mitral valve surgery", "Severe symptomatic primary TR",
    "Severe TR secondary to diseased or abnormal tricuspid leaflets",
    "TR at mitral surgery with pulmonary hypertension or tricuspid annular dilation",
    "TR and pulmonary artery systolic pressure less than 60 mm Hg"], 4,
   "TR with a PA systolic pressure **below 60 mm Hg** is not, on its own, an indication for surgery."),
 DIV,
 D("Functional tricuspid regurgitation",
   "Most tricuspid regurgitation is functional. {n}The leaflets are normal and meet in the centre. {d}When the right ventricle dilates, the annulus stretches along its free wall, {gap}the leaflets are pulled apart, and the valve leaks. {ring}A ring brings the annulus back, {close}and the leaflets meet again.",
   svg,
   [show("#ok", "n", pop=True, note="Normal: three leaflets meet in the centre."),
    hide("#ok", "d", dur=0.25),
    to("#valve", scale=1.2, svgOrigin="309 431", dur=1.8, note="The right ventricle dilates: the annulus stretches along its free wall."),
    show("#l-dil", at=0.9),
    show("#gap", "gap", pop=True, note="The leaflets no longer meet: functional regurgitation."), show("#l-leak", at=0.3),
    hide("#l-dil, #l-leak", "ring", dur=0.3),
    drw("#ring", dur=1.3, note="An annuloplasty ring, left open at the AV node."), show("#l-ring, #l-open", at=0.8),
    to("#valve", "close", scale=1, svgOrigin="309 431", dur=1.3, note="The annulus is reduced and the leaflets meet again."),
    hide("#gap", dur=0.9), hide("#l-ring", dur=0.3), show("#ok", at=1.3, pop=True)]),
 F("Ring annuloplasty", "{c}Sutures are placed round the annulus, {d}then the ring is tied down, open near the conduction tissue.",
   "lib:images/bojar-perioperative-cardiac/fig-1.19.jpg", "Bojar, Manual of Perioperative Care in Adult Cardiac Surgery, Fig. 1.19",
   [M("pointer", "c", x=0.33, y=0.80, label="Sutures round the annulus", side="top"),
    M("ring", "d", x=0.735, y=0.845, r=0.07, label="Open at the AV node and His bundle", tone="hl", side="top")],
   crop={"x": 0, "y": 0.55, "w": 1, "h": 0.45}),
 P("When to operate",
   "{a}Repair the valve when regurgitation is severe. {b}At mitral surgery, repair even milder regurgitation if the annulus is 40 millimetres or more, or with pulmonary hypertension. {c}A leak alone, with a pulmonary pressure below 60, does not qualify.",
   [I("a", "Severe TR", "At left-sided valve surgery, or symptomatic primary TR", "good", "check"),
    I("b", "Milder TR at mitral surgery", "If the annulus is 40 mm or more, or with pulmonary hypertension", "good", "check"),
    I("c", "TR with PA pressure below 60 mm Hg", "Not an indication by itself", "bad", "cross")]),
 R("Take home. {a}Functional tricuspid regurgitation is a disease of the annulus. {answer}A leak with a pulmonary pressure below 60 is not, by itself, an indication.",
   [("a", "Functional TR is a disease of the **annulus**: treat it with a ring")],
   "E · TR with PA systolic pressure **below 60 mm Hg** is not an indication"),
])
