from sb import *

CAV0 = "M378 512 L566 512 C574 630 525 725 455 765 C400 735 362 640 378 512 Z"
CAV1 = "M378 512 L566 512 C590 640 535 740 455 778 C392 748 350 648 378 512 Z"
MUS0 = "M345 500 L600 500 C612 640 545 765 455 805 C385 770 325 650 345 500 Z"
MUS1 = "M345 500 L600 500 C626 648 552 778 455 816 C378 782 312 656 345 500 Z"

svg = SVG("60 40 850 800", f"""
  <!-- the risk meter -->
  <text class="mono" x="84" y="84">OPERATIVE RISK</text>
  <rect class="panel" x="84" y="100" width="800" height="30" rx="15"/>
  <rect id="risk" x="84" y="100" width="210" height="30" rx="15" fill="#4ADE80"/>
  <!-- aorta -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
    <path d="M410 506 L410 350 C410 270 480 240 560 248 C600 252 632 264 652 284" stroke="#C93A3A" stroke-width="46"/>
    <path d="M410 506 L410 350 C410 270 480 240 560 248 C600 252 632 264 652 284" stroke="#5E1418" stroke-width="32"/>
  </g>
  <text class="mono" x="352" y="360" text-anchor="end">AORTA</text>
  <!-- lung and its vein -->
  <path d="M640 452 L712 452" fill="none" stroke="#C93A3A" stroke-width="16" stroke-linecap="round"/>
  <path id="lung" d="M726 352 C766 322 846 342 858 422 C866 484 838 526 788 526 C748 526 708 506 708 456 C708 414 710 372 726 352 Z" fill="#232831" stroke="#9AA4B2" stroke-width="4"/>
  <g id="wet" fill="#93C5FD"><circle cx="760" cy="470" r="7"/><circle cx="800" cy="492" r="7"/><circle cx="820" cy="440" r="7"/><circle cx="770" cy="420" r="7"/><circle cx="800" cy="390" r="7"/><circle cx="748" cy="500" r="7"/><circle cx="832" cy="482" r="7"/></g>
  <text class="mono" x="784" y="312" text-anchor="middle">LUNG</text>
  <!-- left atrium, left ventricle -->
  <path id="la" d="M468 506 C440 440 480 392 548 392 C616 392 650 440 590 506 Z" fill="#3A1820" stroke="#B8707A" stroke-width="6"/>
  <path id="mus" class="muscle" d="{MUS0}"/>
  <path id="cav" class="cavity" d="{CAV0}"/>
  <rect x="394" y="494" width="32" height="24" fill="#5E1418"/>
  <rect x="474" y="494" width="108" height="24" fill="#2B0E11"/>
  <text class="mono" x="548" y="452" text-anchor="middle">LA</text>
  <text class="mono" x="455" y="690" text-anchor="middle">LV</text>
  <path class="leaflet" d="M470 510 C490 524 510 538 526 548" stroke-width="11"/>
  <path class="leaflet" d="M588 510 C568 524 548 538 532 548" stroke-width="11"/>
  <!-- aortic valve -->
  <path id="cl" d="M396 507 L410 491" fill="none" stroke="#F3E3C3" stroke-width="7" stroke-linecap="round"/>
  <path id="cr" d="M424 507 L410 491" fill="none" stroke="#F3E3C3" stroke-width="7" stroke-linecap="round"/>
  <g id="veg"><circle cx="422" cy="497" r="11" fill="#D9C7A0" stroke="#F3E9D2" stroke-width="3"/><circle cx="419" cy="494" r="3.5" fill="#4ADE80"/><circle cx="425" cy="500" r="3.5" fill="#4ADE80"/></g>
  <path id="back" d="M412 300 L412 500 C416 560 436 610 452 690" fill="none"/>
  <g id="l-veg"><text class="hl" x="340" y="456" text-anchor="end">Cusp destroyed</text><path class="lead hl" d="M348 452 L408 492"/></g>
  <g id="l-ar"><text class="bad" x="330" y="580" text-anchor="end">Acute aortic</text><text class="bad" x="330" y="616" text-anchor="end">regurgitation</text></g>
  <g id="l-p"><text class="hl" x="640" y="700">Filling</text><text class="hl" x="640" y="736">pressure soars</text></g>
  <g id="l-lung"><text class="bad" x="784" y="572" text-anchor="middle">Pulmonary</text><text class="bad" x="784" y="608" text-anchor="middle">oedema</text></g>
""")

save(190, "Infective endocarditis", "38.5", [
 Q("The question. Which statement is true of outcomes after surgery for endocarditis?",
   "Which of the following is **true** for **outcomes after surgery** for endocarditis?"),
 A("The correct answer is {reveal}B: concomitant heart failure increases operative risk. {state}A failing heart makes the operation more dangerous.",
   ["Emergency operations do not have increased risk", "Concomitant heart failure increases operative risk",
    "Streptococcal organisms are associated with higher mortality", "More complex operations result in higher complication rates",
    "Mechanical valves are less likely to become reinfected"], 1,
   "**Heart failure** at the time of surgery increases the operative risk."),
 DIV,
 D("Why the heart fails",
   "{veg}Infection destroys a cusp of the aortic valve. {leak}Blood falls back into the ventricle with every diastole. {press}An unprepared ventricle cannot cope: its filling pressure soars, {lung}and the lungs flood. {risk}Operating on this failing heart is riskier, {yet}yet heart failure is also the commonest reason to operate early.",
   svg,
   [show("#veg", "veg", pop=True, note="Infection destroys a cusp of the aortic valve."),
    to("#cr", attr={"d": "M424 507 L421 503"}, dur=0.7, at=0.5), show("#l-veg", at=0.5),
    flow("#back", "leak", count=6, dur=1.3, note="Acute regurgitation: blood falls back with every diastole."), show("#l-ar"),
    to("#cav", "press", attr={"d": CAV1}, fill="#5A1217", dur=1.2, note="The ventricle has had no time to adapt: its filling pressure soars."),
    to("#mus", attr={"d": MUS1}, dur=1.2), show("#l-p", at=0.4), hide("#l-veg", dur=0.3),
    to("#la", fill="#5A1A2A", dur=0.8, at=0.6),
    to("#lung", "lung", fill="#1E3A6E", dur=1.0, note="The pressure backs up into the lungs: pulmonary oedema."),
    show("#wet circle", pop=True, stagger=0.1, dur=0.3), show("#l-lung", at=0.4),
    to("#risk", "risk", attr={"width": 640}, fill="#F87171", dur=1.4, note="Operating on a failing heart carries a higher risk..."),
    pulse("#risk", "yet", times=2, scale=1.03, note="...yet heart failure is the commonest reason to operate early.")]),
 WN("The other options are false. {a}Emergency operations do carry more risk. {c}Staphylococcus aureus, not streptococci, has the highest mortality. {e}And mechanical valves reinfect as often as tissue valves.",
   [W("a", 0, "Emergency operations carry more risk"), W("c", 2, "Staph. aureus carries the highest mortality"),
    W("e", 4, "Mechanical and tissue valves reinfect equally")]),
 R("Take home. {a}In endocarditis, heart failure is the main reason to operate early, {b}and the main risk of the operation. {answer}Heart failure increases operative risk.",
   [("a", "Heart failure: the main reason to **operate early**"), ("b", "...and the main **risk** of the operation")],
   "B · Concomitant **heart failure** increases operative risk"),
])
