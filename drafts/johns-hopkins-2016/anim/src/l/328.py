from sb import *
from atlas import *

CATH = 'fill="none" stroke="#25282D" stroke-width="5" stroke-linecap="round"'
svg1 = SVG("-130 120 1000 800", f"""
  {mapcas()}
  <path id="cath" {CATH} d="M506 900 L506 450 C506 428 494 420 476 422"/>
  <circle id="sten" cx="628" cy="466" r="20" fill="none" stroke="#E8472A" stroke-width="5"/>
  <g id="l-c"><path class="lead" d="M296 512 L150 420"/><circle class="dot" cx="150" cy="420" r="5"/><text class="s" x="138" y="396" text-anchor="end">each collateral:</text><text class="s" x="138" y="428" text-anchor="end">origin, course</text></g>
  <g id="l-st"><path class="lead" d="M642 450 L756 270"/><circle class="dot" cx="756" cy="270" r="5"/><text class="s" x="730" y="250">narrowing</text></g>
  <g id="l-z"><text class="good big" x="-116" y="850">Which segments it feeds</text></g>
  <g id="l-p"><text class="good big" x="-116" y="850">Pressures</text><text class="s" x="-116" y="888">collaterals, right ventricle</text></g>
""")
BACK = "M330 572 C296 540 316 440 384 388 C420 344 464 330 500 350 C536 330 580 344 616 388"
svg2 = SVG("-130 120 1000 800", f"""
  {mapcas(coll=False).replace('<g id="tpa">', '<g id="tpa" style="opacity:.28">')}
  <g id="vein">{tube("M300 566 C350 586 400 580 452 600", 18, "neu", cap="round", dx=-3, dy=-3)}</g>
  <path id="cath" {CATH} d="M470 900 C470 720 468 640 452 602 C420 584 370 588 334 572"/>
  <path id="back" fill="none" stroke="none" d="{BACK}"/>
  <g id="l-v"><path class="lead" d="M300 590 L150 660"/><circle class="dot" cx="150" cy="660" r="5"/><text class="s" x="138" y="668" text-anchor="end">pulmonary vein</text></g>
  <g id="l-h"><text class="bad big" x="-116" y="850">Hidden: they do not fill</text></g>
  <g id="l-w"><text class="good big" x="-116" y="850">Venous wedge angiography</text><text class="s" x="-116" y="888">contrast pushed backwards</text></g>
""")

save(328, "Pulmonary atresia with VSD and MAPCAs", "69.3", [
 Q("The question. Which is not required during cardiac catheterization before repair of pulmonary atresia with V S D and collaterals?",
   "Which is **not required** at catheterization before repair of **PA-VSD with MAPCAs**?"),
 A("The correct answer is {reveal}E: selective coronary angiography. {state}The coronary arteries are usually normal.",
   ["Delineation of true PA anatomy", "RV pressures", "Assessment of collateral distribution", "Venous wedge angiography", "Selective coronary angiography"], 4,
   "**Selective coronary angiography** is not required."),
 DIV,
 D("Chart every collateral",
   "{c}Each collateral is injected in turn: where it starts, how it runs, {n}where it narrows, {z}and which lung segments it feeds. {r}Pressures are measured too, in the collaterals and in the right ventricle.",
   svg1,
   [drw("#cath", "c", dur=1.2, note="Every collateral: origin, course, stenoses."), flow("#f1", at=1.2, until="n", count=4, dur=1.4, color="#FBF9F4", r=6), show("#l-c", at=1.0),
    show("#sten", "n", pop=True), pulse("#sten", at=0.4), show("#l-st", at=0.2), flow("#f3", at=0.2, until="z", count=4, dur=1.4, color="#FBF9F4", r=6),
    show("#z1, #z3, #z2, #z4", "z", stagger=0.3, note="And the lung segments each one supplies."), flow("#f2", at=0.4, until="r", count=3, dur=1.4, color="#FBF9F4", r=6), flow("#f4", at=0.6, until="r", count=3, dur=1.4, color="#FBF9F4", r=6), show("#l-z", at=0.6),
    hide("#l-z", "r", dur=0.3), show("#l-p", at=0.3, note="Pressures in the collaterals and the right ventricle.")],
   hidden=["#cath", "#sten", "#z1", "#z2", "#z3", "#z4", "#l-c", "#l-st", "#l-z", "#l-p"]),
 D("Lighting the hidden arteries",
   "{h}The true pulmonary arteries must be shown, but sometimes they do not fill. {w}Then a catheter is wedged in a pulmonary vein, and contrast is pushed backwards, through the capillaries, into the arteries. {s}They light up.",
   svg2,
   [show("#l-h", "h", note="The true pulmonary arteries may not fill from the aorta."),
    hide("#l-h", "w", dur=0.3), show("#vein", note="Pulmonary venous wedge angiography."), show("#l-v", at=0.3), drw("#cath", at=0.5, dur=1.4), show("#l-w", at=0.8),
    flow("#back", at=2.2, count=7, dur=2.4, color="#FBF9F4", r=7),
    to("#tpa", "s", opacity=1, dur=0.6, note="The true pulmonary arteries appear."), to("#tpa .body", at=0.2, stroke="#FBF9F4", dur=0.8), pulse("#tpa", at=0.9)],
   hidden=["#vein", "#cath", "#l-v", "#l-h", "#l-w"]),
 P("And the coronaries?",
   "{a}The coronary arteries are usually normal. {b}The aortogram and the echo show them well enough.",
   [I("a", "Coronary arteries: **usually normal**"), I("b", "Seen well enough on the **aortogram** and by **echo**")]),
 R("Take home. {a}Chart the true arteries, every collateral and the pressures. {answer}Selective coronary angiography is not required.",
   [("a", "True PAs, **every collateral**, pressures, wedge angiography")],
   "E · **No selective coronary angiography**"),
])
