from sb import *
from math import cos, sin, radians

GX, GY, GR = 250, 330, 140
def gp(mm, r=GR):          # where a pressure sits on the dial: 0 at the left, 75 at the right
    a = radians(180 - mm / 75 * 180)
    return GX + r * cos(a), GY - r * sin(a)
def arc(m0, m1, r=GR):
    (x0, y0), (x1, y1) = gp(m0, r), gp(m1, r)
    return f"M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}"
ticks = ""
for mm in (0, 25, 50, 75):
    (x0, y0), (x1, y1), (tx, ty) = gp(mm, GR - 14), gp(mm, GR + 14), gp(mm, GR + 44)
    ticks += f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}" stroke="#EEF2F6" stroke-width="4"/><text class="s" x="{tx:.0f}" y="{ty + 8:.0f}" text-anchor="middle" style="font-size:24px">{mm}</text>'
def rot(mm): return (mm - 37.5) / 37.5 * 90
LV0 = "M650 250 C694.2 250 730 285.8 730 330 C730 374.2 694.2 410 650 410 C605.8 410 570 374.2 570 330 C570 285.8 605.8 250 650 250 Z"
LV1 = "M650 250 C694.2 250 730 285.8 730 330 C730 374.2 694.2 410 650 410 C624 410 616 374 616 330 C616 286 624 250 650 250 Z"
RV0, RVH, RV1 = "M640 244 C490 232 490 428 640 416 Z", "M640 236 C456 222 456 438 640 424 Z", "M640 228 C420 210 420 450 640 432 Z"
people = ""
for i in range(10):
    x = 150 + i * 66
    cls = "pp ok" if i == 6 else "pp dead"
    people += f'<g class="{cls}"><circle cx="{x}" cy="610" r="15"/><path d="M{x-20} 676 C{x-20} 636 {x+20} 636 {x+20} 676 Z"/></g>'

svg = SVG("40 100 820 700", f"""
  <text class="mono" x="{GX}" y="134" text-anchor="middle">MEAN PA PRESSURE</text>
  <path d="{arc(0, 75)}" fill="none" stroke="#3B4350" stroke-width="22" stroke-linecap="round"/>
  <path d="{arc(50, 75)}" fill="none" stroke="#F87171" stroke-width="22" stroke-linecap="round"/>
  {ticks}
  <path id="needle" d="M{GX} {GY} L{GX} {GY - 118}" stroke="#FFD166" stroke-width="8" stroke-linecap="round" transform="rotate({rot(15):.1f} {GX} {GY})"/>
  <circle cx="{GX}" cy="{GY}" r="14" fill="#FFD166"/>
  <text id="r15" class="big" x="{GX}" y="410" text-anchor="middle">15 mm Hg</text>
  <text id="r30" class="big hl" x="{GX}" y="410" text-anchor="middle">30 mm Hg</text>
  <text id="r50" class="big bad" x="{GX}" y="410" text-anchor="middle">over 50</text>
  <!-- the ventricles in short axis -->
  <path id="rv" d="{RV0}" fill="#2B0E11" stroke="#B5655A" stroke-width="13" stroke-linejoin="round"/>
  <path id="lv" d="{LV0}" fill="#2B0E11" stroke="#9B3D3A" stroke-width="28"/>
  <text class="mono" x="560" y="338" text-anchor="end">RV</text><text class="mono" x="668" y="338" text-anchor="middle">LV</text>
  <g id="l-rv"><text class="bad" x="620" y="496" text-anchor="middle">RV dilates,</text><text class="bad" x="620" y="532" text-anchor="middle">septum flattens</text></g>
  <g id="ppl" fill="#E5EAF0">{people}</g>
  <g id="l-d"><text class="bad" x="450" y="740" text-anchor="middle">3 years, untreated: 9 in 10 have died</text></g>
""")

save(222, "Chronic thromboembolic disease", "45.2", [
 Q("The question. Once the mean pulmonary artery pressure exceeds 50 millimetres of mercury, what is the approximate 3-year mortality?",
   "Once the mean pulmonary artery pressure exceeds **50 mm Hg**, the **3-year mortality** is approximately:"),
 A("The correct answer is {reveal}E: 90 percent. {state}Above a mean pressure of 50, about nine in ten die within three years without treatment.",
   ["10 percent", "20 percent", "40 percent", "75 percent", "90 percent"], 4,
   "With a mean PA pressure above 50 mm Hg, about **90%** die within 3 years if untreated."),
 DIV,
 D("Pressure and the right ventricle",
   "{rise}Fibrous obstruction raises the pressure in the pulmonary arteries, and anticoagulation cannot remove it. {fifty}Once the mean pressure passes 50, the right ventricle dilates, the septum flattens, and the heart fails. {die}Untreated, about nine patients in ten die within three years. {op}That is why operable disease goes to endarterectomy without delay.",
   svg,
   [to("#needle", "rise", rotation=rot(30), svgOrigin=f"{GX} {GY}", dur=1.8, note="Organised clot obstructs the arteries: the pressure climbs."),
    hide("#r15", dur=0.2, at=0.6), show("#r30", at=0.8), to("#rv", attr={"d": RVH}, dur=1.8),
    to("#needle", "fifty", rotation=rot(56), svgOrigin=f"{GX} {GY}", dur=1.6, note="Above 50 mm Hg the right ventricle dilates and fails."),
    hide("#r30", dur=0.2, at=0.6), show("#r50", at=0.8, pop=True),
    to("#rv", attr={"d": RV1, "stroke-width": 20}, dur=1.6), to("#lv", attr={"d": LV1}, dur=1.6), show("#l-rv", at=1.2),
    show(".pp", "die", stagger=0.05, dur=0.3, note="Untreated, about 9 in 10 are dead within 3 years."),
    to(".dead", fill="#4B5563", opacity=0.45, dur=0.5, stagger=0.12, at=1.0), to(".ok", fill="#4ADE80", dur=0.5, at=1.0), show("#l-d", at=1.6),
    pulse(".ok", "op", times=2, scale=1.25, note="That outlook is why operable disease goes to endarterectomy early.")]),
 P("What decides the outcome",
   "{a}Death comes from right heart failure. {b}Anticoagulation prevents new clot, but cannot remove the scar. {c}Only endarterectomy can bring the pressure back down.",
   [I("a", "Right heart failure is the cause of death", None, "bad", "alert"),
    I("b", "Anticoagulation cannot remove the scar", "It only prevents new clot"),
    I("c", "Pulmonary endarterectomy", "The one treatment that removes the obstruction", "good", "check")]),
 R("Take home. {a}In chronic thromboembolic disease, the pressure tells the prognosis. {answer}Mean pressure above 50: about 90 percent mortality at three years.",
   [("a", "The **pressure** tells the prognosis")],
   "E · Mean PA pressure above 50 mm Hg: **90%** mortality at 3 years"),
])
