from sb import *

T0 = "M366 606 C366 556 420 546 470 564 C520 582 540 622 536 670 C532 720 480 750 440 740 C392 728 366 664 366 606 Z"
T1 = "M504 624 C504 604 514 598 524 606 C534 618 540 642 536 670 C534 690 524 700 514 694 C506 686 504 652 504 624 Z"
svg = SVG("60 220 800 640", f"""
  <path d="M468 506 C430 420 480 360 560 360 C650 360 690 430 600 506 Z" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <text class="mono" x="556" y="430" text-anchor="middle">LA</text>
  <path class="muscle" d="M296 500 L640 500 C652 650 566 790 456 830 C366 790 280 660 296 500 Z"/>
  <path class="cavity" d="M352 512 L596 512 C600 630 548 720 462 766 C400 730 348 640 352 512 Z"/>
  <rect x="474" y="492" width="110" height="26" fill="#2B0E11"/>
  <path class="leaflet" d="M476 510 C494 524 510 536 526 546" stroke-width="10"/><path class="leaflet" d="M588 510 C568 524 548 536 534 546" stroke-width="10"/>
  <g stroke-linecap="round"><path d="M548 690 L530 610" stroke="#D98272" stroke-width="40"/><path d="M548 690 L530 610" stroke="#9B3D3A" stroke-width="32"/></g>
  <line class="chord" x1="528" y1="596" x2="526" y2="548"/><line class="chord" x1="528" y1="596" x2="536" y2="548"/>
  <path id="tum" d="{T0}" fill="#F1E7CF" stroke="#FFFFFF" stroke-width="3"/>
  <g id="calc" fill="#FFFFFF"><circle cx="420" cy="612" r="7"/><circle cx="462" cy="650" r="7"/><circle cx="412" cy="680" r="7"/><circle cx="480" cy="702" r="7"/></g>
  <path id="cut" d="M496 560 C484 620 488 690 510 746" fill="none" stroke="#4ADE80" stroke-width="7" stroke-linecap="round" stroke-dasharray="14 9"/>
  <path id="fill" d="M530 450 C520 520 440 560 430 700" fill="none"/>
  <g id="l-t"><text class="hl" x="280" y="560" text-anchor="end">Fibroma:</text><text class="s" x="280" y="594" text-anchor="end">firm, white,</text><text class="s" x="280" y="624" text-anchor="end">calcified</text><path class="lead hl" d="M288 570 L372 606"/></g>
  <g id="l-p"><text class="bad" x="690" y="640">Woven into</text><text class="bad" x="690" y="676">the papillary</text><text class="bad" x="690" y="712">muscle</text><path class="lead bad" d="M684 650 L556 652"/></g>
  <g id="l-r"><text class="good" x="280" y="560" text-anchor="end">Bulk removed:</text><text class="good" x="280" y="596" text-anchor="end">cavity restored</text></g>
  <g id="l-k"><text class="good" x="690" y="640">Rim left,</text><text class="good" x="690" y="676">valve intact</text></g>
""")

save(237, "Cardiac tumours", "48.2", [
 Q("The question. A 10-year-old boy with syncope has a calcified left ventricular mass that involves the papillary muscles. What is the best management?",
   "A **left ventricular mass** that seems to involve the **papillary muscles**.",
   ask="What is the best management of this mass?",
   facts=["10-year-old boy", "Syncope", "Exertional dyspnea", "Calcifications on chest x-ray"]),
 A("The correct answer is {reveal}D: partial resection of the mass. {state}Remove what can be removed safely, and leave the rest.",
   ["Medical therapy with beta-blockers and/or calcium channel blockers", "Attempt a complete resection of the mass with autotransplantation",
    "Cardiac transplantation", "Partial resection of the mass", "Medical therapy with oral anticoagulation"], 3,
   "A fibroma entangled with the papillary muscles is treated by **partial resection**."),
 DIV,
 D("Debulking a fibroma",
   "{fib}A calcified mass in a child's ventricle is a fibroma: firm, white, and unlike a rhabdomyoma it never regresses. {harm}It fills the cavity, and causes ventricular arrhythmias: hence the syncope. {pap}Here it is woven into a papillary muscle, so taking it all would destroy the mitral valve. {part}The surgeon removes the bulk, and leaves the rim on the muscle.",
   svg,
   [show("#l-t", "fib", note="Calcified, in a child's ventricle: a fibroma. It never regresses."), show("#calc circle", pop=True, stagger=0.12),
    pulse("#tum", "harm", times=2, scale=1.04, note="It fills the cavity and triggers ventricular arrhythmias: syncope."),
    show("#l-p", "pap", note="It is woven into a papillary muscle: complete removal would cost the mitral valve."),
    drw("#cut", "part", dur=1.0, note="Partial resection: the bulk is removed, the rim on the muscle is left."),
    to("#tum", attr={"d": T1}, dur=1.6, at=1.0), hide("#calc, #cut, #l-t, #l-p", dur=0.5, at=1.0),
    show("#l-r, #l-k", at=2.2), flow("#fill", count=4, dur=1.4, at=2.4)]),
 F("What a fibroma looks like", "{w}This is a fibroma, cut open: a firm white mass, inside the muscle itself.",
   "lib:images/cardiac-surgery-complete-guide/fig-74.5.jpg", "Cardiac Surgery: A Complete Guide, Fig. 74.5",
   [M("ring", "w", x=0.3, y=0.15, r=0.13, label="Firm white tumour", tone="hl", side="bottom")],
   crop={"x": 0, "y": 0, "w": 0.51, "h": 0.3}),
 WN("{a}Drugs do not shrink a fibroma, {e}and anticoagulation does not treat it. {b}Autotransplantation {c}and transplantation are last resorts.",
   [W("a", 0, "Drugs do not shrink a fibroma"), W("e", 4, "Anticoagulation does not treat it"),
    W("b", 1, "A last resort"), W("c", 2, "Only when nothing else is possible")]),
 R("Take home. {a}A fibroma does not regress, and partial removal is enough to relieve it. {answer}Partial resection of the mass.",
   [("a", "A fibroma **never regresses**; debulking is enough")],
   "D · **Partial resection** of the mass"),
])
