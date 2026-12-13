from sb import *
from atlas import *

MD = 'class="muscle-dark"'
CH = 'fill="none" stroke="#8C7A4E" stroke-width="3.5" stroke-linecap="round"'
FLAIL = "M592 448 C604 420 624 392 652 372 C636 398 622 424 608 448 Z"
svg = SVG("-170 40 1100 920", heart() + f"""
  <path {MD} d="M690 668 C672 650 650 632 640 612 C640 660 644 706 656 744 Z"/><path {CH} d="M640 612 L664 534"/>
  <path id="base" {MD} d="M606 766 C612 780 616 794 618 806 L578 842 C578 818 582 792 586 770 Z"/>
  <path id="c1" {CH} d="M594 718 L634 552"/><path id="c2" {CH} d="M594 718 L622 520"/>
  <g id="head"><path id="hd" {MD} d="M594 716 C598 736 602 752 606 766 L586 770 C588 750 590 734 594 716 Z"/></g>
  <path id="jet" d="M610 760 C612 640 630 520 640 440 C646 380 660 340 700 322" fill="none" stroke="none"/>
  {lab("l-i", -150, 130, ["Day 7: a papillary", "muscle is dead"], (598, 800), "", frm=(60, 180))}
  {lab("l-r", -150, 130, ["It tears: the", "leaflet flails"], (640, 400), "bad", frm=(60, 180))}
  {lab("l-m", -150, 620, ["torrential mitral", "regurgitation:", "pulmonary oedema"], cls="bad")}
  {lab("l-q", -150, 780, ["pressures equalize:", "a soft murmur"], cls="hl")}
  {lab("l-p", -150, 130, ["Posteromedial muscle:", "a single blood supply"], (598, 810), "", frm=(60, 180))}
""")

save(152, "Complications of myocardial infarction", "31.2", [
 Q("The question. A 45 year old man, 7 days after an ST elevation infarction, has severe dyspnea. His chest X-ray shows severe bilateral pulmonary edema, and he has a mild holosystolic murmur. Which complication is most likely?",
   "Day 7 after MI: **severe pulmonary edema**, a **mild** holosystolic murmur. Most likely:"),
 A("The correct answer is {reveal}A. {state}Papillary muscle rupture.",
   ["PM rupture", "VSR", "Ventricular free wall rupture", "Ventricular aneurysm", "Ventricular dysfunction due to myocardial stunning"], 0,
   "Sudden pulmonary edema, soft murmur: **papillary muscle rupture**."),
 DIV,
 D("The pillar snaps",
   "{i}About a week after the infarction, a dead papillary muscle gives way. {r}Its head tears off, and the mitral leaflet it held flails back into the atrium. {m}Blood pours backwards with every beat. The lungs flood at once. {q}The atrium and the ventricle quickly reach the same pressure, so the murmur is soft, or even absent. {p}It is usually the posteromedial muscle, because it has a single blood supply.",
   svg,
   [to("#hd, #base", "i", fill="#6C7186", dur=1.0, note="A week after infarction: a necrotic papillary muscle."), show("#l-i", at=0.2),
    to("#head", "r", x=52, y=-332, dur=0.7, ease="power2.in", note="The muscle ruptures and the mitral leaflet flails."), to("#mva", attr={"d": FLAIL}, dur=0.7, ease="power2.in"),
    to("#c1", attr={"d": "M646 386 L652 372"}, dur=0.7, ease="power2.in"), to("#c2", attr={"d": "M646 386 L628 402"}, dur=0.7, ease="power2.in"), hide("#l-i", dur=0.2), show("#l-r", at=0.6),
    flow("#jet", "m", until="p", count=7, dur=1.1, color="#C0392B", r=9, note="Acute severe mitral regurgitation: sudden pulmonary oedema."), to("#la", at=0.4, scale=1.07, svgOrigin="670 370", dur=1.0), show("#l-m", at=0.5),
    show("#l-q", "q", note="Left atrial and ventricular pressures equalize quickly: the murmur is soft or absent."),
    hide("#l-r", "p", dur=0.2), show("#l-p", at=0.2, note="Usually the posteromedial papillary muscle: a single blood supply."), pulse("#base", at=0.4, times=2, scale=1.15)],
   hidden=["#pm", "#l-i", "#l-r", "#l-m", "#l-q", "#l-p"]),
 CMP("Not a septal rupture",
     "{a}Papillary muscle rupture: flooded lungs, with a soft murmur. {b}A septal rupture makes a hole between the ventricles: usually a loud murmur, with a thrill.",
     SIDE("a", "Papillary muscle rupture", "hl", ["Sudden pulmonary oedema", "Soft or absent murmur"]),
     SIDE("b", "Septal rupture", "sky", ["Loud murmur, with a thrill", "A shunt, left to right"])),
 R("Take home. {a}A week after infarction, flooded lungs and a quiet murmur. {answer}Papillary muscle rupture.",
   [("a", "Flooded lungs + **quiet murmur**")],
   "A · **Papillary muscle rupture**"),
])
