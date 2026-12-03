from sb import *
from atlas import *
from parts import sector

cx, cy = SAX; R1, R2 = 168, 250
SUB, FULL = sector(cx, cy, R1, R1 + 34, 55, 150), sector(cx, cy, R1, R2, 55, 150)
gd = "".join(f'<circle class="gd" cx="{cx + r * math.cos(math.radians(a)):.0f}" cy="{cy - r * math.sin(math.radians(a)):.0f}" r="9" fill="#E6B94F" stroke="#9A7420" stroke-width="2"/>'
             for a, r in ((70, 184), (88, 190), (104, 182), (120, 188), (136, 184), (80, 178), (128, 178)))
mri = f"""<g id="mri"><rect x="70" y="150" width="760" height="600" rx="26" fill="#17191C"/>
  <path d="M356 250 C250 240 140 330 138 450 C136 570 250 662 356 650 C300 590 274 520 274 450 C274 380 300 310 356 250 Z" fill="#6F747B"/>
  <path d="{ring(cx, cy, R2)}" fill="#0B0C0E" stroke="#3A3D42" stroke-width="2"/><path d="{ring(cx, cy, R1)}" fill="#7C8188"/>
  <path id="lge" d="{SUB}" fill="#F7F5EE"/></g>"""
svg = SVG("50 110 800 800", f"""
  {short_axis(pm=False)}
  <path id="scar" class="neutral" d="{SUB}"/>
  <path id="circ" fill="none" stroke="none" d="{ring(cx, cy, 209)}"/>
  {gd}{mri}
  <text id="t0" class="mono" x="450" y="140" text-anchor="middle">GADOLINIUM ARRIVES</text>
  <text id="t1" class="mono" x="450" y="140" text-anchor="middle">10 MINUTES LATER</text>
  <g id="l-s"><circle class="dot" cx="{cx - 60}" cy="{cy - 176}" r="6"/><path class="lead" d="M{cx - 60} {cy - 176} L250 196"/><text class="s" x="90" y="190">old infarct</text></g>
  <text id="v1" class="good big" x="450" y="820" text-anchor="middle">Under half the wall: will recover</text>
  <text id="v2" class="bad big" x="450" y="820" text-anchor="middle">Full thickness: will not recover</text>
  <text id="v0" class="big" x="450" y="820" text-anchor="middle">Bright is dead</text>
""")

save(281, "Cardiac MRI", "57.1", [
 Q("The question. What is the purpose of delayed enhancement M R I?",
   "What is the purpose of **delayed enhancement MRI**?"),
 A("The correct answer is {reveal}D. {state}It detects myocardial scar and infarction: muscle that is no longer viable.",
   ["Identification of perfusion changes", "Delineation of myocardial edema due to contusion", "Coronary angiography",
    "Detection of myocardial scar and infarction (nonviable myocardium)", "Verification of CT coronary angiography"], 3,
   "Delayed enhancement shows **scar and infarction**: nonviable myocardium."),
 DIV,
 D("Bright is dead",
   "{g}Gadolinium reaches the whole heart with the blood. {w}It leaves healthy muscle within minutes, but lingers in the wide spaces of a scar. {m}Image the heart 10 minutes later: living muscle is dark, and the scar is bright. {t}Its depth predicts recovery. Scar in less than half the wall: the segment will probably recover after revascularisation. {f}Full thickness: it will not.",
   svg,
   [show("#t0", "g", dur=0.3), show("#l-s", dur=0.3), flow("#circ", count=7, dur=2.2, color="#E6B94F", r=9, note="Contrast arrives everywhere with the blood."),
    show(".gd", "w", stagger=0.08, pop=True, note="It washes out of normal muscle and stays in scar."),
    hide("#t0", "m", dur=0.2), hide("#l-s", dur=0.2), show("#mri", dur=0.6, note="Delayed enhancement: scar bright, viable muscle dark."), show("#t1", at=0.2), show("#v0", at=0.6),
    hide("#v0", "t", dur=0.2), show("#v1", note="Transmural extent under 50 percent: viable."),
    hide("#v1", "f", dur=0.2), to("#lge", attr={"d": FULL}, dur=1.0, ease="power2.inOut", note="Transmural scar: no recovery after revascularisation."), show("#v2", at=0.5)],
   hidden=["#mri"]),
 TB("Each question has its own sequence",
    "{a}Perfusion is seen on the first pass of contrast. {b}Oedema, on T 2 weighted images. {c}The coronary arteries, by M R or C T angiography.",
    ["To see", "Use"],
    [ROW(["Scar, viability", "{+Delayed enhancement+}"], None, True), ROW(["Perfusion", "First-pass imaging"], "a"), ROW(["Oedema", "T2-weighted imaging"], "b"), ROW(["Coronary arteries", "MR or CT angiography"], "c")]),
 R("Take home. {a}Ten minutes after gadolinium, bright is dead. {answer}Delayed enhancement detects scar and infarction.",
   [("a", "Ten minutes after gadolinium: **bright is dead**")],
   "D · **Scar and infarction (nonviable myocardium)**"),
])
