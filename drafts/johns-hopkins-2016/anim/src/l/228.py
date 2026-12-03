from sb import *

AML0, AML1 = "M474 510 C492 524 512 538 528 548", "M474 510 C470 540 458 566 446 586"
svg = SVG("60 200 800 650", """
  <!-- aorta -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M420 506 L420 350 C420 270 490 240 570 248 C610 252 642 264 662 284" stroke="#C93A3A" stroke-width="64"/>
    <path d="M420 506 L420 350 C420 270 490 240 570 248 C610 252 642 264 662 284" stroke="#5E1418" stroke-width="50"/>
  </g>
  <text class="mono" x="372" y="330" text-anchor="end">AORTA</text>
  <!-- left atrium -->
  <path d="M468 506 C430 420 480 360 560 360 C650 360 690 430 600 506 Z" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <text class="mono" x="556" y="420" text-anchor="middle">LA</text>
  <!-- left ventricle: thick walls, small cavity -->
  <path class="muscle" d="M296 500 L624 500 C636 650 562 786 455 826 C366 786 280 660 296 500 Z"/>
  <path class="cavity" d="M392 512 L566 512 C572 620 530 706 462 746 C420 716 388 640 392 512 Z"/>
  <rect x="396" y="492" width="48" height="26" fill="#5E1418"/>
  <rect x="478" y="492" width="106" height="26" fill="#2B0E11"/>
  <path id="bulge" d="M390 512 C436 524 446 596 414 650 C398 608 390 560 390 512 Z" fill="#B24A44" stroke="#D98272" stroke-width="3"/>
  <text class="mono" x="476" y="690" text-anchor="middle">LV</text>
  <!-- mitral leaflets -->
  <path id="aml" class="leaflet" d="M474 510 C492 524 512 538 528 548" stroke-width="11"/>
  <path class="leaflet" d="M588 510 C568 524 548 538 532 548" stroke-width="11"/>
  <path id="eject" d="M474 716 C458 650 450 596 444 548 C436 500 420 450 420 290" fill="none"/>
  <path id="mr" d="M476 680 C492 624 500 590 506 566 C522 500 588 440 622 404" fill="none"/>
  <g id="l-sept"><text class="hl" x="282" y="580" text-anchor="end">Thick</text><text class="hl" x="282" y="616" text-anchor="end">septum</text><path class="lead hl" d="M290 590 L404 580"/></g>
  <g id="l-sam"><text class="big bad" x="664" y="600">SAM</text><text class="s" x="664" y="636">leaflet pulled</text><text class="s" x="664" y="668">to the septum</text><path class="lead bad" d="M656 590 L470 566"/></g>
  <g id="l-obs"><text class="bad" x="282" y="700" text-anchor="end">Outflow</text><text class="bad" x="282" y="736" text-anchor="end">obstructed</text></g>
  <g id="l-mr"><text class="bad" x="700" y="420">Posterior</text><text class="bad" x="700" y="456">MR jet</text></g>
""")

save(228, "Hypertrophic cardiomyopathy", "46.3", [
 Q("The question. Hypertrophic cardiomyopathy results in what?",
   "**HCM** results in:"),
 A("The correct answer is {reveal}B: left ventricular outflow tract obstruction. {state}The thick septum and the mitral valve together obstruct the outflow.",
   ["Systolic dysfunction", "LVOTO", "Functional mitral stenosis", "Asymmetric left ventricular free wall thickening", "Central mitral insufficiency due to SAM"], 1,
   "HCM causes **left ventricular outflow tract obstruction**."),
 DIV,
 D("How the outflow is obstructed",
   "{sept}The thick septum bulges into the outflow tract. {jet}Blood must rush through the narrowed channel, {sam}and that fast jet drags the anterior mitral leaflet against the septum: systolic anterior motion. The outflow is obstructed. {mr}And as the leaflet is pulled away from its partner, the mitral valve leaks, with a jet directed posteriorly.",
   svg,
   [pulse("#bulge", "sept", times=2, scale=1.12, note="The thick septum bulges into the outflow tract."), show("#l-sept"),
    flow("#eject", "jet", until="sam", count=6, dur=1.0, note="Blood rushes through the narrowed channel."),
    to("#aml", "sam", attr={"d": AML1}, dur=0.9, ease="power2.in", note="SAM: the fast jet drags the anterior mitral leaflet onto the septum."),
    show("#l-sam", at=0.5), flow("#eject", count=2, dur=2.6, r=6, at=0.6), show("#l-obs", at=2.4), hide("#l-sept", dur=0.3, at=2.2),
    flow("#mr", "mr", count=5, dur=1.2, note="The leaflets part: mitral regurgitation, directed posteriorly."), show("#l-mr", at=0.4)]),
 P("A dynamic obstruction",
   "The obstruction is dynamic. It worsens with {a}dehydration, {b}inotropes and vasodilators, {c}and the Valsalva manoeuvre.",
   [I("a", "Dehydration", "A smaller ventricle brings septum and leaflet together", "bad", "alert"),
    I("b", "Inotropes, vasodilators", "A harder, faster ejection", "bad", "alert"),
    I("c", "Valsalva manoeuvre", "Less filling: the murmur grows louder", "bad", "alert")]),
 WN("{a}Systolic function is preserved: the problem is diastolic. {d}The hypertrophy is in the septum, not the free wall. {e}And the jet of SAM is posterior, not central.",
   [W("a", 0, "Systolic function is preserved or vigorous"), W("d", 3, "Asymmetric in the septum, not the free wall"),
    W("e", 4, "The MR jet of SAM is posterior, not central")]),
 R("Take home. {a}Septum, fast jet, systolic anterior motion: {answer}hypertrophic cardiomyopathy obstructs the left ventricular outflow tract.",
   [("a", "Thick septum, fast jet, **SAM**")],
   "B · **LVOT obstruction**"),
])
