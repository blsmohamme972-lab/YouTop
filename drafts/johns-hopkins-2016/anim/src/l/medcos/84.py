from sb import *
from atlas import *
from h4 import h4

svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="my"><path d="M516 350 C540 350 560 360 570 380" fill="none" stroke="#8C6A48" stroke-width="6"/>
    <path d="M560 380 C600 350 680 360 700 400 C716 440 690 480 650 486 C610 492 570 470 560 440 C552 420 552 396 560 380 Z" fill="#E8D4A8" stroke="#9A7A44" stroke-width="4"/>
    <circle cx="620" cy="420" r="9" fill="#F4E6C4"/><circle cx="660" cy="450" r="7" fill="#F4E6C4"/></g>
  <path id="emb" d="M650 486 C700 560 740 640 760 720" fill="none" stroke="none"/>
  {lab("l-s", 870, 120, ["one stalk, near the", "fossa ovalis, in the", "left atrium"], (530, 352), "good")}
  {lab("l-c", 870, 500, ["it grows into the", "cavity: it can block", "the mitral valve"], (640, 486), "good")}
  {lab("l-e", 870, 720, ["fragments embolize"], (740, 680), "bad")}
""")

save(84, "Left atrial myxoma", "84", [
 Q("The question. Which statements about left atrial myxoma are true?", "**Left atrial myxoma**: which are true?"),
 A("The answers are {reveal}A, C and D. {state}The commonest primary cardiac tumour, it can mimic collagen disease, and it grows into the cavity.",
   ["Most common primary cardiac tumour", "Best diagnosed by catheterization", "Can mimic collagen vascular disease", "Intracavitary growth", "Multicentric origin"], [0, 2, 3], "**A, C, D**."),
 DIV,
 D("A tumour on a stalk",
   "{s}Myxoma is the most common primary tumour of the heart. Most arise in the left atrium, from a single stalk near the fossa ovalis. {c}It grows into the cavity, and can swing into the mitral valve and block it. {e}Fragments can break off and embolize.",
   svg,
   [show("#my", "s", dur=0.8, note="Left atrial myxoma on a stalk."), show("#l-s", at=0.6),
    to("#my", "c", y=70, dur=0.8, repeat=3, yoyo=True, note="Intracavitary: prolapses into the mitral valve."), show("#l-c", at=0.6),
    flow("#emb", "e", count=3, dur=1.4, color="#C3952E", r=10, note="Embolization."), show("#l-e", at=0.6)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#my", "#l-s", "#l-c", "#l-e"]),
 CMP("Mimic and diagnosis",
   "{m}Fever, weight loss, joint pains and a raised sedimentation rate can mimic collagen vascular disease. {d}The diagnosis is made by echocardiography; catheterization can dislodge the tumour. And its origin is single, not multicentric.",
   SIDE("m", "It can mimic", "", ["Fever, weight loss", "Arthralgia", "Raised ESR"]),
   SIDE("d", "Diagnose it", "good", ["Echocardiography", "Not catheterization", "Single stalk"])),
 R("Take home. {a}Commonest, on a stalk, into the cavity, a great mimic. {answer}A, C and D.",
   [("a", "Myxoma: **echo** for diagnosis")],
   "A, C, D"),
])
