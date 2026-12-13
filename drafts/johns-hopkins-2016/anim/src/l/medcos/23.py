from sb import *
from atlas import *
from h4 import h4
from parts import badge

WAV = "".join(f'<path d="M{700 + k * 24} 800 C{720 + k * 24} 820 {720 + k * 24} 856 {700 + k * 24} 876" fill="none" stroke="#2D6CB0" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
svg = SVG("-200 30 1480 900", h4() + f"""
  <path id="fm" d="M680 330 C660 400 640 460 630 520 C620 580 640 660 680 740" fill="none" stroke="none"/>
  <g id="mur">{WAV}</g>
  {badge("b-s", -180, 40, "closes by itself in 25–50%", "#2F7D5B")}
  {badge("b-t", 560, 40, "large: fast breathing, poor growth", "#C0392B")}
  {lab("l-m", 870, 560, ["extra flow across the", "mitral valve: a mid-", "diastolic rumble at", "the apex"], (680, 820), "hl")}
""")

save(23, "The course of a VSD", "23", [
 Q("The question. Which statements about ventricular septal defects are correct?", "**VSDs**: which statements are correct?"),
 A("The answers are {reveal}A, B and D. {state}Many close by themselves; large ones cause fast breathing and failure to thrive; and they can give a mid-diastolic murmur at the apex.",
   ["Spontaneous closure in 25-50%", "Tachypnoea and failure to thrive", "Normal PVR with a left-to-right shunt: Eisenmenger", "Mid-diastolic murmur at the apex"], [0, 1, 3],
   "**A, B, D**."),
 DIV,
 D("Closing, flooding, rumbling",
   "{s}Many defects shrink and close by themselves: in a quarter to a half of children. {t}A large defect floods the lungs. The infant breathes fast, feeds poorly, and fails to thrive. {m}The extra blood returns across the mitral valve, and gives a mid-diastolic rumble at the apex.",
   svg,
   [show("#h-vsd", "s", pop=True), to("#h-vsd", at=0.6, scaleY=0.05, svgOrigin="501 558", dur=1.4, note="Spontaneous closure in 25-50%."), show("#b-s", at=0.8, pop=True),
    to("#h-vsd", "t", scaleY=1, svgOrigin="501 558", dur=0.6), show("#b-t", at=0.6, pop=True, note="Large VSD: tachypnoea, failure to thrive."),
    flow("#fm", "m", count=7, dur=1.6, color="#C0392B", r=8, note="Increased mitral flow: apical mid-diastolic murmur."), show("#mur", at=0.6, dur=0.4), pulse("#mur", at=0.9, times=3, scale=1.1), show("#l-m", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#mur", "#b-s", "#b-t", "#l-m"]),
 WN("{c}Eisenmenger's complex is the opposite: resistance so high that the shunt reverses, right to left.",
    [W("c", "Normal PVR with left-to-right shunt", "Eisenmenger is **high PVR, reversed** shunt.")]),
 R("Take home. {a}Many close; big ones flood the lungs and rumble at the apex. {answer}A, B and D.",
   [("a", "Closes in **25–50%**")],
   "A, B, D"),
])
