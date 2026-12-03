from sb import *
from math import cos, sin, radians

def wavelet(i, cx, cy, r):
    # three quarters of a circle with an arrow head, to be spun about (cx, cy)
    x1, y1 = cx + r, cy
    x2, y2 = cx, cy - r
    return (f'<g id="w{i}" class="wv"><path d="M{x1} {y1} A{r} {r} 0 1 1 {x2} {y2}" fill="none" stroke="#7DD3FC" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M{x2} {y2} l-4 -15 l19 13 Z" fill="#7DD3FC"/></g>')
WV = [(1, 290, 300, 46), (2, 450, 250, 40), (3, 610, 310, 48), (4, 400, 390, 36), (5, 540, 400, 34)]
spark = "M380 118 l9 22 l24 2 l-18 15 l6 24 l-21 -13 l-21 13 l6 -24 l-18 -15 l24 -2 Z"

atria = SVG("40 50 820 730", f"""
  <g fill="none" stroke="#5B8DEF" stroke-width="24" stroke-linecap="round"><path d="M300 150 L270 74"/><path d="M380 128 L370 60"/><path d="M520 128 L530 60"/><path d="M600 150 L630 74"/></g>
  <ellipse cx="450" cy="310" rx="310" ry="190" fill="#3A1820" stroke="#B8707A" stroke-width="7"/>
  <text class="mono" x="450" y="196" text-anchor="middle">ATRIA</text>
  <path class="muscle" d="M236 512 L664 512 C652 660 548 752 450 762 C352 752 248 660 236 512 Z"/>
  <text class="mono" x="450" y="700" text-anchor="middle" style="fill:rgba(255,255,255,.85)">VENTRICLES</text>
  <path id="his" d="M450 506 L450 560 M450 560 L390 640 M450 560 L510 640" fill="none" stroke="#FFD166" stroke-width="5" stroke-linecap="round"/>
  <path id="d1" d="M450 506 L450 560 L390 640" fill="none"/><path id="d2" d="M450 506 L450 560 L510 640" fill="none"/>
  <circle id="avn" cx="450" cy="500" r="17" fill="#FFD166" stroke="#0C0B0A" stroke-width="3"/>
  <path id="spark" d="{spark}" fill="#FFD166"/>
  {"".join(wavelet(*w) for w in WV)}
  <g id="l-trig"><text class="hl" x="230" y="110" text-anchor="end">Trigger</text><path class="lead hl" d="M238 104 L352 140"/></g>
  <g id="l-sub"><text class="sky" x="450" y="470" text-anchor="middle" style="font-size:28px">re-entrant waves</text></g>
  <g id="l-av"><text x="700" y="540">AV node:</text><text x="700" y="576" class="s">only a relay</text><path class="lead" d="M694 530 L472 502"/></g>
""")

C = 691
ring = SVG("40 90 820 560", f"""
  <text x="450" y="132" text-anchor="middle" class="hl">Wavelength</text>
  <text x="450" y="170" text-anchor="middle" class="s">conduction velocity × refractory period</text>
  <circle cx="240" cy="370" r="110" fill="none" stroke="#3B4350" stroke-width="30"/>
  <circle cx="660" cy="370" r="110" fill="none" stroke="#3B4350" stroke-width="30"/>
  <circle id="long" cx="240" cy="370" r="110" fill="none" stroke="#F87171" stroke-width="30" stroke-dasharray="610 {C - 610}" transform="rotate(-90 240 370)"/>
  <circle id="short" cx="660" cy="370" r="110" fill="none" stroke="#F87171" stroke-width="30" stroke-dasharray="210 {C - 210}" transform="rotate(-90 660 370)"/>
  <g id="x"><circle cx="240" cy="370" r="40" fill="#F87171"/><path d="M224 354 L256 386 M256 354 L224 386" stroke="#0C0B0A" stroke-width="8" stroke-linecap="round"/></g>
  <g id="t-l"><text x="240" y="548" text-anchor="middle">Long wave</text><text x="240" y="584" text-anchor="middle" class="s">meets its own tail</text></g>
  <g id="t-s"><text x="660" y="548" text-anchor="middle" class="bad">Short wave</text><text x="660" y="584" text-anchor="middle" class="s">keeps circling</text></g>
  <g id="t-b"><text x="450" y="640" text-anchor="middle" class="bad">A large atrium holds many</text></g>
""")

d1 = [show("#spark", "trig", pop=True, note="A trigger: a premature beat, often from a pulmonary vein."), pulse("#spark", times=3, scale=1.3, at=0.3), show("#l-trig", at=0.2),
      show(".wv", "sub", stagger=0.15, note="The substrate: many small waves that circle and re-enter.")]
d1 += [to(f"#w{i}", rotation=(360 if i % 2 else -360), svgOrigin=f"{cx} {cy}", dur=1.1 + 0.15 * i, repeat=20, ease="none") for i, cx, cy, r in WV]
d1 += [show("#l-sub", at=0.6),
       pulse("#avn", "av", times=2, scale=1.5, note="The AV node takes no part: it only relays some impulses to the ventricles."), show("#l-av"),
       flow("#d1", count=1, dur=0.7, color="#FFD166", r=7, at=0.5), flow("#d2", count=1, dur=0.7, color="#FFD166", r=7, at=0.5),
       flow("#d1", count=1, dur=0.9, color="#FFD166", r=7, at=1.3), flow("#d2", count=1, dur=0.9, color="#FFD166", r=7, at=1.3)]

save(211, "Atrial fibrillation", "43.1", [
 Q("The question. Which of these is not a component of atrial fibrillation?",
   "Which is **not** a component of **atrial fibrillation**?"),
 A("The correct answer is {reveal}B: disordered AV nodal tissue. {state}Atrial fibrillation is made in the atria; the AV node only relays it.",
   ["A trigger", "Disordered AV nodal tissue", "Effective refractory period", "Conduction velocity", "Atrial anatomy"], 1,
   "AF needs a **trigger** and an **atrial substrate**. The AV node is not part of it."),
 DIV,
 D("A trigger and a substrate",
   "{trig}Atrial fibrillation starts with a trigger: a premature beat, often from a pulmonary vein. {sub}It is kept going by the atrial substrate, where many small waves circle and re-enter. {av}The AV node takes no part: it only passes some of these impulses on to the ventricles.",
   atria, d1),
 D("Why the waves keep going",
   "{wl}A wave's length is conduction velocity times refractory period. {lng}A long wave runs into its own refractory tail, and dies. {shrt}Slow conduction or a short refractory period makes it short enough to keep circling, {big}and a large atrium has room for many such waves.",
   ring,
   [pulse("#long, #short", "wl", times=1, scale=1.04, note="Wavelength = conduction velocity × refractory period."),
    to("#long", "lng", rotation=30, svgOrigin="240 370", dur=1.2, ease="power1.out", note="A long wave runs into its own refractory tail and dies."),
    show("#x", pop=True, at=1.1), to("#long", opacity=0.3, dur=0.6, at=1.2), show("#t-l", at=0.4),
    to("#short", "shrt", rotation=270 + 360 * 8, svgOrigin="660 370", dur=11, ease="none", note="Slow conduction or a short refractory period: a short wave that keeps circling."),
    show("#t-s", at=0.4),
    show("#t-b", "big", pop=True, note="A large atrium has room for many such circuits.")]),
 R("Take home. {a}A trigger starts it; {b}refractory period, conduction velocity and atrial size sustain it. {answer}The AV node is not a component of atrial fibrillation.",
   [("a", "A **trigger** starts it"), ("b", "Refractory period, conduction velocity and atrial size **sustain** it")],
   "B · **Disordered AV nodal tissue** is not a component"),
])
