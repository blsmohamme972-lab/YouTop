from sb import *

svg = SVG("0 0 900 860", """
  <text class="mono" x="450" y="50" text-anchor="middle">LEFT ATRIUM · SEEN FROM BEHIND</text>
  <path class="vein" style="stroke-width:46; stroke:#D9584A" d="M40 230 L230 270 M40 430 L230 390"/>
  <path class="vein" style="stroke-width:46; stroke:#D9584A" d="M860 230 L640 270 M860 430 L640 390"/>
  <path id="la" class="wall" d="M210 200 C320 170 580 170 690 200 C720 280 720 380 690 460 C580 490 320 490 210 460 C180 380 180 280 210 200 Z"/>
  <path class="ln-sysA" stroke-width="22" stroke-linecap="round" d="M150 540 C300 590 600 590 750 540"/>
  <text class="s" x="450" y="640" text-anchor="middle">coronary sinus, in the groove below</text>
  <text class="s" x="64" y="140">left side</text><text class="s" x="836" y="140" text-anchor="end">right side</text>
  <text class="s" x="40" y="336">left veins</text><text class="s" x="860" y="336" text-anchor="end">right veins</text>
  <g id="lungR"><path class="sysC" opacity=".85" d="M690 200 C720 280 720 380 690 460 L620 440 C640 380 640 280 620 220 Z"/></g>
  <g id="lungL"><path class="sysC" opacity=".85" d="M210 200 C180 280 180 380 210 460 L280 440 C260 380 260 280 280 220 Z"/></g>
  <path id="cutR" class="line" stroke-dasharray="12 10" d="M620 190 C645 280 645 380 620 470"/>
  <path id="cutL" class="line" stroke-dasharray="12 10" d="M280 190 C255 280 255 380 280 470"/>
  <g id="l-cuff"><circle class="dot" cx="655" cy="330" r="6"/><path class="lead" d="M655 330 L740 560"/><text class="sky" x="740" y="596" text-anchor="middle">cuff for the lungs</text></g>
  <g id="roomR"><path class="good" fill="none" stroke-width="7" d="M560 330 L612 330 M560 316 L560 344 M612 316 L612 344"/><text class="good" x="520" y="290" text-anchor="middle">room</text></g>
  <path id="risk" class="accent" opacity=".9" d="M280 220 C260 280 260 380 280 440 L306 436 C290 380 290 280 306 224 Z"/>
  <g id="l-risk"><circle class="dot" cx="292" cy="330" r="6"/><path class="lead" d="M292 330 L400 330"/><text class="bad" x="410" y="322">too little</text><text class="bad" x="410" y="360">wall left</text></g>
  <text id="end" class="bad big" x="450" y="760" text-anchor="middle">Left side of the left atrium: at risk</text>
""")

save(249, "Donor heart procurement", "50.4", [
 Q("The question. Which part of the donor heart is at greatest risk of compromise during procurement?",
   "What part of the **donor heart** is at **greatest risk** for compromise during procurement?"),
 A("The correct answer is {reveal}B: the donor left atrium on the left side. {state}When the lungs are taken too, the left atrial cuff near the left pulmonary veins can come up short.",
   ["Donor left atrium on the right side", "Donor left atrium on the left side", "Donor right atrium near the SVC", "Donor right atrium near the IVC", "Donor pulmonary artery"], 1,
   "The **left atrium on its left side**, by the left pulmonary veins, is most at risk."),
 DIV,
 D("One atrium, two teams",
   "{la}When heart and lungs are both procured, the left atrium is divided between them. {cuff}Each lung needs a cuff of atrium around its veins. {r}On the right, the groove between the atria can be opened up, and there is room. {l}On the left, the veins enter close to the appendage and the coronary sinus. Whatever the lungs take there, the heart loses.",
   svg,
   [pulse("#la", "la", times=1, scale=1.03, note="The heart needs enough atrial wall to be sewn in."),
    show("#lungR", "cuff", note="The lungs keep a cuff around each pair of pulmonary veins."), show("#lungL"), show("#l-cuff", at=0.4),
    hide("#l-cuff", "r", dur=0.3), drw("#cutR", dur=0.8, note="Right side: the interatrial groove gives extra length."), show("#roomR", at=0.6),
    drw("#cutL", "l", dur=0.8, note="Left side: appendage and coronary sinus leave little room."), show("#risk", at=0.9, pop=True), show("#l-risk", at=1.2), hide("#roomR", dur=0.3),
    show("#end", at=3.0)]),
 P("How it is protected",
   "{a}The two teams divide the atrium together, under direct vision. {b}The cut is made midway between the coronary sinus and the pulmonary veins. {c}The right atrium, the cavae and the pulmonary artery are easy to see, and seldom short.",
   [I("a", "Heart and lung teams cut **together**"), I("b", "Midway between **coronary sinus** and **pulmonary veins**"), I("c", "Right atrium, cavae, pulmonary artery: seldom short", icon="check", tone="good")]),
 R("Take home. {a}The left atrium is shared with the lungs. {answer}Its left side is the part of the donor heart most at risk.",
   [("a", "The left atrial cuff is **shared with the lungs**")],
   "B · **Donor left atrium on the left side**"),
])
