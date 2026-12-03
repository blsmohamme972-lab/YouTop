from sb import *

svg = SVG("150 20 760 800", """
  <!-- brain -->
  <path d="M470 186 L478 226 L502 226 L506 186 Z" fill="#B98880"/>
  <path id="brain" d="M330 120 C330 60 400 34 460 38 C530 42 580 80 578 130 C576 168 540 190 500 190 L470 190 C440 196 400 194 372 180 C345 168 330 150 330 120 Z" fill="#C99A92" stroke="#E9C3BC" stroke-width="4"/>
  <path id="infarct" d="M436 60 C476 48 528 70 546 112 C526 146 474 154 444 132 C428 112 424 82 436 60 Z" fill="#3F4652"/>
  <g fill="none" stroke="#A8756E" stroke-width="3" stroke-linecap="round"><path d="M360 100 C390 90 400 120 430 110"/><path d="M380 150 C410 140 430 165 462 150"/><path d="M470 70 C490 90 480 110 510 118"/><path d="M500 150 C520 140 540 150 556 136"/><path d="M400 62 C410 80 440 76 452 92"/></g>
  <!-- aorta and carotid -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M520 262 C524 232 504 214 490 196" stroke="#C93A3A" stroke-width="18"/>
    <path d="M410 506 L410 350 C410 270 480 240 560 248 C650 256 704 290 716 344" stroke="#C93A3A" stroke-width="46"/>
    <path d="M410 506 L410 350 C410 270 480 240 560 248 C650 256 704 290 716 344" stroke="#5E1418" stroke-width="32"/>
    <path d="M520 262 C524 232 504 214 490 196" stroke="#5E1418" stroke-width="8"/>
  </g>
  <text class="mono" x="352" y="400" text-anchor="end">AORTA</text>
  <text class="s" x="742" y="372" style="font-size:24px">to the body</text>
  <!-- left atrium, left ventricle -->
  <path d="M468 506 C440 440 480 392 548 392 C616 392 650 440 590 506 Z" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <path class="muscle" d="M345 500 L600 500 C612 640 545 765 455 805 C385 770 325 650 345 500 Z"/>
  <path class="cavity" d="M378 512 L566 512 C574 630 525 725 455 765 C400 735 362 640 378 512 Z"/>
  <rect x="394" y="494" width="32" height="24" fill="#5E1418"/>
  <rect x="474" y="494" width="108" height="24" fill="#2B0E11"/>
  <text class="mono" x="548" y="452" text-anchor="middle">LA</text>
  <text class="mono" x="455" y="676" text-anchor="middle">LV</text>
  <path class="leaflet" d="M470 510 C490 524 510 538 526 548" stroke-width="11"/>
  <path class="leaflet" d="M588 510 C568 524 548 538 532 548" stroke-width="11"/>
  <g id="veg"><path d="M512 546 C496 520 512 496 532 498 C554 500 562 524 546 546 Z" fill="#D9C7A0" stroke="#F3E9D2" stroke-width="3"/><circle cx="522" cy="520" r="5" fill="#4ADE80"/><circle cx="538" cy="526" r="5" fill="#4ADE80"/><circle cx="530" cy="510" r="5" fill="#4ADE80"/></g>
  <path id="route" d="M530 520 C528 600 470 660 430 600 C410 560 410 480 410 350 C410 270 480 240 520 246 C524 228 504 210 488 192 C470 160 470 130 484 104" fill="none"/>
  <path id="down" d="M410 500 L410 350 C410 270 480 240 560 248 C650 256 704 290 716 344" fill="none"/>
  <circle id="frag" r="10" fill="#F3E9D2" stroke="#FFFFFF" stroke-width="3"/>
  <g id="l-veg"><text class="hl" x="672" y="548">Mitral</text><text class="hl" x="672" y="584">vegetation</text><path class="lead hl" d="M664 552 L556 528"/></g>
  <g id="l-big"><text class="bad" x="672" y="640">Over 10 mm,</text><text class="bad" x="672" y="676">mobile</text></g>
  <g id="l-stroke"><text class="big bad" x="612" y="120">Stroke</text></g>
""")

save(189, "Infective endocarditis", "38.4", [
 Q("The question. Which statement about the complications of endocarditis is correct?",
   "Which of the following is **correct** regarding **complications** of endocarditis?"),
 A("The correct answer is {reveal}D: stroke is most common from a mitral valve vegetation. {state}Mitral vegetations cause the most strokes.",
   ["The minority of patients actually develop complications", "The most common cause of congestive heart failure is coronary artery embolization",
    "Embolism is more common in the elderly", "Stroke is most common from a mitral valve vegetation", "Rupture of a pseudoaneurysm is unlikely"], 3,
   "In endocarditis, stroke comes most often from a vegetation on the **mitral valve**."),
 DIV,
 D("From the valve to the brain",
   "{veg}A vegetation on the mitral valve swings with every beat. {brk}A fragment breaks off, leaves the ventricle through the aorta, and is carried up a carotid artery {brain}to the brain. {risk}Large, mobile vegetations, over 10 millimetres, embolise most. {els}Other fragments reach the spleen, the kidneys and the limbs.",
   svg,
   [to("#veg", "veg", rotation=14, svgOrigin="530 546", dur=0.45, repeat=40, yoyo=True, ease="sine.inOut", note="A mitral vegetation swings with every beat."),
    show("#l-veg"),
    show("#frag", "brk", dur=0.2, note="A fragment breaks off and leaves through the aorta."),
    to("#frag", motionPath={"path": "#route", "align": "#route", "alignOrigin": [0.5, 0.5]}, dur=5.7, ease="none"),
    show("#infarct", "brain", dur=0.9, note="It lodges in a cerebral artery: an embolic stroke."), hide("#frag", dur=0.3, at=0.2), show("#l-stroke", pop=True, at=0.3),
    show("#l-big", "risk", pop=True, note="Large, mobile vegetations (over 10 mm) embolise most."),
    flow("#down", "els", count=4, dur=2.2, r=8, color="#F3E9D2", note="Other emboli: spleen, kidneys, limbs.")]),
 WN("The other statements are false. {a}Complications are the rule, not the exception. {b}Heart failure comes from a destroyed, leaking valve, not from coronary emboli. {c}Embolism is not commoner in the elderly. {e}And a pseudoaneurysm is prone to rupture.",
   [W("a", 0, "Complications are common"), W("b", 1, "Heart failure comes from valve destruction"),
    W("c", 2, "Embolism is not commoner in the elderly"), W("e", 4, "A pseudoaneurysm is prone to rupture")]),
 R("Take home. {a}The brain is the commonest target of emboli, {b}and a large, mobile mitral vegetation is the commonest source. {answer}Stroke: think of the mitral valve.",
   [("a", "The **brain** is the commonest target of emboli"), ("b", "Large, mobile **mitral** vegetations embolise most")],
   "D · Stroke is most common from a **mitral valve** vegetation"),
])
