from sb import *

G0 = "M430 532 C380 606 300 592 258 524"
G1 = "M430 532 C236 566 226 300 420 216"
chips = ""
for i, name in enumerate(["1  Distal", "2  Mitral", "3  Proximal", "4  Tricuspid"]):
    x = 37 + i * 210
    chips += f'<rect id="c{i+1}" class="panel" x="{x}" y="700" width="195" height="74" rx="16"/><text id="ct{i+1}" x="{x + 97}" y="748" text-anchor="middle" style="font-size:30px">{name}</text>\n'

svg = SVG("0 70 900 730", f"""
  <!-- aorta -->
  <path d="M432 262 C428 205 434 150 476 96" fill="none" stroke="#C93A3A" stroke-width="40" stroke-linecap="round"/>
  <g id="heart">
    <path id="body" class="muscle" d="M350 250 C400 215 500 215 560 250 C625 290 655 370 630 450 C610 510 560 550 510 560 C430 555 340 505 310 430 C285 365 295 290 350 250 Z"/>
    <path d="M476 232 C500 330 512 450 508 556" fill="none" stroke="#D98272" stroke-width="3" opacity=".6"/>
    <text class="mono" x="395" y="470" text-anchor="middle">RV</text>
    <text class="mono" x="572" y="455" text-anchor="middle">LV</text>
    <path id="pda0" d="M340 468 C385 520 445 548 506 552" fill="none" stroke="#EF4444" stroke-width="7" stroke-linecap="round" stroke-dasharray="3 12" opacity=".75"/>
    <path id="pda" d="M340 468 C385 520 445 548 506 552" fill="none" stroke="#EF4444" stroke-width="9" stroke-linecap="round"/>
    <path id="graft" d="{G0}" fill="none" stroke="#F5C16C" stroke-width="13" stroke-linecap="round"/>
    <ellipse id="mring" cx="548" cy="335" rx="46" ry="30" transform="rotate(-24 548 335)" fill="none" stroke="#4ADE80" stroke-width="8"/>
    <ellipse id="tring" cx="372" cy="372" rx="36" ry="50" transform="rotate(14 372 372)" fill="none" stroke="#4ADE80" stroke-width="8"/>
  </g>
  <!-- the cross-clamp -->
  <g id="clamp"><path d="M336 150 L548 176" fill="none" stroke="#EEF2F6" stroke-width="15" stroke-linecap="round"/><path d="M336 150 L548 176" fill="none" stroke="#8D99A6" stroke-width="7" stroke-linecap="round"/><circle cx="318" cy="147" r="15" fill="none" stroke="#EEF2F6" stroke-width="6"/></g>
  <g id="l-clamp"><text x="590" y="160">Cross-clamp</text><text class="s" x="590" y="194">heart arrested</text></g>
  <g id="l-lift"><text class="hl" x="664" y="560">Heart lifted:</text><text class="hl" x="664" y="596">PDA in view</text></g>
  <g id="l-graft"><text x="232" y="560" text-anchor="end">Vein graft</text><text class="s" x="232" y="594" text-anchor="end">sewn to PDA</text></g>
  <g id="l-mitral"><text class="good" x="672" y="320">Mitral</text><text class="good" x="672" y="356">repair</text><path class="lead good" d="M666 330 L600 334"/></g>
  <g id="l-prox"><text x="262" y="186" text-anchor="end">Proximal,</text><text class="s" x="262" y="220" text-anchor="end">on the aorta</text><path class="lead" d="M270 196 L402 214"/></g>
  <g id="l-off"><text class="good" x="590" y="160">Clamp off</text><text class="s" x="590" y="194">heart beating</text></g>
  <g id="l-tric"><text class="good" x="212" y="362" text-anchor="end">Tricuspid</text><text class="good" x="212" y="398" text-anchor="end">repair</text><path class="lead good" d="M220 372 L330 372"/></g>
  <!-- the order -->
  <path id="br1" d="M37 680 L37 668 L652 668 L652 680" fill="none" stroke="rgba(255,255,255,.5)" stroke-width="3"/>
  <text id="bt1" class="mono" x="344" y="652" text-anchor="middle" style="font-size:22px">CLAMP ON · HEART ARRESTED</text>
  <path id="br2" d="M667 680 L667 668 L862 668 L862 680" fill="none" stroke="#4ADE80" stroke-width="3"/>
  <text id="bt2" class="mono" x="764" y="652" text-anchor="middle" style="font-size:22px;fill:#4ADE80">BEATING</text>
  {chips}
""")
LIT = dict(fill="rgba(255,209,102,.2)", stroke="#FFD166", dur=0.4)

save(184, "Combined valve and CABG", "37.4", [
 Q("The question. A patient needs mitral and tricuspid repair, with a bypass graft to the PDA. What is the proper sequence?",
   "A patient needs **mitral and tricuspid repair** with a **bypass graft to the PDA**.",
   ask="What is the proper sequence for this operation?"),
 A("The correct answer is {reveal}B: distal anastomosis, mitral repair, proximal anastomosis, tricuspid repair. {state}Distal first, tricuspid last.",
   ["Mitral repair, tricuspid repair, distal anastomosis, proximal anastomosis",
    "Distal anastomosis, mitral repair, proximal anastomosis, tricuspid repair",
    "Distal anastomosis, mitral repair, tricuspid repair, proximal anastomosis",
    "Tricuspid repair, mitral repair, distal anastomosis, proximal anastomosis",
    "Mitral repair, distal anastomosis, tricuspid repair, proximal anastomosis"], 1,
   "**Distal** anastomosis, **mitral** repair, **proximal** anastomosis, then **tricuspid** repair."),
 DIV,
 D("The order, step by step",
   "{clamp}The aorta is clamped and the heart arrested. {distal}First, the distal anastomosis, while the heart can still be lifted to reach the PDA. {mitral}Second, the mitral repair; after it, lifting the heart is unsafe. {prox}Third, the proximal anastomosis. {off}The clamp comes off, {tric}and the tricuspid valve is repaired last, on a beating heart.",
   svg,
   [show("#clamp", "clamp", note="The aorta is clamped: the heart is arrested and ischaemic."), show("#l-clamp", at=0.2),
    to("#body", fill="#5F3A40", stroke="#9C7A7A", dur=0.9, at=0.3), show("#br1, #bt1", at=0.4),
    to("#heart", "distal", rotation=-13, svgOrigin="440 250", dur=1.0, note="1. Distal anastomosis: the heart is lifted to reach the PDA."),
    to("#c1", **LIT), hide("#l-clamp", dur=0.3), hide("#pda0", dur=0.4, at=0.6), show("#pda", at=0.6), show("#l-lift", at=0.8),
    drw("#graft", dur=0.9, at=1.3), show("#l-graft", at=1.8),
    hide("#l-lift, #l-graft", "mitral", dur=0.3),
    to("#heart", rotation=0, svgOrigin="440 250", dur=0.9, note="2. Mitral repair. After a ring is in, the heart is not lifted again."),
    to("#c2", **LIT), show("#mring", at=0.8, pop=True), show("#l-mitral", at=0.9),
    to("#graft", "prox", attr={"d": G1}, dur=1.2, note="3. Proximal anastomosis, under the same clamp."),
    to("#c3", **LIT), show("#l-prox", at=0.8),
    hide("#clamp, #l-prox", "off", dur=0.4),
    to("#body", fill="#9B3D3A", stroke="#D98272", dur=0.8, note="The clamp comes off: the heart is perfused and beats again."),
    show("#l-off", at=0.3), show("#br2, #bt2", at=0.3),
    to("#heart", scale=1.035, transformOrigin="50% 50%", dur=0.36, repeat=17, yoyo=True, ease="sine.inOut", at=0.8),
    show("#tring", "tric", pop=True, note="4. Tricuspid repair, on a beating heart: less ischaemic time."),
    to("#c4", fill="rgba(74,222,128,.2)", stroke="#4ADE80", dur=0.4), show("#l-tric", at=0.2)],
   hidden=["#pda"]),
 P("Why this order",
   "Two reasons. {a}A heart with a mitral ring should not be lifted: the atrioventricular groove can tear. {b}And the right heart can be opened with the clamp off, which shortens the ischaemic time.",
   [I("a", "Never lift the heart after the mitral repair", "A rigid ring can tear the atrioventricular groove: so the PDA is grafted first", "bad", "alert"),
    I("b", "The tricuspid valve needs no clamp", "The right heart is opened while the heart beats: shorter ischaemic time", "good", "check")]),
 R("Take home. {a}Do first what needs a lifted, arrested heart, {b}and last what can be done while it beats. {answer}Distal, mitral, proximal, tricuspid.",
   [("a", "First, whatever needs a **lifted, arrested** heart"), ("b", "Last, what can be done on a **beating** heart")],
   "B · Distal, mitral, proximal, tricuspid"),
])
