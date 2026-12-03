from sb import *

svg = SVG("90 40 780 810", """
  <path d="M440 200 L440 84" fill="none" stroke="#C93A3A" stroke-width="54" stroke-linecap="round"/>
  <path class="muscle" d="M130 450 L790 450 C790 640 620 800 450 838 C300 800 130 640 130 450 Z"/>
  <path class="cavity" d="M164 466 L420 466 C424 600 432 700 440 780 C330 744 174 620 164 466 Z"/>
  <path class="cavity" d="M466 466 L752 466 C748 620 610 752 476 792 C466 700 464 580 466 466 Z"/>
  <path id="emb" d="M560 540 C560 640 500 700 484 620 C470 540 444 400 440 300 L440 70" fill="none"/>
  <rect x="150" y="170" width="278" height="284" rx="60" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <rect x="452" y="170" width="318" height="284" rx="60" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <rect x="428" y="200" width="24" height="262" fill="#6E2A2A"/>
  <rect x="196" y="440" width="200" height="30" fill="#2B0E11"/><rect x="474" y="440" width="178" height="30" fill="#2B0E11"/>
  <path class="leaflet" d="M196 456 C220 480 232 506 238 530" stroke-width="9"/><path class="leaflet" d="M396 456 C372 480 360 506 354 530" stroke-width="9"/>
  <path class="leaflet" d="M470 456 C494 480 508 506 514 536" stroke-width="10"/><path class="leaflet" d="M656 456 C632 480 618 506 612 536" stroke-width="10"/>
  <text class="mono" x="230" y="236" text-anchor="middle">RA</text><text class="mono" x="706" y="236" text-anchor="middle">LA</text>
  <text class="mono" x="290" y="640" text-anchor="middle">RV</text><text class="mono" x="700" y="530" text-anchor="middle">LV</text>
  <path id="fillp" d="M716 250 C726 330 716 400 660 428 C610 448 566 440 562 490 L562 650" fill="none"/>
  <rect id="hole" x="426" y="306" width="28" height="88" fill="#120708"/>
  <rect id="patch" x="425" y="302" width="30" height="96" rx="6" fill="#4ADE80"/>
  <g id="tr"><g id="tw"><g id="tp">
    <path d="M452 340 L492 338 C520 292 636 290 662 342 C680 388 640 414 592 408 C544 404 512 380 492 362 L452 360 Z" fill="#C9B458" stroke="#F1E3A0" stroke-width="4" stroke-linejoin="round"/>
    <path d="M540 322 C560 340 560 370 540 388 M600 316 C622 340 620 372 598 394" fill="none" stroke="#9C8A3C" stroke-width="3" stroke-linecap="round"/>
  </g></g></g>
  <ellipse id="ring" cx="452" cy="350" rx="32" ry="50" fill="none" stroke="#4ADE80" stroke-width="6" stroke-dasharray="12 8"/>
  <g id="l-st"><text class="hl" x="290" y="330" text-anchor="middle">Stalk on</text><text class="hl" x="290" y="366" text-anchor="middle">the septum</text><path class="lead hl" d="M384 344 L446 350"/></g>
  <g id="l-bl"><text class="bad" x="590" y="620" text-anchor="middle">Mitral valve</text><text class="bad" x="590" y="656" text-anchor="middle">blocked</text></g>
  <g id="l-em"><text class="bad" x="484" y="96">Emboli to the brain</text></g>
  <g id="l-pa"><text class="good" x="290" y="330" text-anchor="middle">Base excised,</text><text class="good" x="290" y="366" text-anchor="middle">septum patched</text></g>
""")
ORG = "452 350"

save(238, "Cardiac tumours", "48.3", [
 Q("The question. A 42-year-old woman has worsening dyspnoea. Echo shows a pedunculated left atrial mass, on a short stalk from the interatrial septum. What is the most appropriate management?",
   "A **pedunculated left atrial mass** with a short stalk arising from the **interatrial septum**.",
   ask="What is the most appropriate management?",
   facts=["42-year-old woman", "Worsening exertional dyspnea", "Normal EKG and chest x-ray"]),
 A("The correct answer is {reveal}A: proceed to surgery for excision of the tumour. {state}This is a myxoma, and it comes out without delay.",
   ["Proceed to surgery for excision of the tumor", "Obtain EKG-gated CT scan to further evaluate the anatomy of the tumor",
    "Obtain cardiac MRI to assess involvement of the interatrial septum and right atrium",
    "Beta-blocker and oral anticoagulation, with repeat echocardiogram in 6 months",
    "Angiogram of the left atrium and ventricle to size the mass and relate it to fossa ovalis"], 0,
   "A left atrial myxoma is **excised promptly**: no more imaging, no waiting."),
 DIV,
 D("Why it cannot wait",
   "{mass}A myxoma hangs on a stalk from the atrial septum, at the fossa ovalis. {plug}In diastole it can drop into the mitral valve and block it: syncope, even sudden death. {emb}Pieces break off and embolise, often to the brain. {cut}So it is excised whole, together with the patch of septum it grows from.",
   svg,
   [to("#tw", "mass", rotation=9, svgOrigin=ORG, dur=0.55, repeat=60, yoyo=True, ease="sine.inOut", note="A myxoma: on a stalk from the atrial septum, at the fossa ovalis."),
    show("#l-st"), flow("#fillp", until="plug", count=4, dur=1.5),
    to("#tp", "plug", rotation=42, svgOrigin=ORG, dur=0.8, ease="power2.in", note="In diastole it drops into the mitral valve: obstruction, syncope, sudden death."),
    hide("#l-st", dur=0.3), show("#l-bl", at=0.7),
    flow("#emb", "emb", until="cut", count=3, dur=2.6, color="#F1E3A0", r=9, note="Pieces break off: stroke and peripheral emboli."), show("#l-em", at=1.6),
    to("#tp", "cut", rotation=0, svgOrigin=ORG, dur=0.7, note="Excised whole, with the patch of septum it grows from."), hide("#l-bl, #l-em", dur=0.3),
    show("#ring", at=0.6),
    to("#tr", x=150, y=-240, opacity=0, dur=1.2, ease="power2.in", at=1.6), show("#hole", dur=0.2, at=1.7), hide("#ring", dur=0.3, at=2.4),
    show("#patch", at=2.8, pop=True), show("#l-pa", at=2.8), flow("#fillp", count=4, dur=1.5, at=3.0)],
   hidden=["#hole", "#patch", "#ring"]),
 F("On echo", "{a}On echo, in diastole the tumour sits in the mitral valve; {b}in systole it is back in the atrium.",
   "lib:images/kirklin-5e/fig-17.2.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 17.2",
   [M("ring", "a", x=0.335, y=0.19, r=0.065, label="Diastole: in the mitral valve", tone="bad", side="bottom"),
    M("ring", "b", x=0.72, y=0.215, r=0.065, label="Systole: back in the atrium", tone="hl", side="bottom")],
   crop={"x": 0.11, "y": 0.0, "w": 0.78, "h": 0.43}),
 WN("{b}Echo has already made the diagnosis: {c}more imaging only delays the operation. {d}And waiting six months leaves the danger in place.",
   [W("b", 1, "Echo has already made the diagnosis"), W("c", 2, "More imaging only delays the operation"),
    W("d", 3, "Waiting leaves the risk of embolism and sudden death")]),
 R("Take home. {a}A mass on a stalk from the atrial septum is a myxoma. {answer}Proceed to surgery, and excise it whole.",
   [("a", "A mass on a stalk from the atrial septum is a **myxoma**")],
   "A · Proceed to **surgery** for excision of the tumour"),
])
