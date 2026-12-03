from sb import *
from math import cos, sin, radians

GX, GY, GR = 250, 700, 110
def gp(mm, r=GR):
    a = radians(180 - mm / 100 * 180)
    return GX + r * cos(a), GY - r * sin(a)
def arc(m0, m1, r=GR):
    (x0, y0), (x1, y1) = gp(m0, r), gp(m1, r)
    return f"M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"
def rot(mm): return (mm - 50) / 50 * 90
LUM = "M100 300 L500 300 L800 180 L800 280 L540 370 L800 460 L800 560 L500 440 L100 440 Z"
CAST = "M200 318 L494 318 L770 210 L778 246 L562 366 L778 478 L770 522 L494 422 L200 422 C178 400 178 340 200 318 Z"

svg = SVG("40 70 820 740", f"""
  <path d="{LUM}" fill="#5E1418" stroke="#C98A8A" stroke-width="14" stroke-linejoin="round"/>
  <text id="t-pa" class="mono" x="110" y="270">PULMONARY ARTERY</text>
  <path id="fb" d="M90 370 L190 370" fill="none"/>
  <path id="fu" d="M90 350 L500 350 L800 232" fill="none"/><path id="fl" d="M90 392 L500 392 L800 508" fill="none"/>
  <g id="cast"><path d="{CAST}" fill="#E8DCC0" stroke="#F7EFDC" stroke-width="3" stroke-linejoin="round"/>
    <path id="plane" d="{CAST}" fill="none" stroke="#FFD166" stroke-width="6" stroke-dasharray="12 9" stroke-linejoin="round"/></g>
  <path id="cut" d="M230 300 L430 300" fill="none" stroke="#4ADE80" stroke-width="8" stroke-linecap="round"/>
  <g id="l-clot"><text class="bad" x="350" y="382" text-anchor="middle" style="fill:#7F1D1D">Organised clot</text></g>
  <g id="l-spec"><text class="s" x="440" y="150" style="font-size:26px">the cast, tails and all</text></g>
  <!-- pressure -->
  <path d="{arc(0, 100)}" fill="none" stroke="#3B4350" stroke-width="20" stroke-linecap="round"/>
  <path d="{arc(60, 100)}" fill="none" stroke="#F87171" stroke-width="20" stroke-linecap="round"/>
  <path id="needle" d="M{GX} {GY} L{GX} {GY - 92}" stroke="#FFD166" stroke-width="8" stroke-linecap="round" transform="rotate({rot(88):.1f} {GX} {GY})"/>
  <circle cx="{GX}" cy="{GY}" r="12" fill="#FFD166"/>
  <text class="mono" x="{GX}" y="760" text-anchor="middle">PA PRESSURE</text>
  <g id="l-hi"><text class="bad" x="420" y="690">Suprasystemic</text></g>
  <g id="l-lo"><text class="good" x="420" y="690">Pressure falls</text></g>
""")

save(224, "Pulmonary endarterectomy", "45.4", [
 Q("The question. A man has severe thromboembolic pulmonary hypertension, with suprasystemic pressures. The angiogram shows both lower lobes occluded, and webs in the upper lobes. What is the best course?",
   "Severe pulmonary hypertension from **chronic thromboembolic disease**.",
   ask="Which is the best course of action?",
   facts=["48-year-old man", "Suprasystemic PA pressures", "PVR over 1000", "Both lower lobes occluded", "Webs in the upper lobes"]),
 A("The correct answer is {reveal}D: proceed with surgical therapy. {state}Reachable disease is removed by pulmonary endarterectomy.",
   ["Continue anticoagulation and diuretic therapy", "Continue anticoagulation and diuretics; add medical therapy for pulmonary hypertension",
    "Anticoagulation, diuretics, pulmonary hypertension drugs; reassess pressures in 6 months",
    "Proceed with surgical therapy", "Decline further therapy due to irreversible pulmonary hypertension"], 3,
   "Surgically accessible CTEPH goes to **pulmonary endarterectomy**, however high the pressure."),
 DIV,
 D("Pulmonary endarterectomy",
   "{clot}Organised clot lines the arteries, and no drug dissolves it. {open}Under circulatory arrest the artery is opened, {plane}a plane is found within its wall, {pull}and the cast is peeled out, tails and all. {flow}Blood flows again, and the pressure falls.",
   svg,
   [flow("#fb", "clot", until="pull", count=2, dur=1.0, note="Organised, fibrous clot blocks the arteries. No drug dissolves it."), show("#l-clot"), show("#l-hi"),
    drw("#cut", "open", dur=0.8, note="Under circulatory arrest, the pulmonary artery is opened."),
    show("#plane", "plane", dur=0.6, note="A plane is developed within the arterial wall, around the cast."), hide("#l-clot", dur=0.3),
    to("#cast", "pull", x=-110, y=-172, rotation=-6, scale=0.55, transformOrigin="0% 50%", dur=1.8, ease="power2.inOut", note="The cast is peeled out whole, with its tails."),
    hide("#cut, #plane", dur=0.4, at=1.2), hide("#t-pa", dur=0.3), show("#l-spec", at=1.6),
    flow("#fu", "flow", count=5, dur=1.6, note="The arteries are open again: the pressure falls at once."), flow("#fl", count=5, dur=1.6, at=0.3),
    to("#needle", rotation=rot(30), svgOrigin=f"{GX} {GY}", dur=1.8, at=0.3), hide("#l-hi", dur=0.3, at=0.3), show("#l-lo", at=1.0)],
   hidden=["#plane"]),
 F("What comes out", "{sp}These are the casts removed from one patient, {tail}each with tails from the segmental arteries.",
   "lib:images/shields-thoracic/fig-79.5.jpg", "Shields' General Thoracic Surgery, Fig. 79.5",
   [M("ring", "sp", x=0.24, y=0.33, r=0.19, label="Cast of a lobar artery", tone="hl", side="bottom"),
    M("pointer", "tail", x=0.42, y=0.86, label="Tails from segmental branches", side="top")]),
 WN("{c}Drugs and waiting do not remove the obstruction: they let the right ventricle fail. {e}And this hypertension is not irreversible: its cause can be taken out.",
   [W("c", 2, "Waiting lets the right ventricle fail"), W("e", 4, "Not irreversible: the obstruction can be removed")]),
 R("Take home. {a}A high resistance raises the risk, but it is the reason to operate. {answer}If the disease can be reached: pulmonary endarterectomy.",
   [("a", "High resistance raises the risk, but it is **the reason to operate**")],
   "D · Proceed with **surgical therapy**"),
])
