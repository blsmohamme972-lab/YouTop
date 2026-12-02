from sb import *
import re

def mix(d0, d1, f):
    """A path between two paths of the same commands."""
    a = re.findall(r"-?\d+\.?\d*|[A-Za-z]", d0); b = re.findall(r"-?\d+\.?\d*|[A-Za-z]", d1)
    out = []
    for x, y in zip(a, b):
        out.append(x if x.isalpha() else f"{float(x) + f * (float(y) - float(x)):.1f}")
    return " ".join(out)
LA0 = "M150 334 C150 190 240 120 330 120 C420 120 510 190 510 334 Z"
LA1 = "M150 334 C80 170 220 60 330 60 C440 60 580 170 510 334 Z"
CAV0 = "M200 326 C200 520 260 690 330 690 C400 690 460 520 460 326 Z"
CAVH = "M200 326 C222 500 274 656 330 656 C386 656 438 500 460 326 Z"
MUS0 = "M200 330 L150 330 C150 560 240 750 330 750 C420 750 510 560 510 330 L460 330 C460 520 400 690 330 690 C260 690 200 520 200 330 Z"
MUSH = "M200 330 L150 330 C132 570 232 778 330 778 C428 778 528 570 510 330 L460 330 C438 500 386 656 330 656 C274 656 222 500 200 330 Z"
def bez(p0, p1, p2, p3, t):
    u = 1 - t
    return tuple(u**3 * a + 3 * u * u * t * b + 3 * u * t * t * c + t**3 * d for a, b, c, d in zip(p0, p1, p2, p3))
scar = ""
for t in (0.3, 0.55, 0.8):
    x, y = bez((150, 334), (80, 170), (220, 60), (330, 60), t)
    scar += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="10" fill="#EADFC6"/><circle cx="{660 - x:.0f}" cy="{y:.0f}" r="10" fill="#EADFC6"/>'
def wavelet(i, cx, cy, r):
    return (f'<g id="w{i}" class="wv"><path d="M{cx + r} {cy} A{r} {r} 0 1 1 {cx} {cy - r}" fill="none" stroke="#7DD3FC" stroke-width="6" stroke-linecap="round"/>'
            f'<path d="M{cx} {cy - r} l-4 -13 l17 11 Z" fill="#7DD3FC"/></g>')
WV = [(1, 262, 210, 36), (2, 396, 196, 32), (3, 330, 270, 28)]
rows = ""
for k, (rid, name, y) in enumerate([("htn", "Hypertension", 150), ("hf", "Heart failure", 236), ("val", "Valve disease", 322), ("isc", "Coronary disease", 408)]):
    rows += (f'<g id="r-{rid}"><rect id="b-{rid}" class="panel" x="610" y="{y}" width="360" height="66" rx="16"/><text x="634" y="{y + 44}">{name}</text></g>'
             f'<path id="p-{rid}" d="M606 {y + 33} C560 {y + 33} 540 240 470 230" fill="none"/>')

svg = SVG("60 40 930 810", f"""
  <path id="la" d="{LA0}" fill="#3A1820" stroke="#B8707A" stroke-width="8" stroke-linejoin="round"/>
  <path id="cav" class="cavity" d="{CAV0}"/>
  <path id="mus" class="muscle" d="{MUS0}"/>
  <text class="mono" x="330" y="330" text-anchor="middle" style="fill:rgba(255,255,255,.8);font-size:22px"></text>
  <text class="mono" x="330" y="560" text-anchor="middle">LV</text>
  <path class="leaflet" d="M200 330 C240 334 290 360 324 420"/><path class="leaflet" d="M460 330 C420 334 370 360 336 420"/>
  <g id="scar">{scar}</g>
  {"".join(wavelet(*w) for w in WV)}
  <text id="t-la" class="mono" x="330" y="160" text-anchor="middle">LEFT ATRIUM</text>
  {rows}
  <g id="r-an"><rect class="panel" x="610" y="560" width="360" height="66" rx="16"/><text x="634" y="604" style="fill:rgba(255,255,255,.55)">Aortic aneurysm</text>
    <path d="M622 593 L950 593" stroke="#F87171" stroke-width="5" stroke-linecap="round"/></g>
  <g id="l-an"><text class="s" x="790" y="664" text-anchor="middle">no load on the atria</text></g>
  <g id="l-af"><text class="sky" x="330" y="832" text-anchor="middle">Stretch and scar: fibrillation</text></g>
""")
LIT = dict(fill="rgba(255,209,102,.2)", stroke="#FFD166", dur=0.4)
steps = [to("#b-htn", "htn", **LIT, note="Hypertension, the commonest: a thick, stiff ventricle raises atrial pressure."),
         to("#mus", attr={"d": MUSH}, dur=1.3), to("#cav", attr={"d": CAVH}, dur=1.3),
         flow("#p-htn", count=3, dur=1.0, color="#FFD166", r=7, until="hf"), to("#la", attr={"d": mix(LA0, LA1, .3)}, dur=1.2, at=0.8), hide("#t-la", dur=0.3, at=0.8),
         to("#b-hf", "hf", **LIT, note="Heart failure, valve disease and coronary disease load the atria too."),
         flow("#p-hf", count=2, dur=0.8, color="#FFD166", r=7, until="valve"), to("#la", attr={"d": mix(LA0, LA1, .55)}, dur=0.8, at=0.3),
         to("#b-val", "valve", **LIT), flow("#p-val", count=2, dur=0.8, color="#FFD166", r=7, until="isch"), to("#la", attr={"d": mix(LA0, LA1, .8)}, dur=0.8, at=0.3),
         to("#b-isc", "isch", **LIT), flow("#p-isc", count=2, dur=0.8, color="#FFD166", r=7, until="af"), to("#la", attr={"d": LA1}, dur=0.8, at=0.3),
         show("#scar", "af", note="Stretch and fibrosis make the substrate of atrial fibrillation."), show(".wv", stagger=0.15, at=0.3), show("#l-af", at=0.5)]
steps += [to(f"#w{i}", rotation=(360 if i % 2 else -360), svgOrigin=f"{cx} {cy}", dur=1.0 + 0.2 * i, repeat=12, ease="none", at=0.3) for i, cx, cy, r in WV]
steps += [show("#r-an", "aneu", note="An aortic aneurysm puts no load on the atria: no link."), show("#l-an", at=0.4)]

save(213, "Atrial fibrillation", "43.3", [
 Q("The question. Which of these is not associated with atrial fibrillation?",
   "Which is **not** associated with **atrial fibrillation**?"),
 A("The correct answer is {reveal}B: aortic aneurysm. {state}An aortic aneurysm is not a companion of atrial fibrillation.",
   ["Hypertension", "Aortic aneurysm", "Congestive heart failure", "Valvular heart disease", "Ischemic heart disease"], 1,
   "**Aortic aneurysm** is not one of the conditions associated with atrial fibrillation."),
 DIV,
 D("What loads the atria",
   "Atrial fibrillation follows whatever stretches or scars the atria. {htn}Hypertension, the commonest: a thick, stiff ventricle raises atrial pressure. {hf}Heart failure, {valve}valve disease, above all mitral, {isch}and coronary disease do the same. {af}Stretch and fibrosis make the substrate. {aneu}An aortic aneurysm puts no load on the atria.",
   svg, steps),
 P("Other companions",
   "Add to them {a}age, {b}obesity and sleep apnoea, {c}thyrotoxicosis and alcohol, {d}and cardiac surgery itself: about a third of patients fibrillate afterwards.",
   [I("a", "Age"), I("b", "Obesity and sleep apnoea"), I("c", "Thyrotoxicosis, alcohol"),
    I("d", "Cardiac surgery", "Postoperative AF in about a third of patients", "hl")]),
 R("Take home. {a}Anything that stretches or scars the atria invites fibrillation. {answer}An aortic aneurysm does not.",
   [("a", "Whatever **stretches or scars** the atria invites AF")],
   "B · **Aortic aneurysm** is not associated with AF"),
])
