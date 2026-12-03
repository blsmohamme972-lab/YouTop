from sb import *

LV = "M100 490 L190 490 L210 150 C240 130 270 140 290 160 L318 548 L346 492 L470 490 L490 150 C520 130 550 140 570 160 L598 548 L626 492 L770 490"
RV = "M100 490 L190 490 L212 410 C240 396 270 400 290 412 L316 548 L344 492 L470 490 L492 410 C520 396 550 400 570 412 L596 548 L624 492 L770 490"
trace = SVG("30 90 800 560", f"""
  <path class="axis" d="M92 120 L92 564 L780 564"/>
  <text class="s" x="80" y="150" text-anchor="end" style="font-size:22px">120</text><text class="s" x="80" y="498" text-anchor="end" style="font-size:22px">20</text><text class="s" x="80" y="570" text-anchor="end" style="font-size:22px">0</text>
  <text class="mono" x="92" y="104" text-anchor="middle" style="font-size:20px">mm Hg</text>
  <path id="eq" class="guide" d="M92 490 L780 490" stroke-width="3"/>
  <path id="lv" d="{LV}" fill="none" stroke="#F87171" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
  <path id="rv" d="{RV}" fill="none" stroke="#7DD3FC" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/>
  <path id="sq" d="M290 160 L318 548 L346 492 L470 490" fill="none" stroke="#FFD166" stroke-width="10" stroke-linejoin="round" stroke-linecap="round"/>
  <text class="bad" x="250" y="118" text-anchor="middle" style="font-size:26px">LV</text><text class="sky" x="250" y="384" text-anchor="middle" style="font-size:26px">RV</text>
  <g id="l-sq"><text class="hl" x="392" y="236" text-anchor="middle">Dip and</text><text class="hl" x="392" y="272" text-anchor="middle">plateau</text><text class="s" x="392" y="312" text-anchor="middle" style="font-size:24px">square-root</text><text class="s" x="392" y="340" text-anchor="middle" style="font-size:24px">sign</text></g>
  <g id="l-eq"><text class="good" x="776" y="536" text-anchor="end" style="font-size:26px">equal plateaus</text></g>
  <g id="l-third"><text class="sky" x="590" y="620" text-anchor="middle" style="font-size:26px">RV end-diastolic: over a third of RV systolic</text></g>
""")

cols = [("RA", 110, 25), ("RV", 230, 25), ("PA", 350, 50), ("LA", 470, 50), ("LV", 590, 50)]
bars = "".join(f'<rect class="bar" id="b{k}" x="{x}" y="{560 - h}" width="80" height="{h}" rx="8" fill="#7DD3FC"/><text class="mono" x="{x + 40}" y="600" text-anchor="middle">{n}</text>'
               for k, (n, x, h) in enumerate(cols))
barsvg = SVG("40 110 820 540", f"""
  <path class="axis" d="M80 560 L840 560"/>
  {bars}
  <rect x="720" y="185" width="80" height="375" rx="8" fill="#F87171"/><text class="mono" x="760" y="600" text-anchor="middle">AORTA</text>
  <path id="lvl" class="guide" d="M90 460 L690 460" stroke="#4ADE80" stroke-width="4"/>
  <g id="l-one"><text class="good" x="390" y="430" text-anchor="middle">One level: about 20 mm Hg</text></g>
  <g id="l-ao"><text class="bad" x="700" y="230" text-anchor="end">The aorta stays</text><text class="bad" x="700" y="266" text-anchor="end">far above</text></g>
  <text class="s" x="390" y="644" text-anchor="middle" style="font-size:24px">diastolic pressures</text>
""")

save(235, "Constrictive pericarditis", "47.5", [
 Q("The question. Hallmark features of constrictive pericarditis include all but which of the following?",
   "Hallmark features for **constrictive pericarditis** include all **but** which of the following:"),
 A("The correct answer is {reveal}A: equalization of end-diastolic pressures in the right atrium, left atrium, and aorta. {state}The aorta takes no part in the equalization.",
   ["Equalization of end-diastolic pressures in the right atrium, left atrium, and aorta", "Equalization of right and left ventricular pressures",
    "\"Square-root\" sign on ventricular tracings during catheterization", "RVEDP greater than one-third of the right ventricular systolic pressure",
    "Equalization of end-diastolic pressures in right atrium, left atrium and pulmonary artery"], 0,
   "Diastolic pressures equalise in the heart's chambers, but **not in the aorta**."),
 DIV,
 D("The pressure tracing",
   "{trace}Both ventricles, recorded together. {dip}In early diastole the pressure dips, then stops abruptly against the rigid shell: a plateau, the square-root sign. {equal}The two plateaus are equal, {third}and the right one exceeds a third of its systolic pressure.",
   trace,
   [drw("#lv", "trace", dur=2.2, ease="none", note="Left and right ventricular pressures, recorded together."), drw("#rv", dur=2.2, ease="none", at=0.2),
    drw("#sq", "dip", dur=1.4, note="Early filling is fast, then stops against the shell: dip and plateau."), show("#l-sq", at=0.8),
    to("#eq", "equal", stroke="#4ADE80", dur=0.4, note="The diastolic plateaus of the two ventricles are equal."), show("#l-eq"),
    show("#l-third", "third", note="RV end-diastolic pressure is more than a third of RV systolic pressure.")]),
 D("One level for the whole heart",
   "{bars}The shell fixes the volume of the whole heart, so the diastolic pressures of all its chambers rise to one level: right atrium, right ventricle, pulmonary artery, left atrium. {ao}The aorta is outside that equalization: its diastolic pressure stays far above.",
   barsvg,
   [to(".bar", "bars", attr={"y": 460, "height": 100}, dur=1.8, stagger=0.15, note="One rigid shell: every chamber's diastolic pressure rises to the same level."),
    show("#lvl", at=1.6), show("#l-one", at=1.8),
    show("#l-ao", "ao", pop=True, note="The aorta lies outside: its diastolic pressure stays far above.")]),
 R("Take home. {a}Dip and plateau, and equal diastolic pressures in all four chambers. {answer}The aorta does not equalize.",
   [("a", "**Dip and plateau**, and equal diastolic pressures in all four chambers")],
   "A · The **aorta** takes no part in the equalization"),
])
