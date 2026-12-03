from sb import *

svg = SVG("0 0 900 960", f"""
  <path class="panel" d="M130 130 C230 80 430 80 530 130 C585 300 585 500 545 640 L115 640 C75 500 75 300 130 130 Z"/>
  <path class="neutral" opacity=".6" d="M495 180 C445 140 385 160 375 240 L375 520 C410 575 480 575 510 540 C532 420 528 270 495 180 Z"/>
  <path id="lung" class="sysC" d="M165 180 C215 140 275 160 285 240 L285 520 C250 575 180 575 150 540 C128 420 132 270 165 180 Z"/>
  <path id="heart" class="muscle" d="M300 300 C330 255 420 255 450 320 C490 420 430 540 350 580 C300 550 280 430 300 300 Z"/>
  <path id="cs" class="vein" style="stroke-width:14" d="M318 470 C350 500 400 492 430 455"/>
  <path id="phr" class="ln-sysA" stroke-width="7" fill="none" d="M292 140 C282 260 284 420 300 590"/>
  <path id="cath" class="ln-neutral" style="stroke:#5C6068" stroke-width="6" fill="none" d="M318 96 L318 300 C318 400 318 440 334 476"/>
  <path id="inc" class="ln-accent" stroke-width="12" stroke-linecap="round" d="M92 340 L88 420"/>
  <path id="tools" class="ln-neutral" style="stroke:#5C6068" stroke-width="5" d="M90 372 L300 396 M90 390 L306 440"/>
  <ellipse id="k1" class="sysB" cx="250" cy="790" rx="36" ry="58"/><ellipse id="k2" class="sysB" cx="410" cy="790" rx="36" ry="58"/>
  <g id="l-inc"><text class="s" x="40" y="300">small right</text><text class="s" x="40" y="330">incision</text></g>
  <g id="l-lung"><text class="bad" x="216" y="372" text-anchor="middle">lung</text></g>
  <g id="l-phr"><circle class="dot" cx="288" cy="216" r="6"/><path class="lead" d="M288 216 L610 190"/><text class="bad" x="620" y="184">phrenic</text><text class="bad" x="620" y="222">nerve</text></g>
  <g id="l-cs"><circle class="dot" cx="400" cy="489" r="6"/><path class="lead" d="M400 489 L610 470"/><text class="bad" x="620" y="464">coronary</text><text class="bad" x="620" y="502">sinus</text></g>
  <g id="l-k"><text class="good" x="480" y="780">kidneys:</text><text class="good" x="480" y="820">no extra risk</text></g>
""").replace('<g id="l-inc"><text class="s" x="40" y="300">small right</text><text class="s" x="40" y="330">incision</text></g>', '<text id="l-inc" class="s" x="100" y="700">small right thoracotomy</text>')

save(266, "Minimally invasive mitral surgery", "54.1", [
 Q("The question. Which of the following is not associated with minimally invasive mitral surgery?",
   "Which is **not** associated with **minimally invasive mitral surgery**?"),
 A("The correct answer is {reveal}A. {state}Minimally invasive mitral surgery does not bring a higher incidence of renal complications.",
   ["Higher incidence of renal complications", "Coronary sinus injury", "Phrenic nerve injury", "Reduced cost", "Lung trauma"], 0,
   "A **higher incidence of renal complications** is not associated with minimally invasive mitral surgery."),
 DIV,
 D("Trouble sits near the incision",
   "{i}The valve is reached through a small incision in the right chest. {l}The right lung is collapsed to make room, and can be hurt. {p}The phrenic nerve runs on the pericardium, just where it is opened. {c}A catheter in the coronary sinus, for retrograde cardioplegia, can tear it. {k}The kidneys are no worse off than after sternotomy.",
   svg,
   [drw("#inc", "i", dur=0.6, note="A right mini-thoracotomy; the heart is reached past the lung."), show("#l-inc"), drw("#tools", at=0.5, dur=0.8),
    to("#lung", "l", scaleX=0.62, transformOrigin="0% 50%", dur=1.2, ease="power2.inOut", note="Lung trauma: retraction, one-lung ventilation, re-expansion oedema."), show("#l-lung", at=0.9),
    pulse("#phr", "p", times=2, scale=1.0, note="Phrenic nerve injury: traction or the pericardial incision."), to("#phr", attr={"stroke-width": 12}, stroke="#E8472A", dur=0.5), show("#l-phr", at=0.3),
    drw("#cath", "c", dur=1.0, note="Coronary sinus injury: the retrograde cardioplegia catheter."), to("#cs", at=0.9, stroke="#E8472A", dur=0.5), show("#l-cs", at=0.9),
    pulse("#k1", "k", times=2, scale=1.08, note="Renal complications are not increased."), pulse("#k2", times=2, scale=1.08), show("#l-k", at=0.3)]),
 P("And the bill",
   "{a}Less bleeding and less transfusion. {b}A shorter stay in hospital. {c}So the cost comes down, not up.",
   [I("a", "Less **bleeding** and transfusion", icon="check", tone="good"), I("b", "Shorter **hospital stay**", icon="check", tone="good"), I("c", "**Reduced cost**")]),
 R("Take home. {a}The risks sit near the incision: lung, phrenic nerve, coronary sinus. {answer}Renal complications are not increased.",
   [("a", "Local risks: **lung, phrenic nerve, coronary sinus**")],
   "A · **No higher incidence of renal complications**"),
])
