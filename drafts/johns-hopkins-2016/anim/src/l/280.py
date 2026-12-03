from sb import *
from atlas import *

V = [("sj", "bileaflet", "St. Jude bileaflet", "several small jets, often four", [(262, 120, 12, -16), (424, 150, 12, -10), (476, 150, 12, 10), (638, 120, 12, 16)]),
     ("mh", "hall", "Medtronic-Hall", "one central jet", [(450, 190, 17, 0)]),
     ("bs", "tilt", "Bjork-Shiley", "two unequal jets", [(264, 190, 18, -12), (640, 100, 12, 10)])]
groups = ""
for i, kind, name, what, jets in V:
    groups += (f'<g id="{i}">{occluder(kind)}' + "".join(plume(x, h, w, "sysC", lean=l).replace('class="', f'class="j-{i} ') for x, h, w, l in jets)
               + f'<text class="big" x="450" y="820" text-anchor="middle">{name}</text><text x="450" y="868" text-anchor="middle">{what}</text></g>')
svg = SVG("40 170 820 780", f"""
  {DEFS}
  <text class="mono" x="450" y="220" text-anchor="middle">MECHANICAL VALVE, CLOSED, IN SECTION</text>
  {valve_frame()}{groups}
  <g id="leak">{occluder("bileaflet")}<path id="lk" class="accent" style="fill-opacity:.85;stroke-width:2.5" d="M150 470 C80 400 130 280 290 270 C450 262 520 380 196 470 Z"/>
    <text class="bad big" x="450" y="820" text-anchor="middle">Regurgitant area 1.5 cm2</text><text x="450" y="868" text-anchor="middle">a true leak, through or around the valve</text></g>
  <text id="l-ok" class="good" x="450" y="920" text-anchor="middle">normal: short, narrow, typical of the design</text>
""")
def one(i, cue, note, prev=None):
    st = [hide("#" + prev, cue, dur=0.25)] if prev else []
    return st + [show("#" + i, None if prev else cue, dur=0.35, note=note), show(f".j-{i}", at=0.35, stagger=0.12, pop=True)]

save(280, "Intraoperative echocardiography", "56.5", [
 Q("The question. Which of the following is not a normal echocardiographic finding on a prosthetic valve?",
   "Which is **not a normal** echocardiographic finding on a **prosthetic valve**?"),
 A("The correct answer is {reveal}A. {state}A regurgitant area of 1.5 square centimetres on an aortic prosthesis is not normal.",
   ["Regurgitant area of 1.5 cm2 on aortic prosthesis", "Regurgitant jet length of 2.0 cm on mitral prosthesis", "Single central jet on Medtronic-Hall valve",
    "Four jets on St. Jude Medical valve", "Unequal jets on Bjork-Shiley valve"], 0,
   "A **regurgitant area of 1.5 cm2** on an aortic prosthesis is a pathological leak."),
 DIV,
 D("Every valve has its signature",
   "{w}A closed mechanical valve is built to leak a little. Thin washing jets rinse the hinges, so that no clot forms. {s}A Saint Jude bileaflet valve shows several small jets, often four. {m}A Medtronic-Hall valve shows one central jet, through the hole in its disc. {b}A Bjork-Shiley valve shows two unequal jets. {l}But a broad jet of 1.5 square centimetres is no signature. It is a leak.",
   svg,
   [show("#l-ok", "w", note="Washing jets: short, narrow, and they prevent thrombus.")]
   + one("sj", "s", "St. Jude: small jets from the pivots and the rim.") + one("mh", "m", "Medtronic-Hall: a single central jet.", "sj") + one("bs", "b", "Bjork-Shiley: a large and a small jet.", "mh")
   + [hide("#bs", "l", dur=0.25), hide("#l-ok", dur=0.25), show("#leak", dur=0.35, note="Large regurgitant area: transvalvular or paravalvular leak. Study it further."), pulse("#lk", at=0.5, times=2, scale=1.05)],
   hidden=["#sj", "#mh", "#bs", "#leak"]),
 P("Normal or not?",
   "{a}Normal jets are short and narrow: about 2 centimetres on a mitral prosthesis is acceptable. {b}Their pattern matches the design of the valve. {c}A large area, or a jet outside the sewing ring, needs further study.",
   [I("a", "Short and narrow: **about 2 cm** is normal", icon="check", tone="good"), I("b", "Pattern **typical of the design**", icon="check", tone="good"),
    I("c", "Large, or **outside the ring**: a leak", icon="alert", tone="bad")]),
 R("Take home. {a}Know the signature of each valve, and distrust a broad jet. {answer}A regurgitant area of 1.5 square centimetres is not normal.",
   [("a", "Thin jets are **built in**; broad jets are **leaks**")],
   "A · **Regurgitant area 1.5 cm2 on an aortic prosthesis**"),
])
