from sb import *
from atlas import *

EL = lambda cx, cy, rx, ry: f"M{cx - rx} {cy} A{rx} {ry} 0 1 0 {cx + rx} {cy} A{rx} {ry} 0 1 0 {cx - rx} {cy} Z"
LN = 'fill="none" stroke="#8C7A46" stroke-width="6" stroke-linecap="round"'
TRI = 'fill="#E6B94F" stroke="#9A7420" stroke-width="4" stroke-linejoin="round"'
svg = SVG("0 40 1000 880", DEFS + f"""
  <g id="pv">{wall3(EL(690, 170, 100, 100), "ven", "#F1E6CB", "", 18)}<path d="M690 170 L690 80 M690 170 L612 216 M690 170 L768 216" {LN}/></g>
  <g id="tv">{wall3(EL(250, 640, 170, 150), "ven", "#F1E6CB", "", 18)}<path d="M250 640 L250 500 M250 640 L130 720 M250 640 L380 720" {LN}/></g>
  <g id="mv">{wall3(EL(650, 680, 190, 140), "art", "#F1E6CB", "", 18)}<path d="M500 690 C560 760 740 760 800 690" {LN}/></g>
  {root_top(470, 380, 150, cor=False)}
  <path id="cur" d="M420 520 C480 548 560 548 630 510" fill="none" stroke="#E6B94F" stroke-width="16" stroke-linecap="round"/>
  <g id="tgr"><path d="M380 500 L452 520 L420 590 Z" {TRI}/></g><g id="tgl"><path d="M600 490 L672 500 L640 560 Z" {TRI}/></g>
  {lab("l-ao", 30, 250, ["aortic valve"], (380, 330), "s", frm=(180, 256))}
  {lab("l-pv", 820, 330, ["pulmonary"], (760, 240), "s", frm=(840, 304))}
  {lab("l-tv", 30, 860, ["tricuspid"], (160, 740), "s", frm=(90, 836))}
  {lab("l-mv", 760, 880, ["mitral"], (760, 780), "s", frm=(790, 852))}
  {lab("l-l", 760, 430, ["left fibrous", "trigone"], (650, 510), "hl", frm=(756, 440))}
  {lab("l-r", 30, 130, ["Right trigone:", "part of the central", "fibrous body"], (410, 530), "hl", frm=(120, 220))}
""")

save(166, "Mitral valve anatomy", "34.1", [
 Q("The question. Which of the following is true regarding mitral valve anatomy?",
   "Which is true regarding **mitral valve anatomy**?"),
 A("The correct answer is {reveal}A. {state}The right fibrous trigone is part of the central fibrous body of the heart.",
   ["The right fibrous trigone is part of the central fibrous body of the heart", "The highest point of the annulus is at the commissures", "The annulus increases in size during early systole",
    "The posteromedial papillary muscle typically has one major head", "Second-order chordae prevent leaflet prolapse"], 0,
   "The **right fibrous trigone** belongs to the **central fibrous body**."),
 DIV,
 D("The skeleton of the heart",
   "{s}Seen from above, with the atria removed, the four valves sit in one fibrous skeleton. {c}The aortic and mitral valves share a fibrous curtain. {t}At each end of it lies a dense triangle: a fibrous trigone. They anchor the anterior mitral leaflet and the aortic valve. {r}The right one, together with the membranous septum, forms the central fibrous body: the keystone of the heart.",
   svg,
   [show("#l-ao", "s", note="The four valves in the fibrous skeleton, seen from above."), show("#l-pv", at=0.3), show("#l-tv", at=0.6), show("#l-mv", at=0.9),
    drw("#cur", "c", dur=1.4, note="Aortic and mitral valves share a fibrous curtain."),
    show("#tgl", "t", pop=True, note="The left and right fibrous trigones anchor the anterior mitral leaflet."), show("#tgr", at=0.5, pop=True), show("#l-l", at=0.3), hide("#l-ao", dur=0.2),
    pulse("#tgr", "r", times=3, scale=1.3, note="Right trigone + membranous septum = the central fibrous body."), show("#l-r", at=0.3)],
   hidden=["#tgr", "#tgl", "#l-ao", "#l-pv", "#l-tv", "#l-mv", "#l-l", "#l-r"]),
 WN("Why not the others? {b}The annulus is a saddle: highest at its front and back, lowest at the commissures. {c}It gets smaller in systole. {d}The anterolateral muscle has one head; the posteromedial, several. {e}First-order chordae prevent prolapse.",
    [W("b", "B · highest at the commissures", "**lowest** there: a saddle"), W("c", "C · larger in systole", "it gets **smaller**"), W("d", "D · posteromedial: one head", "it has **several**"), W("e", "E · second-order chordae", "**first-order** chordae prevent prolapse")]),
 R("Take home. {a}Two trigones anchor the aortic and mitral valves. {answer}The right fibrous trigone is part of the central fibrous body.",
   [("a", "Right trigone + membranous septum")],
   "A · **Right trigone: central fibrous body**"),
])
