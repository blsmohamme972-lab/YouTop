from sb import *
from atlas import *

RA0 = "M336 332 C262 318 190 380 180 482 C172 584 232 654 322 654 C362 642 372 500 362 400 Z"
RA1 = "M336 332 C232 296 108 366 98 482 C88 612 206 690 322 654 C362 642 372 500 362 400 Z"
old = SVG("-110 30 1030 900", ext("pavsd", cor=False, front=tube("M418 392 C420 366 426 340 436 318", 52, "ven", "apc")) + """
  <g id="loop"><path d="M250 440 A54 54 0 1 1 196 494" fill="none" stroke="#E8472A" stroke-width="7" stroke-linecap="round"/><path d="M180 474 L196 496 L218 480" fill="none" stroke="#E8472A" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g id="l-a"><path class="lead" d="M440 350 L110 200"/><circle class="dot" cx="110" cy="200" r="5"/><text class="s" x="-96" y="118">the atrium itself</text><text class="s" x="-96" y="150">joined to the</text><text class="s" x="-96" y="182">pulmonary artery</text></g>
  <g id="l-p"><text class="bad big" x="-96" y="836">Stretched and scarred</text><text class="s" x="-96" y="876">the whole atrium at venous pressure</text></g>
  <g id="l-f"><text class="bad big" x="-96" y="836">Atrial flutter</text><text class="s" x="-96" y="876">re-entry around the scars</text></g>
""")
new = SVG("-110 30 1030 900", ext("pavsd", cor=False, glenn=True) + f"""
  <path id="tun" d="M306 640 C340 560 340 430 306 344" fill="none" stroke="#FBF9F4" stroke-width="44" stroke-linecap="round" stroke-dasharray="14 12" opacity=".85"/>
  <g id="cond">{tube("M300 744 C300 650 204 640 204 500 C204 420 236 364 264 338", 54, "graft")}</g>
  <path id="fc" fill="none" stroke="none" d="M300 766 L300 744 C300 650 204 640 204 500 C204 420 236 364 264 338 C230 334 190 330 156 332"/>
  <g id="l-t"><path class="lead" d="M330 480 L110 200"/><circle class="dot" cx="110" cy="200" r="5"/><text class="s" x="-96" y="118">lateral tunnel:</text><text class="s" x="-96" y="150">a baffle inside</text><text class="s" x="-96" y="182">the atrium</text></g>
  <g id="l-x"><path class="lead" d="M190 560 L110 560"/><circle class="dot" cx="110" cy="560" r="5"/><text class="s" x="98" y="520" text-anchor="end">extracardiac</text><text class="s" x="98" y="552" text-anchor="end">conduit</text></g>
  <g id="l-s"><text class="good big" x="-96" y="836">The atrium is spared</text><text class="s" x="-96" y="876">fewer atrial arrhythmias</text></g>
""")

save(369, "Fontan procedure", "77.5", [
 Q("The question. Which is true regarding outcomes after the Fontan procedure?",
   "Which is true regarding **outcomes after the Fontan procedure**?"),
 A("The correct answer is {reveal}B. {state}The incidence of atrial arrhythmias is reduced after the lateral tunnel procedure.",
   ["Survival at 10 years after the extracardiac Fontan procedure is 80 percent", "Incidence of atrial arrhythmias is reduced after the lateral tunnel procedure",
    "Arteriovenous malformations are eliminated after Fontan completion", "Thromboembolism rates are less than 10 percent", "Ventricular dysfunction is almost always due to atrioventricular valve regurgitation"], 1,
   "**Atrial arrhythmias** are fewer after the **lateral tunnel**."),
 DIV,
 D("The old Fontan",
   "{a}In the original operation, the right atrium itself was joined to the pulmonary artery. {p}The whole atrium then lived at high venous pressure: it stretched and scarred, {f}and re-entry circuits gave flutter.",
   old,
   [show("#l-a", "a", note="Atriopulmonary Fontan: the right atrium connected to the pulmonary artery."), pulse("#apc", at=0.3),
    to("#ra path", "p", attr={"d": RA1}, dur=2.2, note="The atrium dilates and scars under venous pressure."), hide("#l-a", dur=0.3), show("#l-p", at=0.6),
    hide("#l-p", "f", dur=0.3), show("#loop", pop=True, note="Re-entry circuits: atrial flutter and tachycardia."), to("#loop", at=0.3, rotation=720, svgOrigin="250 494", dur=2.4, ease="none"), show("#l-f", at=0.3)],
   hidden=["#loop", "#l-a", "#l-p", "#l-f"]),
 D("Keep the atrium out of it",
   "{t}The lateral tunnel, a baffle inside the atrium, {x}and the extracardiac conduit, a tube outside it, carry the caval blood straight to the lungs. {s}Most of the atrium stays at low pressure, and atrial arrhythmias are fewer.",
   new,
   [show("#tun", "t", note="Lateral tunnel: an intra-atrial baffle."), show("#l-t", at=0.3),
    hide("#tun, #l-t", "x", dur=0.4), show("#cond", dur=0.8, note="Extracardiac conduit: inferior vena cava to the pulmonary artery, outside the heart."), show("#l-x", at=0.5), flow("#fc", at=0.8, until="s", count=5, dur=2.6, color="#2C3670", r=8),
    show("#l-s", "s", note="Less atrium exposed to high pressure: fewer atrial arrhythmias."), flow("#fc", count=5, dur=2.6, color="#2C3670", r=8)],
   hidden=["#tun", "#cond", "#l-t", "#l-x", "#l-s"]),
 WN("{a}Ten year survival is about ninety percent. {d}Thromboembolism affects up to one patient in five. {e}And ventricular dysfunction has many causes.",
    [W("a", 0, "Ten-year survival: about **90 percent**"), W("d", 3, "Thromboembolism: up to **1 in 5**"), W("e", 4, "Ventricular dysfunction: **many causes**")]),
 R("Take home. {a}A stretched atrium is an arrhythmic atrium. {answer}Atrial arrhythmias are reduced after the lateral tunnel procedure.",
   [("a", "Tunnel or conduit: the **atrium is spared**")],
   "B · **Fewer atrial arrhythmias**"),
])
