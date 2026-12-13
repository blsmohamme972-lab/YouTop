from sb import *
from atlas import *

GY, GH = 610, 230
svg = SVG("0 60 900 880", DEFS + f"""
  <g id="mit"><path d="M320 640 C380 716 520 716 580 640 C560 790 340 790 320 640 Z" fill="#EDE1C6" stroke="#A8935F" stroke-width="3.5"/></g>
  <g id="rg">{root_top(450, 440, 190)}</g>
  <path id="inc" d="M450 596 L450 716" fill="none" stroke="#25282D" stroke-width="6" stroke-dasharray="10 9"/>
  <g id="patch"><path {PATCH} d="M450 560 C404 610 410 700 450 742 C490 700 496 610 450 560 Z"/><path {STITCH} d="M450 578 C420 620 424 690 450 724 C476 690 480 620 450 578"/></g>
  <path id="konno" d="M478 262 L506 180" fill="none" stroke="#767D86" stroke-width="6" stroke-dasharray="10 9"/>
  {gauge("gg", 60, GY, 84, GH, "#C97868", "gradient", 0.2)}
  {lab("l-s", 40, 110, ["Annulus 19 mm, in a 100-kg young man"], cls="")}
  {lab("l-m", 40, 110, ["A 19-mm valve: severe mismatch,", "a high gradient for life"], cls="bad")}
  {lab("l-p", 40, 110, ["Posterior enlargement:", "a patch widens the annulus"], cls="good")}
  {lab("l-z", 620, 720, ["one or two", "sizes larger"], (470, 690), "good", frm=(612, 716))}
  {lab("l-mv", 600, 820, ["mitral valve", "(behind)"], (540, 730), "s", frm=(596, 800), lh=30)}
  {lab("l-k", 524, 196, ["Konno (in front):", "for a tunnel"], cls="s", lh=30)}
""")

save(374, "Aortic valve replacement", "78.5", [
 Q("The question. A hundred-kilogram, eighteen-year-old male is having an aortic valve replacement. The annulus sizes to nineteen millimetres. What is the most reasonable next step?",
   "The annulus sizes to **19 mm**. The most reasonable next step?", facts=["100 kg, 18 years, active", "Aortic valve replacement", "Annulus: 19 mm"]),
 A("The correct answer is {reveal}B. {state}Perform a posterior annular enlarging procedure, and re-size the annulus.",
   ["Implant a 19-mm prosthesis and separate from cardiopulmonary bypass", "Perform a posterior annular enlarging procedure and re-size the annulus",
    "Recannulate both vena cavae and perform a Konno aortoventriculoplasty", "Implant a 21-mm prosthesis in the supra-annular position"], 1,
   "Small annulus, big patient: **enlarge it posteriorly**."),
 DIV,
 D("Room for a bigger valve",
   "{s}This is the aortic root from above. Nineteen millimetres is a child's size, in a large, active young man. {m}A nineteen-millimetre prosthesis would mean severe mismatch: a high gradient, and poor long-term results. {p}So the root is opened at the back, towards the mitral valve, and a patch is sewn in. The annulus gains one or two valve sizes. {k}The Konno operation opens the septum in front. It is kept for tunnel-like narrowing.",
   svg,
   [show("#l-s", "s", note="Aortic root from above: anterior is up, the mitral valve lies behind."), show("#l-mv", at=1.2),
    to("#ggf", "m", attr=gset(GY, GH, 0.92), dur=1.4, note="Patient-prosthesis mismatch: too small a valve for the body."), to("#ggf", at=0.6, fill="#E8472A", dur=0.5), hide("#l-s", dur=0.2), show("#l-m", at=0.3),
    drw("#inc", "p", dur=0.6, note="Nicks or Manouguian: the incision runs back into the aortomitral curtain."), show("#patch", at=1.6, pop=True), hide("#inc", at=1.6, dur=0.2),
    to("#rg", at=1.8, scale=1.1, svgOrigin="450 440", dur=1.2), to("#ggf", at=2.4, attr=gset(GY, GH, 0.25), dur=1.2), to("#ggf", at=2.4, fill="#2F7D5B", dur=0.6), hide("#l-m", dur=0.2), show("#l-p", at=0.3), show("#l-z", at=3.0), hide("#l-mv", dur=0.2),
    show("#konno", "k", dur=0.5, note="Konno aortoventriculoplasty: for severe tunnel or annular hypoplasia."), show("#l-k", at=0.4)],
   hidden=["#inc", "#patch", "#konno", "#l-s", "#l-m", "#l-p", "#l-z", "#l-mv", "#l-k"]),
 WN("Why not the others? {a}A nineteen means severe mismatch. {c}A Konno is more than this annulus needs. {d}And a twenty-one, even above the annulus, is still small for him.",
    [W("a", "A · implant a 19-mm valve", "severe **mismatch**"), W("c", "C · Konno", "for **tunnel** hypoplasia"), W("d", "D · 21-mm supra-annular", "still **too small**")]),
 R("Take home. {a}Do not accept a child's valve in a large adult. {answer}Perform a posterior annular enlarging procedure and re-size the annulus.",
   [("a", "Posterior patch: **one or two sizes** more")],
   "B · **Posterior annular enlargement**"),
])
