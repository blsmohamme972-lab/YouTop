from sb import *

L1 = "M690 264 C690 230 660 222 620 228 C540 238 450 262 420 300 C400 330 400 420 404 470 C410 540 450 620 500 664"
L2 = "M704 264 C706 222 664 210 620 216 C536 226 440 252 408 296 C388 330 392 400 378 440 C366 470 350 452 354 430"
SH = "M690 264 C690 230 660 222 620 228 C540 238 450 262 420 300 C400 330 400 420 404 470"
LEAD = 'fill="none" stroke="#D5DCE3" stroke-width="5" stroke-linecap="round"'
INF = 'fill="none" stroke="#F87171" stroke-width="8" stroke-linecap="round"'

svg = SVG("20 50 860 800", f"""
  <path d="M70 250 C180 150 300 110 450 110 C600 110 720 150 830 250" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="4"/>
  <!-- veins: left subclavian, innominate, superior vena cava -->
  <path d="M820 206 C700 208 520 230 440 268 C404 288 400 330 400 440" fill="none" stroke="#3E63B8" stroke-width="34" stroke-linecap="round" stroke-linejoin="round"/>
  <path d="M100 206 C200 210 330 232 396 280" fill="none" stroke="#3E63B8" stroke-width="30" stroke-linecap="round"/>
  <text class="mono" x="366" y="366" text-anchor="end">SVC</text>
  <path class="muscle" d="M300 430 C350 395 450 395 510 430 C575 470 605 550 580 630 C560 690 510 730 460 740 C380 735 290 685 260 610 C235 545 245 470 300 430 Z"/>
  <text class="mono" x="330" y="560" text-anchor="middle" style="fill:rgba(255,255,255,.8)">RA</text>
  <text class="mono" x="520" y="590" text-anchor="middle" style="fill:rgba(255,255,255,.8)">RV</text>
  <g id="sys">
    <path d="{L1}" {LEAD}/><path d="{L2}" {LEAD}/>
    <rect x="652" y="262" width="120" height="104" rx="26" fill="#B8C2CC" stroke="#EEF2F6" stroke-width="4"/>
    <text x="712" y="324" text-anchor="middle" style="fill:#0C0B0A;font-size:28px">ICD</text>
  </g>
  <path class="inf" d="{L1}" {INF}/><path class="inf" d="{L2}" {INF}/>
  <g id="ero"><circle cx="760" cy="350" r="26" fill="none" stroke="#F87171" stroke-width="8"/><circle cx="760" cy="350" r="9" fill="#F87171"/></g>
  <g id="scar"><ellipse cx="406" cy="330" rx="26" ry="9" fill="none" stroke="#FFD166" stroke-width="5"/><ellipse cx="402" cy="400" rx="26" ry="9" fill="none" stroke="#FFD166" stroke-width="5"/></g>
  <path id="sheath" d="{SH}" fill="none" stroke="#7DD3FC" stroke-width="15" stroke-linecap="round" opacity=".75"/>
  <path id="tear" d="M432 322 l22 -16 l-4 24 l26 4 l-24 12 l10 22 l-26 -10 l-12 22 l-4 -28 Z" fill="#F87171"/>
  <g id="newd"><rect x="140" y="270" width="110" height="96" rx="24" fill="none" stroke="#4ADE80" stroke-width="5" stroke-dasharray="12 9"/></g>
  <g id="l-1"><text class="bad" x="430" y="790" text-anchor="middle">Erosion: the whole</text><text class="bad" x="430" y="826" text-anchor="middle">system is infected</text></g>
  <g id="l-2"><text class="hl" x="430" y="790" text-anchor="middle">Out: generator</text><text class="hl" x="430" y="826" text-anchor="middle">and both leads</text></g>
  <g id="l-3"><text class="bad" x="430" y="790" text-anchor="middle">A torn vena cava:</text><text class="bad" x="430" y="826" text-anchor="middle">surgeon ready</text></g>
  <g id="l-4"><text class="good" x="430" y="790" text-anchor="middle">New device later,</text><text class="good" x="430" y="826" text-anchor="middle">other side</text></g>
  <g id="l-sc"><text class="s" x="470" y="372" style="font-size:24px">scar binds the leads</text></g>
""")

save(219, "Device infection", "44.4", [
 Q("The question. A man with a dual-chamber ICD presents with device erosion. He is not pacemaker dependent. What is the proper management?",
   "**Device erosion** 16 months after a dual-chamber ICD.",
   ask="Proper management, by the AHA/HRS consensus?",
   facts=["47-year-old man", "Ischemic cardiomyopathy", "Not pacemaker dependent"]),
 A("The correct answer is {reveal}C: extraction of the generator and both leads in the operating room, with cardiac surgery backup. {state}Remove the entire system, with a surgeon standing by.",
   ["Extraction of the generator, capping the leads, then a trial of prolonged antibiotics",
    "Generator and both leads out in the EP lab, immediate reimplantation on the other side",
    "Extraction of the generator and both leads in the OR with cardiac surgery backup",
    "Wound washout and revision with plastic surgery and prolonged antibiotics",
    "Generator and lead extraction in the OR, then an epicardial defibrillator patch"], 2,
   "Remove the **generator and both leads**, in the operating room, with cardiac surgery backup."),
 DIV,
 D("Why everything comes out",
   "{ero}An eroded device means the whole system is infected: infection tracks from the pocket along the leads. {out}So everything comes out, generator and both leads. {risk}But the leads are scarred to the veins, and pulling them can tear the vena cava: hence the operating room, and a surgeon ready. {later}A new device goes in later, on the other side.",
   svg,
   [show("#ero", "ero", pop=True, note="Erosion means infection, and it tracks along the leads."), pulse("#ero", times=2, at=0.4), show("#l-1", at=0.2),
    drw(".inf", dur=2.2, at=1.0),
    hide("#l-1", "out", dur=0.3), show("#l-2", note="The generator and both leads must all be removed."),
    hide("#l-2", "risk", dur=0.3), show("#scar", pop=True, note="Scar binds the leads to the veins and the heart."), show("#l-sc", at=0.2),
    drw("#sheath", dur=2.0, at=0.8), show("#tear", at=2.9, pop=True), show("#l-3", at=2.9), hide("#l-sc", dur=0.3, at=2.6),
    hide("#tear, #sheath, #sys, .inf, #ero, #scar, #l-3", "later", dur=0.5),
    show("#newd", at=0.5, note="Reimplant later, on the other side, once the infection is cleared."), show("#l-4", at=0.5)]),
 WN("{a}Capped leads stay infected. {b}Immediate reimplantation would seed the new device. {d}And a washout is not enough.",
   [W("a", 0, "Leads left behind stay infected"), W("b", 1, "A new device now would be seeded"), W("d", 3, "A washout does not clear the leads")]),
 R("Take home. {a}Device infection: remove all of it, reimplant later. {answer}Generator and both leads, in the operating room, with surgical backup.",
   [("a", "Device infection: **remove all of it**, reimplant later")],
   "C · **Generator and both leads** out, in the OR, with surgical backup"),
])
