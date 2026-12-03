from sb import *
from math import cos, sin, radians

CX, CY, RR = 450, 400, 250
def pt(deg, r=RR): return CX + r * cos(radians(deg)), CY - r * sin(radians(deg))
(lx, ly), (rx, ry) = pt(156), pt(24)
(ax, ay), (bx, by) = pt(200), pt(340)
posts = ""
for deg in (150, 30, 270):
    (x0, y0), (x1, y1) = pt(deg, RR - 4), pt(deg, RR + 34)
    posts += f'<path d="M{x0:.0f} {y0:.0f} L{x1:.0f} {y1:.0f}" stroke="#F3E3C3" stroke-width="9" stroke-linecap="round"/>'
hx, hy = pt(34, 212)
TROUGH = "M352 214 L470 202 L470 440 L352 432 Z"

svg = SVG("40 80 820 680", f"""
  <circle cx="{CX}" cy="{CY}" r="{RR}" fill="#1E0A0D" stroke="#C98A8A" stroke-width="12"/>
  <path id="sept" d="M{lx:.1f} {ly:.1f} A{RR} {RR} 0 0 1 {rx:.1f} {ry:.1f} C612 486 288 486 {lx:.1f} {ly:.1f} Z" fill="#9B3D3A" stroke="#D98272" stroke-width="4"/>
  <path d="M{ax:.1f} {ay:.1f} A{RR} {RR} 0 0 0 {bx:.1f} {by:.1f} C600 562 300 562 {ax:.1f} {ay:.1f} Z" fill="#F1DFC0" stroke="#FFF6E3" stroke-width="3"/>
  {posts}
  <text class="mono" x="450" y="118" text-anchor="middle">RIGHT CORONARY CUSP</text>
  <text class="mono" x="176" y="640" text-anchor="middle" style="font-size:22px">LEFT CUSP</text>
  <text class="mono" x="730" y="640" text-anchor="middle" style="font-size:22px">NON-CORONARY</text>
  <text class="mono" x="450" y="326" text-anchor="middle" style="fill:rgba(255,255,255,.85)" id="t-sept">SEPTUM</text>
  <text x="450" y="612" text-anchor="middle" style="fill:#5A2A33;font-size:26px">anterior mitral leaflet</text>
  <path id="trough" d="{TROUGH}" fill="#1E0A0D" stroke="#4ADE80" stroke-width="4" stroke-linejoin="round"/>
  <path id="deep" d="M411 240 L411 420" fill="none"/>
  <path id="c1" d="M470 202 L470 440" fill="none" stroke="#4ADE80" stroke-width="8" stroke-linecap="round"/>
  <path id="c2" d="M352 214 L352 432" fill="none" stroke="#4ADE80" stroke-width="8" stroke-linecap="round"/>
  <circle id="his" cx="{hx:.0f}" cy="{hy:.0f}" r="15" fill="#FFD166" stroke="#0C0B0A" stroke-width="3"/>
  <g id="l-1"><text class="good" x="486" y="262" style="font-size:27px">1</text></g>
  <g id="l-2"><text class="good" x="322" y="270" style="font-size:27px">2</text></g>
  <g id="l-ap"><text class="good" x="411" y="476" text-anchor="middle" style="font-size:25px">to the apex</text></g>
  <g id="l-his"><text class="hl" x="716" y="196">Conduction</text><text class="hl" x="716" y="232">tissue</text><path class="lead hl" d="M710 206 L{hx + 16:.0f} {hy - 6:.0f}"/></g>
""")

save(229, "Septal myectomy", "46.4", [
 Q("The question. Surgical repair of hypertrophic cardiomyopathy may include all of the following except which?",
   "Surgical repair of **HCM** may include all of the following **except**:"),
 A("The correct answer is {reveal}B: incision of the ventricular wall below the commissure between the left and right coronary cusps. {state}That incision is not part of the repair.",
   ["Septal myectomy", "Incision of the ventricular wall below the commissure of left and right coronary cusps",
    "Mitral valve replacement", "Unroofing of the LAD", "Extension of the ventricular incision toward the apex"], 1,
   "An incision of the ventricular wall below the **left-right commissure** is not part of the repair."),
 DIV,
 D("The myectomy, from above",
   "{view}Through the aortic valve, the surgeon looks down on the septum. {first}The first cut is made beneath the right coronary cusp, {second}the second to its left, {out}and the bar of muscle between them is removed, {apex}down toward the apex. {safe}The cuts stay clear of the membranous septum, where the conduction tissue runs.",
   svg,
   [pulse("#sept", "view", times=1, scale=1.03, note="The surgeon's view through the aortic valve: the septum bulges below the right cusp."),
    drw("#c1", "first", dur=0.9, note="First cut: beneath the nadir of the right coronary cusp."), show("#l-1", at=0.5),
    drw("#c2", "second", dur=0.9, note="Second cut: to its left."), show("#l-2", at=0.5),
    show("#trough", "out", dur=0.8, note="The bar of muscle between the cuts is removed."), hide("#t-sept", dur=0.3),
    flow("#deep", "apex", count=3, dur=1.4, color="#4ADE80", r=7, note="The trough is carried down toward the apex."), show("#l-ap", at=0.3),
    pulse("#his", "safe", times=3, scale=1.4, note="Away from the membranous septum: the conduction tissue lies there."), show("#l-his")],
   hidden=["#trough"]),
 F("At operation", "{blade}Here the blade enters the septum, under the right cusp.",
   "lib:images/kirklin-5e/fig-19.19.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 19.19",
   [M("ring", "blade", x=0.27, y=0.5, r=0.06, label="Blade in the septum", tone="good", side="bottom")],
   crop={"x": 0, "y": 0, "w": 0.52, "h": 1}),
 P("What else the operation may include",
   "The operation may also include {a}mitral valve repair or replacement, {b}unroofing a bridged LAD, {c}and extending the trough to the apex.",
   [I("a", "Mitral valve repair or replacement", "When the valve itself is abnormal", "good", "check"),
    I("b", "Unroofing of the LAD", "For a muscular bridge", "good", "check"),
    I("c", "Extension toward the apex", "For obstruction that lies low in the ventricle", "good", "check")]),
 R("Take home. {a}The myectomy is cut in the septum, beneath the right coronary cusp. {answer}The ventricular wall below the left-right commissure is not incised.",
   [("a", "The myectomy is cut in the **septum**, beneath the right coronary cusp")],
   "B · No incision of the wall below the **left-right commissure**"),
])
