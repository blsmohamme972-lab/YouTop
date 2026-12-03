from sb import *
from atlas import *

snare = "".join(f'<ellipse class="snare" cx="{x}" cy="{y}" rx="9" ry="15" fill="none" stroke="#E6B94F" stroke-width="6"/><ellipse class="snare" cx="{x}" cy="{y}" rx="9" ry="15" fill="none" stroke="#7A5A12" stroke-width="1.5"/>' for x, y in ((468, 426), (470, 530), (532, 446), (532, 568)))
back = SVG("-130 120 1000 800", f"""
  {mapcas()}{snare}
  <g id="l-c"><path class="lead" d="M296 512 L150 420"/><circle class="dot" cx="150" cy="420" r="5"/><text class="s" x="138" y="396" text-anchor="end">collaterals,</text><text class="s" x="138" y="428" text-anchor="end">behind the heart</text></g>
  <g id="l-s"><text class="good big" x="-116" y="850">Controlled before bypass</text><text class="s" x="-116" y="888">or the pump floods the lungs</text></g>
""")
roof = vol("M512 352 C580 332 690 342 720 402 C730 452 700 482 650 482 L522 482 C502 442 502 392 512 352 Z", "atr", "laroof")
win = '<g id="win"><ellipse cx="610" cy="412" rx="70" ry="46" fill="#3B2422" opacity=".72"/><ellipse cx="610" cy="412" rx="70" ry="46" fill="none" stroke="#25282D" stroke-width="4" stroke-dasharray="4 10" stroke-linecap="round"/></g>'
cols = artery("M588 424 C596 384 616 352 638 324", 13, "art", "u1") + artery("M612 432 C650 402 690 362 706 318", 13, "art", "u2") + artery("M636 430 C702 420 752 372 772 326", 13, "art", "u3")
front = SVG("-110 30 1030 900", f"""
  {ext("pavsd", pa=22, front=roof + win + cols)}
  <path id="p1" fill="none" stroke="none" d="M588 424 C596 384 616 352 638 324 L420 310"/><path id="p2" fill="none" stroke="none" d="M612 432 C650 402 690 362 706 318 L860 336"/><path id="p3" fill="none" stroke="none" d="M636 430 C702 420 752 372 772 326 L860 338"/>
  <g id="l-w"><path class="lead" d="M560 400 L60 250"/><circle class="dot" cx="60" cy="250" r="5"/><text class="s" x="48" y="226" text-anchor="end">transverse sinus:</text><text class="s" x="48" y="258" text-anchor="end">its floor opened</text></g>
  <g id="l-u"><text class="good big" x="-96" y="850">Unifocalized</text><text class="s" x="-96" y="888">joined to the central</text><text class="s" x="-96" y="920">pulmonary arteries</text></g>
""")

save(329, "Pulmonary atresia with VSD and MAPCAs", "69.4", [
 Q("The question. Which is correct regarding the surgical technique for repair of pulmonary atresia with V S D and collaterals?",
   "Which is correct regarding **surgical technique** for repair of PA-VSD with MAPCAs?"),
 A("The correct answer is {reveal}C. {state}Opening the floor of the pericardial reflection in the transverse sinus gives the most direct route for the collaterals.",
   ["Collaterals are rerouted by opening the pleurae anterior to the phrenic nerves", "The native PAs should not be mobilized",
    "Opening the floor of the pericardial reflection in the transverse sinus: most direct route", "Collaterals should be controlled after instituting cardiopulmonary bypass",
    "The majority of the collaterals are unifocalized after cross-clamping"], 2,
   "Open the **floor of the transverse sinus**: the most direct avenue."),
 DIV,
 D("Behind the heart",
   "{c}The collaterals leave the descending aorta, behind the heart. {s}Each one is controlled before bypass starts, or the pump would flood the lungs.",
   back,
   [show("#l-c", "c", note="The collaterals arise from the descending aorta, behind the heart."), flow("#f1", at=0.3, until="s", count=3, dur=1.6, color="#FBF9F4", r=6), flow("#f3", at=0.5, until="s", count=3, dur=1.6, color="#FBF9F4", r=6),
    flow("#f2", at=0.7, until="s", count=3, dur=1.6, color="#FBF9F4", r=6), flow("#f4", at=0.9, until="s", count=3, dur=1.6, color="#FBF9F4", r=6),
    show(".snare", "s", stagger=0.12, pop=True, note="Controlled before bypass, to avoid flooding the lungs."), show("#l-s", at=0.8)],
   hidden=["#z1", "#z2", "#z3", "#z4", ".snare", "#l-c", "#l-s"]),
 D("The shortest way forward",
   "{w}Behind the great arteries lies the transverse sinus. The surgeon opens the floor of its pericardial reflection. {t}Through that window, each collateral comes forward by the shortest path, {u}and is sewn to the central pulmonary arteries, with the heart beating.",
   front,
   [show("#win", "w", dur=0.8, note="The floor of the pericardial reflection in the transverse sinus is opened."), show("#l-w", at=0.4), pulse("#win", at=1.6),
    show("#u1, #u2, #u3", "t", stagger=0.5, note="The most direct route from the back of the heart to the pulmonary arteries."),
    flow("#p1", "u", count=4, dur=1.6, color="#FBF9F4", r=6, note="Unifocalization: on bypass, heart beating, no cross-clamp."), flow("#p2", at=0.2, count=4, dur=1.6, color="#FBF9F4", r=6), flow("#p3", at=0.4, count=4, dur=1.6, color="#FBF9F4", r=6), show("#l-u", at=0.6)],
   hidden=["#win", "#u1", "#u2", "#u3", "#l-w", "#l-u"]),
 WN("{a}The pleurae are opened behind the phrenic nerves, not in front. {b}The native pulmonary arteries are fully mobilized. {d}Collaterals are controlled before bypass. {e}And most of the work is done with the heart beating, before any cross clamp.",
    [W("a", 0, "Pleurae opened **behind** the phrenic nerves"), W("b", 1, "Native PAs are **fully mobilized**"), W("d", 3, "Controlled **before** bypass"), W("e", 4, "Heart beating, **no cross-clamp**")]),
 R("Take home. {a}The collaterals come forward through the transverse sinus. {answer}Opening the floor of its pericardial reflection is the most direct avenue.",
   [("a", "From behind the heart, **through the transverse sinus**")],
   "C · **Open the floor of the transverse sinus**"),
])
