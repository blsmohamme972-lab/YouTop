from sb import *

S0, S1 = "M330 250 C330 380 330 510 360 640", "M330 250 C392 380 392 510 360 640"
W0, W1 = "M600 250 C600 380 600 510 570 640", "M600 250 C538 380 538 510 570 640"
WALL = 'fill="none" stroke="#9B3D3A" stroke-width="46" stroke-linecap="round"'
def walls(gid):
    return f'<g id="{gid}"><path class="sep" d="{S0}" {WALL}/><path class="lat" d="{W0}" {WALL}/></g>'
WIDE = "M636 676 l16 0 l14 -56 l16 22 l14 -26 l18 86 l12 -26 l24 0 q14 22 30 0 l20 0"
NARROW = "M636 676 l30 0 l5 8 l8 -64 l8 76 l6 -20 l30 0 q14 -20 28 0 l40 0"

svg = SVG("40 60 820 720", f"""
  <path d="M330 250 L600 250 L570 640 C530 706 400 706 360 640 Z" class="cavity"/>
  <path d="M206 270 C176 400 226 566 336 652" fill="none" stroke="#6E2A2A" stroke-width="24" stroke-linecap="round"/>
  <path d="M360 640 C400 716 530 716 570 640" {WALL}/>
  {walls("dys")}{walls("syn")}
  <text class="mono" x="268" y="430" text-anchor="middle">RV</text>
  <text class="mono" x="466" y="560" text-anchor="middle">LV</text>
  <path id="out" d="M466 600 C466 480 466 360 466 180" fill="none"/>
  <!-- coronary sinus and a lateral vein -->
  <path d="M150 232 C300 196 520 196 640 232 C662 300 656 400 648 474" fill="none" stroke="#3E63B8" stroke-width="15" stroke-linecap="round"/>
  <text class="s" x="400" y="186" text-anchor="middle" style="font-size:24px">coronary sinus</text>
  <!-- the device -->
  <g id="gen"><rect x="56" y="84" width="112" height="72" rx="20" fill="#B8C2CC" stroke="#EEF2F6" stroke-width="4"/><text x="112" y="130" text-anchor="middle" style="fill:#0C0B0A;font-size:26px">CRT</text></g>
  <g id="gend"><rect x="56" y="84" width="112" height="72" rx="20" fill="#FFD166" stroke="#EEF2F6" stroke-width="4"/><text x="112" y="130" text-anchor="middle" style="fill:#0C0B0A;font-size:26px">CRT-D</text></g>
  <path id="rvl" d="M112 156 C150 260 250 420 296 604" fill="none" stroke="#E5EAF0" stroke-width="5" stroke-linecap="round"/>
  <path id="lvl" d="M130 156 C140 200 150 222 168 230 C300 196 520 196 640 232 C662 300 656 400 648 472" fill="none" stroke="#E5EAF0" stroke-width="5" stroke-linecap="round"/>
  <g id="tips"><circle cx="296" cy="606" r="12" fill="#FFD166"/><circle cx="648" cy="474" r="12" fill="#FFD166"/></g>
  <g id="l-e"><text class="hl" x="392" y="318">early</text></g>
  <g id="l-l"><text class="bad" x="700" y="420">Late</text></g>
  <g id="l-t"><text class="good" x="700" y="420">Together</text></g>
  <!-- the QRS -->
  <rect class="panel" x="622" y="596" width="236" height="118" rx="16"/>
  <path id="q-w" d="{WIDE}" fill="none" stroke="#F87171" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
  <path id="q-n" d="{NARROW}" fill="none" stroke="#4ADE80" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
  <text id="t-w" class="bad" x="740" y="752" text-anchor="middle" style="font-size:26px">Wide QRS</text>
  <text id="t-n" class="good" x="740" y="752" text-anchor="middle" style="font-size:26px">Narrower QRS</text>
""")
BEAT = dict(dur=0.42, repeat=40, yoyo=True, ease="sine.inOut")

save(220, "Cardiac resynchronisation", "44.5", [
 Q("The question. A woman with non-ischaemic cardiomyopathy, ejection fraction 25 percent, is still breathless on optimal therapy. She is in sinus rhythm, with left bundle branch block. What is the best course?",
   "Dyspnea and fluid retention **despite optimal medical therapy**.",
   ask="Which is the best course of action?",
   facts=["65-year-old woman", "Non-ischemic cardiomyopathy", "EF 25%", "Sinus rhythm", "LBBB"]),
 A("The correct answer is {reveal}C: a CRT-D device with a coronary sinus lead. {state}Resynchronise, and defibrillate.",
   ["A single-chamber ICD; consider upgrade to CRT after a dyssynchrony echocardiogram", "A CRT device without defibrillator therapy",
    "A CRT-D device with a coronary sinus lead", "A CRT-D device with a robotically placed epicardial LV pacing system", "An LV assist device"], 2,
   "Refer her for a **CRT-D** device, with the left ventricular lead placed through the **coronary sinus**."),
 DIV,
 D("Two walls out of step",
   "{lbbb}In left bundle branch block the septum contracts first and the lateral wall late: {waste}they work against each other. {crt}Resynchronisation puts one lead in the right ventricle and one on the lateral wall, through the coronary sinus, {sync}and paces both together. {d}With an ejection fraction of 35 percent or less, the device also defibrillates.",
   svg,
   [to("#dys .sep", "lbbb", attr={"d": S1}, **BEAT, note="Left bundle branch block: the septum contracts first, the lateral wall late."),
    to("#dys .lat", attr={"d": W1}, at=0.42, **BEAT), show("#l-e", at=0.3), show("#l-l", at=0.6), drw("#q-w", dur=1.0, at=0.4), show("#t-w", at=0.8),
    flow("#out", "waste", until="sync", count=2, dur=1.6, r=7, note="The walls work against each other: a weak, wasted beat."),
    show("#gen", "crt", note="One lead in the right ventricle, one through the coronary sinus to the lateral wall."),
    drw("#rvl", dur=1.0, at=0.3), drw("#lvl", dur=1.8, at=1.2),
    hide("#dys, #l-e, #l-l, #q-w, #t-w", "sync", dur=0.25), show("#syn", dur=0.25, note="Both walls are paced together: a stronger beat."),
    to("#syn .sep", attr={"d": S1}, **BEAT), to("#syn .lat", attr={"d": W1}, **BEAT),
    show("#tips", pop=True), to("#tips", opacity=0.3, dur=0.42, repeat=30, yoyo=True),
    flow("#out", count=6, dur=1.1, r=9, at=0.3), show("#l-t", at=0.3), drw("#q-n", dur=0.9, at=0.4), show("#t-n", at=0.8),
    hide("#gen", "d", dur=0.2), show("#gend", pop=True, note="EF 35% or less: the device is also a defibrillator (CRT-D).")],
   hidden=["#syn", "#gend"]),
 WN("{a}With left bundle branch block, no dyssynchrony echo is needed. {b}And without a defibrillator, she stays at risk of sudden death.",
   [W("a", 0, "LBBB is enough: no dyssynchrony echo, no delay"), W("b", 1, "EF 35% or less: she needs the defibrillator too")]),
 R("Take home. {a}Ejection fraction 35 or less, left bundle branch block, symptoms on full therapy: {answer}CRT-D, with the left lead through the coronary sinus.",
   [("a", "EF 35% or less, **LBBB**, symptoms on full therapy")],
   "C · **CRT-D** with a coronary sinus lead"),
])
