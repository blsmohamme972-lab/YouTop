from sb import *
from atlas import *
from h4 import h4
from parts import lv_long, LVN

h = SVG("-200 30 1480 900", h4() + f"""
  <path id="ann" d="M214 470 L466 470" stroke="#4E545B" stroke-width="8" stroke-linecap="round"/>
  <path id="ftr" d="M340 620 C336 560 330 500 320 440 C310 380 300 330 300 300" fill="none" stroke="none"/>
  {lab("l-a", 130, 640, ["left-sided disease and", "pulmonary hypertension", "stretch the annulus"], (300, 470), "bad", anchor="end")}
  {lab("l-l", 130, 200, ["the leaflets are normal:", "the leak is functional"], (260, 520), "", anchor="end")}
""")
m = SVG("100 40 1200 960", lv_long(LVN) + f"""
  <g id="pr"><ellipse cx="450" cy="300" rx="150" ry="26" fill="#565A61" stroke="#2C2F34" stroke-width="5"/></g>
  {lab("l-c", 800, 300, ["the chordae are kept", "under the new valve"], (450, 560), "good")}
  {lab("l-s", 800, 560, ["they hold the ventricle's", "shape and function"], cls="good")}
""")

save(73, "Two statements that are false", "73", [
 Q("The question. Which statements about valve disease are not true?", "Which are **not** true?"),
 A("The answers are {reveal}C and D. {state}Tricuspid regurgitation is mostly functional, and mitral replacement need not remove the chordae.",
   ["Surgery improves survival in severe symptomatic mitral disease", "LV dilatation with class I-II failure: operate for MR", "TR mostly from abnormal leaflets", "Mitral replacement must resect leaflets and chordae"], [2, 3],
   "**C** and **D** are false."),
 DIV,
 D("A stretched ring, not bad leaflets",
   "{l}Tricuspid regurgitation is usually functional: the leaflets themselves are normal. {a}Left-sided disease and pulmonary hypertension dilate the right ventricle and stretch the annulus, so the leaflets no longer meet.",
   h,
   [flow("#ftr", "l", count=6, dur=1.6, color="#2D6CB0", r=8, note="Functional tricuspid regurgitation."), show("#l-l", at=0.4),
    to("#ann", "a", scale=1.15, svgOrigin="340 470", dur=1.0, repeat=1, yoyo=True, note="Annular dilatation, not leaflet disease."), show("#l-a", at=0.5)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#l-a", "#l-l"]),
 D("Keep the chords",
   "{c}A mitral replacement does not need to remove the chordae. {s}Keeping them under the new valve holds the ventricle's shape, and protects its function.",
   m,
   [show("#pr", "c", dur=0.6, note="Chordal-sparing mitral replacement."), pulse("#ca", at=0.6, times=2, scale=1.04), show("#l-c", at=0.6),
    to("#lc", "s", scale=0.92, svgOrigin="450 500", dur=0.6, repeat=3, yoyo=True, note="Preserved chordae support LV function."), show("#l-s", at=0.4)],
   hidden=["#pr", "#l-c", "#l-s"]),
 R("Take home. {a}Statements A and B are true: surgery helps severe symptomatic mitral disease, and a dilating ventricle is a reason to operate even with mild symptoms. C and D are not. {answer}C and D.",
   [("a", "TR: **functional**; chordae: **kept**")],
   "C, D · **not true**"),
])
