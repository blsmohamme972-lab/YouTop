from sb import *

H0 = "M450 220 C560 220 600 310 600 410 C600 510 560 600 450 600 C340 600 300 510 300 410 C300 310 340 220 450 220 Z"
H1 = "M450 220 C560 220 600 310 600 410 C600 510 560 600 450 600 C350 600 352 510 352 410 C352 310 350 220 450 220 Z"

svg = SVG("60 60 780 760", f"""
  <path d="M450 84 L104 560 A590 590 0 0 0 796 560 Z" fill="#0B0D10" stroke="rgba(255,255,255,.3)" stroke-width="3"/>
  <rect x="420" y="62" width="60" height="26" rx="8" fill="#B8C2CC"/>
  <path id="beam" d="M450 90 L450 676" stroke="rgba(125,211,252,.55)" stroke-width="5" stroke-linecap="round"/>
  <ellipse id="peri" cx="450" cy="412" rx="160" ry="200" fill="#020304" stroke="#DDE3EA" stroke-width="7"/>
  <path id="heart" d="{H0}" fill="#59606B"/>
  <ellipse id="rvc" cx="382" cy="410" rx="40" ry="105" fill="#14171C"/>
  <ellipse cx="505" cy="415" rx="52" ry="118" fill="#14171C"/>
  <text class="mono" x="382" y="420" text-anchor="middle" style="font-size:22px">RV</text><text class="mono" x="505" y="424" text-anchor="middle" style="font-size:22px">LV</text>
  <path id="needle" d="M130 706 L330 552" fill="none" stroke="#4ADE80" stroke-width="7" stroke-linecap="round"/>
  <g id="l-f"><text class="hl" x="450" y="744" text-anchor="middle">Echo-free space: fluid</text></g>
  <g id="l-t"><text class="bad" x="450" y="744" text-anchor="middle">RV collapses in diastole</text><text class="bad" x="450" y="780" text-anchor="middle">tamponade</text></g>
  <g id="l-n"><text class="good" x="450" y="744" text-anchor="middle">Echo-guided drainage</text></g>
""")

save(233, "Pericardial effusion", "47.3", [
 Q("The question. Which modality is the gold standard for diagnosing pericardial effusion?",
   "Which modality is considered the **gold standard** for diagnosing **pericardial effusions**?"),
 A("The correct answer is {reveal}D: echocardiography. {state}Echocardiography is the first and best test for pericardial fluid.",
   ["Computed tomography", "Magnetic resonance imaging", "Cardiac catheterization", "Echocardiography", "Pulmonary arterial catheterization"], 3,
   "**Echocardiography** is the gold standard for diagnosing a pericardial effusion."),
 DIV,
 D("What the echo shows",
   "{scan}Echo is done at the bedside, in minutes. {fluid}Fluid appears as a black, echo-free space around the heart, so its size and its site are seen at once. {tamp}Echo also shows when the fluid starts to squeeze: the right atrium and right ventricle collapse in diastole. {needle}And it guides the needle that drains it.",
   svg,
   [to("#beam", "scan", rotation=32, svgOrigin="450 90", dur=0.01), to("#beam", rotation=-32, svgOrigin="450 90", dur=1.3, repeat=40, yoyo=True, ease="sine.inOut", at=0.02,
       note="At the bedside, in minutes."),
    to("#peri", "fluid", attr={"rx": 236, "ry": 262}, dur=1.8, note="Fluid is black: an echo-free space around the heart."), show("#l-f", at=0.9),
    hide("#l-f", "tamp", dur=0.3),
    to("#heart", attr={"d": H1}, dur=0.5, repeat=11, yoyo=True, ease="sine.inOut", note="The right heart collapses in diastole: the sign of tamponade."),
    to("#rvc", attr={"rx": 14, "cx": 400}, dur=0.5, repeat=11, yoyo=True, ease="sine.inOut"), show("#l-t", at=0.5),
    hide("#l-t", "needle", dur=0.3), drw("#needle", dur=0.8, note="Echo guides the needle into the largest pocket."),
    to("#peri", attr={"rx": 172, "ry": 210}, dur=2.0, at=0.9), show("#l-n", at=0.6)]),
 F("A real scan", "{eff}On a real scan, the dark fluid surrounds the whole heart, {ht}which sits in the middle of it.",
   "lib:images/feigenbaum-echo-6e/fig-9.9.jpg", "Feigenbaum's Echocardiography, 6th ed., Fig. 9.9",
   [M("ring", "eff", x=0.64, y=0.7, r=0.09, label="Pericardial effusion", tone="hl", side="bottom"),
    M("pointer", "ht", x=0.5, y=0.47, label="The heart, inside the fluid", side="top")],
   crop={"x": 0.1, "y": 0.06, "w": 0.72, "h": 0.86}),
 WN("{a}CT and MRI show loculated fluid and a thick pericardium well, but they are slower. {c}Catheterization only measures pressures.",
   [W("a", 0, "Good for loculated fluid and thickness, but slower"), W("c", 2, "Measures pressures; does not show the fluid")]),
 R("Take home. {a}Echo shows the fluid, its effect on the heart, and the way to drain it. {answer}Echocardiography is the gold standard.",
   [("a", "It shows the fluid, its **effect on the heart**, and the way to drain it")],
   "D · **Echocardiography**"),
])
