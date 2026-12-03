from sb import *

LA0 = "M320 334 C320 190 410 120 500 120 C590 120 680 190 680 334 Z"
LA1 = "M320 334 C250 170 390 60 500 60 C610 60 750 170 680 334 Z"
CAV0 = "M370 326 C370 520 430 690 500 690 C570 690 630 520 630 326 Z"
CAV1 = "M370 326 C240 500 400 760 500 760 C600 760 760 500 630 326 Z"
MUS0 = "M370 330 L320 330 C320 560 410 750 500 750 C590 750 680 560 680 330 L630 330 C630 520 570 690 500 690 C430 690 370 520 370 330 Z"
MUS1 = "M370 330 L320 330 C200 520 370 810 500 810 C630 810 800 520 680 330 L630 330 C760 500 600 760 500 760 C400 760 240 500 370 330 Z"
POST0 = "M630 330 C590 334 540 360 506 420"
POSTF = "M630 330 C600 310 560 290 528 296"

svg = SVG("0 0 1000 860", f"""
  <path id="la" d="{LA0}" fill="#3A1820" stroke="#B8707A" stroke-width="8" stroke-linejoin="round"/>
  <path id="cav" class="cavity" d="{CAV0}"/>
  <path id="mus" class="muscle" d="{MUS0}"/>
  <text class="mono" x="500" y="196" text-anchor="middle">LEFT ATRIUM</text>
  <text class="mono" x="500" y="640" text-anchor="middle">LV</text>
  <g id="papL" stroke-linecap="round"><path d="M425 640 L455 560" stroke="#D98272" stroke-width="44"/><path d="M425 640 L455 560" stroke="#9B3D3A" stroke-width="36"/></g>
  <g id="papR" stroke-linecap="round"><path d="M575 640 L545 560" stroke="#D98272" stroke-width="44"/><path d="M575 640 L545 560" stroke="#9B3D3A" stroke-width="36"/></g>
  <line id="cL1" class="chord" x1="457" y1="548" x2="494" y2="420"/>
  <line id="cL2" class="chord" x1="457" y1="548" x2="435" y2="352"/>
  <line id="cR2" class="chord" x1="543" y1="548" x2="585" y2="312"/>
  <line id="neo" class="suture" x1="588" y1="593" x2="506" y2="420"/>
  <path id="ant" class="leaflet" d="M370 330 C410 334 460 360 494 420"/>
  <path id="post" class="leaflet" d="{POSTF}"/>
  <circle class="hinge" cx="370" cy="330" r="11" fill="#F3E3C3"/><circle class="hinge" cx="630" cy="330" r="11" fill="#F3E3C3"/>
  <path id="jet" d="M502 620 C504 540 512 460 508 400 C502 340 460 260 420 200" fill="none"/>
  <circle id="ok" cx="500" cy="420" r="42" fill="none" stroke="#4ADE80" stroke-width="6"/>
  <g id="l-mr"><text class="bad" x="262" y="196" text-anchor="end">Severe MR</text><path class="lead bad" d="M270 190 L410 214"/></g>
  <g id="l-la"><text class="hl" x="742" y="150">Atrium</text><text class="hl" x="742" y="186">enlarges</text></g>
  <g id="l-af"><text class="bad" x="742" y="236">Atrial</text><text class="bad" x="742" y="272">fibrillation</text></g>
  <g id="l-lv"><text class="hl" x="770" y="640">Ventricle</text><text class="hl" x="770" y="676">dilates</text></g>
  <g id="l-ef"><text class="bad" x="770" y="726">EF falls</text></g>
  <g id="l-late"><text class="hl" x="232" y="640" text-anchor="end">Late repair</text><text class="bad" x="232" y="676" text-anchor="end" font-size="28">leak gone,</text><text class="bad" x="232" y="710" text-anchor="end" font-size="28">heart stretched</text></g>
  <g id="l-early"><text class="good" x="290" y="640" text-anchor="end">Early repair</text><text class="good" x="290" y="676" text-anchor="end" font-size="28">heart stays normal</text></g>
""")

graph = SVG("0 0 900 560", """
  <path class="axis" d="M110 60 L110 470 L850 470"/>
  <text class="s" x="110" y="42" text-anchor="middle">Survival</text>
  <text class="s" x="850" y="514" text-anchor="end">Years after repair</text>
  <path id="exp" class="guide" d="M110 90 C350 120 600 170 830 240" stroke-width="4"/>
  <path id="early" d="M110 90 C350 124 600 176 830 250" fill="none" stroke="#4ADE80" stroke-width="7" stroke-linecap="round"/>
  <path id="late" d="M110 90 C300 190 560 300 830 400" fill="none" stroke="#F87171" stroke-width="7" stroke-linecap="round"/>
  <g id="t-exp"><text class="s" x="520" y="118">General population</text></g>
  <g id="t-early"><text class="good" x="600" y="232" text-anchor="end">Early repair</text></g>
  <g id="t-late"><text class="bad" x="500" y="400" text-anchor="end">Late repair</text></g>
""")

save(180, "Mitral repair: timing", "36.5", [
 Q("The question. The best clinical outcomes after mitral repair are achieved with what?",
   "The **best clinical outcomes** after mitral repair are achieved with:"),
 A("The correct answer is {reveal}A: early operation, before symptoms or structural change. {state}Repair the valve early, while the heart is still normal.",
   ["Early operation, before symptoms or significant change in cardiac structure or function", "Minimally invasive approaches",
    "Use of reduction annuloplasty alone", "Full sternotomy approach", "Using the largest annuloplasty band permissible"], 0,
   "Mitral repair gives its best results **early**: before symptoms and before the heart changes."),
 DIV,
 D("What waiting does",
   "{leak}Severe regurgitation sends blood back into the atrium with every beat. {big}Over the years, that volume stretches the atrium and the ventricle. {af}Atrial fibrillation appears, {ef}and the ejection fraction falls. {late}Repair the valve late: the leak stops, but the stretched heart may not recover. {early}Repair it early, and the heart stays normal.",
   svg,
   [flow("#jet", "leak", until="late", count=7, dur=1.3, note="Severe regurgitation: blood returns to the atrium with every beat."),
    show("#l-mr"),
    to("#la", "big", attr={"d": LA1}, dur=2.4, note="Years of volume overload stretch the atrium and the ventricle."),
    to("#cav", attr={"d": CAV1}, dur=2.4), to("#mus", attr={"d": MUS1}, dur=2.4),
    to("#papL", x=-45, y=45, dur=2.4), to("#papR", x=45, y=45, dur=2.4),
    to("#cL1, #cL2", attr={"x1": 412, "y1": 593}, dur=2.4), to("#cR2", attr={"x1": 588, "y1": 593}, dur=2.4),
    show("#l-la", at=0.9), show("#l-lv", at=1.5),
    show("#l-af", "af", pop=True), show("#l-ef", "ef", pop=True),
    hide("#l-mr", "late", dur=0.3),
    to("#post", attr={"d": POST0}, dur=0.9, note="Late repair: the leak is gone, but the stretched heart may not recover."),
    to("#cR2", attr={"x2": 565, "y2": 352}, dur=0.9), drw("#neo", dur=0.7, at=0.3),
    to(".hinge", fill="#4ADE80", dur=0.5), show("#l-late", at=0.8),
    hide("#l-la, #l-af, #l-lv, #l-ef, #l-late", "early", dur=0.3),
    to("#la", attr={"d": LA0}, dur=1.3, note="Early repair, before these changes: the heart stays normal."),
    to("#cav", attr={"d": CAV0}, dur=1.3), to("#mus", attr={"d": MUS0}, dur=1.3),
    to("#papL, #papR", x=0, y=0, dur=1.3),
    to("#cL1, #cL2", attr={"x1": 457, "y1": 548}, dur=1.3), to("#cR2", attr={"x1": 543, "y1": 548}, dur=1.3),
    to("#neo", attr={"x1": 543, "y1": 548}, dur=1.3),
    show("#ok", at=1.3, pop=True), show("#l-early", at=1.3)],
   hidden=["#neo"]),
 D("Survival after repair",
   "{exp}After an early repair, {early}survival follows that of the general population. {late}After a late repair, it falls below.",
   graph,
   [drw("#exp", "exp", dur=0.9), show("#t-exp", at=0.5),
    drw("#early", "early", dur=1.4, note="Early repair: survival matches the general population."), show("#t-early", at=0.9),
    drw("#late", "late", dur=1.4, note="Late repair, after the ventricle has changed: survival is lower."), show("#t-late", at=0.9)]),
 P("Do not wait for these",
   "So do not wait for the classic triggers: {a}symptoms, {b}an ejection fraction of 60% or less, {c}or an end-systolic diameter of 40 millimetres.",
   [I("a", "Symptoms", "Dyspnoea means the heart has already begun to fail"),
    I("b", "EF 60% or less", "With a leaking valve, a normal EF is above 60%", "bad", "alert"),
    I("c", "End-systolic diameter 40 mm or more", "The ventricle has started to dilate", "bad", "alert")]),
 R("Take home. {a}Timing matters more than the approach or the ring. {answer}Repair early, before symptoms and before the heart changes.",
   [("a", "**Timing** matters more than the approach or the ring size")],
   "A · **Early** operation, before symptoms or structural change"),
])
