from sb import *

svg = SVG("0 0 900 900", """
  <!-- the patient from the front: their right is on our left -->
  <circle id="head" cx="450" cy="78" r="56" fill="#17181C" stroke="rgba(255,255,255,.22)" stroke-width="3"/>
  <path d="M410 130 C400 160 300 165 250 190 C225 205 222 260 228 330 C234 420 262 470 266 540 C268 590 240 640 240 700 L240 880 L430 880 L445 700 L455 700 L470 880 L660 880 L660 700 C660 640 632 590 634 540 C638 470 666 420 672 330 C678 260 675 205 650 190 C600 165 500 160 490 130 Z" fill="#17181C" stroke="rgba(255,255,255,.22)" stroke-width="3"/>
  <text class="mono" x="262" y="236">R</text>
  <text class="mono" x="622" y="236">L</text>
  <!-- aorta: up from the heart, over the arch, down to the groins -->
  <g fill="none" stroke="#C93A3A" stroke-linecap="round" stroke-linejoin="round">
    <path d="M486 226 C482 190 462 160 455 122" stroke-width="9"/>
    <path d="M452 300 C448 250 470 222 498 226 C528 230 530 270 520 330 C510 420 462 470 455 600" stroke-width="20"/>
    <path d="M455 600 C480 650 540 690 565 760 L572 870" stroke-width="13"/>
    <path d="M455 600 C430 650 370 690 345 760" stroke-width="13"/>
    <path id="fem" d="M345 760 L338 870" stroke-width="13"/>
  </g>
  <path class="muscle" d="M450 296 C470 280 506 280 530 296 C558 316 572 350 562 384 C554 410 532 426 512 430 C480 428 440 406 426 374 C414 344 422 310 450 296 Z"/>
  <path d="M498 290 C512 330 516 384 512 426" fill="none" stroke="#D98272" stroke-width="2.5" opacity=".55"/>
  <!-- the plaque -->
  <g id="plq"><ellipse cx="408" cy="660" rx="15" ry="8" fill="#FFD166" transform="rotate(-42 408 660)"/><ellipse cx="382" cy="694" rx="13" ry="7" fill="#FFD166" transform="rotate(-55 382 694)"/></g>
  <!-- the incision -->
  <path id="inc" d="M286 352 C310 362 340 360 366 346" fill="none" stroke="#FFD166" stroke-width="9" stroke-linecap="round"/>
  <!-- bypass through the groin -->
  <g id="pump"><rect class="panel" x="34" y="596" width="150" height="92" rx="14"/><text x="109" y="636" text-anchor="middle" font-size="28">Bypass</text><text x="109" y="670" text-anchor="middle" font-size="28">pump</text></g>
  <path id="tube" d="M184 642 C240 650 270 700 302 724" fill="none" stroke="#EF4444" stroke-width="7" stroke-linecap="round"/>
  <path id="cann" d="M300 722 L346 757" fill="none" stroke="#D5DCE3" stroke-width="11" stroke-linecap="round"/>
  <!-- where the blood runs -->
  <path id="retro" d="M345 758 C370 690 430 650 455 600 C462 470 510 420 520 330 C530 270 528 230 498 226 C470 222 450 250 452 286" fill="none"/>
  <path id="emb" d="M395 676 C430 650 455 620 455 600 C462 470 510 420 520 330 C530 270 528 230 500 226 C484 222 468 170 455 100" fill="none"/>
  <g id="l-inc"><text x="206" y="322" text-anchor="end" class="hl">Small incision</text><text x="206" y="358" text-anchor="end" class="s">right chest</text><path class="lead hl" d="M214 338 L280 350"/></g>
  <g id="l-up"><text x="694" y="452" class="sky">Flow runs</text><text x="694" y="488" class="sky">up the aorta</text><path class="lead sky" d="M686 462 L506 440"/></g>
  <g id="l-plq"><text x="206" y="508" text-anchor="end" class="hl">Iliac plaque</text><path class="lead hl" d="M214 512 L378 676"/></g>
  <g id="l-stroke"><text x="530" y="66" class="big bad">Stroke</text></g>
  <g id="l-small"><text x="212" y="790" text-anchor="end" class="bad">Under 7 mm:</text><text x="212" y="826" text-anchor="end" class="bad">too small</text><path class="lead bad" d="M220 800 L326 806"/></g>
""")

save(179, "Minimally invasive mitral", "36.4", [
 Q("The question. Which of these is not a contraindication to mitral repair through a right mini-thoracotomy?",
   "Which of the following is **not** a contraindication to mitral repair through a **right mini-thoracotomy**?"),
 A("The correct answer is {reveal}E: obesity. {state}Obesity does not rule out a right mini-thoracotomy.",
   ["Patients with small femoral vessels (<7 mm)", "Moderate-to-severe aortic insufficiency", "Pectus excavatum",
    "Significant iliofemoral arterial atherosclerotic disease", "Obesity"], 4,
   "**Obesity** is not a contraindication to mitral repair through a right mini-thoracotomy."),
 DIV,
 F("The approach", "The approach is {b}a short incision in the fourth intercostal space of the right chest. {h}The heart is reached from its right side.",
   "lib:images/kirklin-5e/fig-29.9.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 29.9",
   [M("ring", "b", x=0.556, y=0.59, r=0.045, label="4th intercostal space", tone="hl", side="top"),
    M("pointer", "h", x=0.60, y=0.70, label="Heart, from its right side", side="bottom")],
   crop={"x": 0.382, "y": 0, "w": 0.345, "h": 1}),
 D("Why the groin matters",
   "{inc}Such a small incision leaves no room for cannulas, {groin}so bypass is run through the femoral vessels, {up}and blood is pumped backwards, up the aorta. {plaque}Iliofemoral plaque {debris}can then be swept up to the brain. {small}And a femoral artery under 7 millimetres cannot take the cannula.",
   svg,
   [drw("#inc", "inc", dur=0.7, note="A small incision: no room for cannulas in the chest."),
    show("#l-inc", at=0.4),
    show("#pump", "groin", note="So bypass is run through the femoral vessels."),
    drw("#tube", dur=0.7, at=0.2), show("#cann", at=0.8),
    flow("#retro", "up", until="debris", count=7, dur=2.2, note="Arterial blood is pumped backwards, up the aorta."),
    show("#l-up"),
    show("#plq", "plaque", pop=True, note="Iliofemoral plaque lies in the path of that flow."), show("#l-plq"),
    flow("#emb", "debris", until="small", count=4, dur=2.4, color="#FFD166", r=7, note="Debris is swept up to the brain."),
    hide("#l-up"),
    show("#l-stroke", at=1.7, pop=True), to("#head", at=1.7, stroke="#F87171", dur=0.4),
    hide("#plq, #l-plq, #l-stroke", "small", dur=0.3),
    to("#head", stroke="rgba(255,255,255,.22)", dur=0.3),
    to("#fem", attr={"stroke-width": 5}, stroke="#F87171", dur=0.8, note="A femoral artery under 7 mm cannot take the cannula."),
    show("#l-small", at=0.3), pulse("#cann", at=0.5)]),
 P("The other two, and the answer",
   "{a}A leaking aortic valve lets root cardioplegia escape into the ventricle, so the heart is poorly arrested. {b}Pectus excavatum pushes the heart to the left, away from the incision. {c}Obesity alone rules nothing out.",
   [I("a", "Aortic insufficiency", "Root cardioplegia leaks into the ventricle: poor arrest and protection", "bad", "cross"),
    I("b", "Pectus excavatum", "The heart is pushed to the left, away from a right-chest incision", "bad", "cross"),
    I("c", "Obesity", "Not a contraindication on its own", "good", "check")]),
 R("Take home. {a}Bypass runs through the groin, so the femoral and iliac arteries must be wide and clean. {b}The aortic valve must be competent. {answer}Obesity is no barrier.",
   [("a", "Bypass through the groin: femoral and iliac arteries must be **wide and clean**"),
    ("b", "A **competent aortic valve** and a normal chest wall")],
   "E · **Obesity** is not a contraindication"),
])
