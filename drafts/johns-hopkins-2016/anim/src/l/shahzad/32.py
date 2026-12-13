from sb import *
from atlas import *
from parts import axes

AP = "M120 700 L300 700 C306 700 314 300 324 250 C334 236 346 290 380 310 C460 322 560 332 620 410 C660 500 690 700 760 700 L940 700"
AP_B = "M120 700 L300 700 C328 700 350 380 372 346 C380 336 390 356 412 364 C480 374 570 384 630 450 C670 540 700 700 770 700 L940 700"
NODE = "M120 700 C200 690 260 660 300 640 C340 560 370 420 400 400 C450 410 520 520 560 640 C600 700 640 700 700 690 L940 690"
num = lambda i, x, y, t: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="24" fill="#25282D"/><text x="{x}" y="{y + 10}" text-anchor="middle" style="font-size:30px;font-weight:700;fill:#FBF9F4">{t}</text></g>'
svg = SVG("40 140 960 780", DEFS + axes(110, 760, 960, 180, "time", "membrane potential") + f"""
  <path id="ap" d="{AP}" fill="none" stroke="#25282D" stroke-width="7" stroke-linejoin="round"/>
  <path id="node" d="{NODE}" fill="none" stroke="#8E5C80" stroke-width="6" stroke-dasharray="14 10"/>
  <path id="up" d="M300 700 C306 700 314 300 324 250" fill="none" stroke="#C0392B" stroke-width="13" stroke-linecap="round"/>
  {num("n0", 360, 560, "0")}{num("n1", 362, 232, "1")}{num("n2", 500, 280, "2")}{num("n3", 690, 520, "3")}{num("n4", 200, 660, "4")}
  <g id="na">{''.join(f'<text x="{x}" y="{y}" style="font-size:30px;font-weight:700;fill:#C0392B">Na⁺</text>' for x, y in ((180, 420), (200, 520), (170, 610)))}<path d="M250 420 L292 440 M268 520 L300 520 M240 600 L296 590" stroke="#C0392B" stroke-width="5"/></g>
  <g id="blk"><circle cx="240" cy="515" r="70" fill="none" stroke="#25282D" stroke-width="7"/><path d="M190 465 L290 565" stroke="#25282D" stroke-width="7"/></g>
  {lab("l-0", 560, 190, ["Phase 0: fast sodium", "entry, the upstroke"], cls="hl", lh=34)}
  {lab("l-b", 560, 190, ["Class I blocks the", "sodium channels: a", "slower, lower upstroke"], cls="bad", lh=34)}
  {lab("l-n", 560, 190, ["nodal cells: phase 0", "is calcium, not sodium"], cls="", lh=34)}
""")

save(32, "Antiarrhythmic drugs", "32", [
 Q("The question. Which phase of the cardiac action potential is affected by class one antiarrhythmic drugs?",
   "Which phase of the cardiac action potential do **class I** drugs affect?"),
 A("The correct answer is {reveal}A. {state}Phase zero.",
   ["Phase 0", "Phase 1", "Phase 2", "Phase 3", "Phase 4"], 0,
   "Class I acts on **phase 0**, the upstroke."),
 DIV,
 D("The upstroke",
   "{p}This is the action potential of a ventricular cell, in five phases: zero to four. {z}Phase zero is the rapid upstroke, when fast sodium channels open and sodium rushes in. {b}Class one drugs block those channels. The upstroke becomes slower, and its height falls. {n}In the sinus and A V nodes, phase zero is carried by calcium, so these drugs have no direct effect there.",
   svg,
   [drw("#ap", "p", dur=2.4, ease="none", note="Fast-response action potential: atrial and ventricular muscle, Purkinje fibres."), show("#n0, #n1, #n2, #n3, #n4", at=1.6, stagger=0.25, pop=True),
    show("#up", "z", dur=0.5, note="Phase 0: rapid depolarisation through fast sodium channels."), show("#na", at=0.4), show("#l-0", at=0.4), pulse("#n0", at=0.6, times=2, scale=1.3),
    show("#blk", "b", pop=True, note="Sodium-channel block: lower slope and amplitude of phase 0."), hide("#up", at=0.4, dur=0.3), to("#ap", at=0.6, attr={"d": AP_B}, dur=1.6, ease="power2.inOut"),
    hide("#n1, #n2, #n3", at=0.4, dur=0.3), hide("#l-0", dur=0.2), show("#l-b", at=0.4),
    show("#node", "n", dur=1.0, note="Nodal tissue: phase 0 is a calcium current."), hide("#l-b", dur=0.2), show("#l-n", at=0.6)],
   hidden=["#ap", "#node", "#up", "#n0", "#n1", "#n2", "#n3", "#n4", "#na", "#blk", "#l-0", "#l-b", "#l-n"]),
 P("The five phases",
   "{a}Zero, the sodium upstroke. {b}One, early repolarisation. {c}Two, the plateau. {d}Three, repolarisation. {e}Four, rest.",
   [I("a", "**0** · sodium upstroke: **class I**", tone="good"), I("b", "**1** · early repolarisation"), I("c", "**2** · plateau"), I("d", "**3** · repolarisation"), I("e", "**4** · rest")]),
 R("Take home. {a}Block sodium, and the upstroke slows. {answer}Class one drugs affect phase zero.",
   [("a", "Class I: **sodium**, **phase 0**")],
   "A · **Phase 0**"),
])
