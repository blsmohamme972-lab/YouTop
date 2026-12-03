from sb import *

nod = "".join(f'<circle class="nod" cx="{x}" cy="{y}" r="{r}" fill="#F3E9D2" stroke="#FFFFFF" stroke-width="3"/>'
              for x, y, r in [(393, 520, 36), (592, 474, 30), (196, 500, 26), (452, 706, 24), (300, 610, 22)])
svg = SVG("60 90 800 780", f"""
  <path class="muscle" d="M170 140 C100 220 96 420 190 590 C262 706 372 770 398 780 C470 762 590 690 630 530 C664 380 610 210 520 158 C430 110 260 104 170 140 Z"/>
  <ellipse cx="250" cy="262" rx="88" ry="80" class="cavity"/><ellipse cx="482" cy="252" rx="92" ry="76" class="cavity"/>
  <path class="cavity" d="M196 396 C200 500 280 640 372 716 C366 600 364 480 362 396 Z"/>
  <path class="cavity" d="M424 396 C424 500 428 620 424 716 C500 676 574 556 584 396 Z"/>
  <text class="mono" x="250" y="270" text-anchor="middle">RA</text><text class="mono" x="482" y="260" text-anchor="middle">LA</text>
  <text class="mono" x="278" y="470" text-anchor="middle">RV</text><text class="mono" x="500" y="470" text-anchor="middle">LV</text>
  {nod}
  <g id="l-rh"><text class="hl" x="700" y="330">Several</text><text class="hl" x="700" y="366">nodules</text><text class="s" x="700" y="400" style="font-size:24px">in the walls</text><path class="lead hl" d="M694 350 L624 462"/></g>
  <g id="l-ts"><rect class="panel" x="672" y="470" width="180" height="98" rx="16"/><text class="sky" x="762" y="512" text-anchor="middle" style="font-size:28px">Tuberous</text><text class="sky" x="762" y="546" text-anchor="middle" style="font-size:28px">sclerosis</text></g>
  <!-- the years -->
  <path class="axis" d="M150 826 L770 826"/>
  <g class="thin"><path d="M150 816 L150 836"/><path d="M400 816 L400 836"/><path d="M770 816 L770 836"/></g>
  <text class="s" x="150" y="866" text-anchor="middle" style="font-size:24px">birth</text><text class="s" x="400" y="866" text-anchor="middle" style="font-size:24px">1 year</text><text class="s" x="770" y="866" text-anchor="middle" style="font-size:24px">4 years</text>
  <circle id="age" cx="150" cy="826" r="13" fill="#FFD166"/>
  <g id="l-gone"><text class="good" x="700" y="330">They</text><text class="good" x="700" y="366">regress</text></g>
""")

save(236, "Cardiac tumours", "48.1", [
 Q("The question. The primary treatment of which of these tumours does not involve surgical excision?",
   "The primary treatment of which of the following tumors does **not** involve **surgical excision**?"),
 A("The correct answer is {reveal}C: rhabdomyoma. {state}Rhabdomyomas regress on their own, so they are observed.",
   ["Myxoma", "Papillary fibroelastoma", "Rhabdomyoma", "Liposarcoma", "Rhabdomyosarcoma"], 2,
   "**Rhabdomyoma** is observed, not excised: most regress in early childhood."),
 DIV,
 D("A tumour that goes away",
   "{many}Rhabdomyomas are the commonest heart tumours of infancy: several nodules, buried in the ventricular walls and the septum. {ts}Most of these children have tuberous sclerosis. {shrink}Left alone, the tumours shrink during the first years of life, {gone}and most disappear. {op}Surgery is kept for the few that obstruct flow or cause dangerous arrhythmias.",
   svg,
   [show(".nod", "many", pop=True, stagger=0.15, note="The commonest heart tumour of infancy: several nodules in the walls."), show("#l-rh", at=0.6),
    show("#l-ts", "ts", pop=True, note="Most of these children have tuberous sclerosis."),
    to("#age", "shrink", attr={"cx": 400}, dur=1.8, ease="none", note="Left alone, they shrink in the first years of life."),
    to(".nod", scale=0.55, transformOrigin="50% 50%", dur=1.8), hide("#l-rh", dur=0.3),
    to("#age", "gone", attr={"cx": 770}, dur=1.6, ease="none", note="Most disappear."), to(".nod", scale=0, opacity=0, transformOrigin="50% 50%", dur=1.6),
    show("#l-gone", at=0.9),
    pulse("#l-gone", "op", times=1, scale=1.04, note="Surgery only for obstruction, or arrhythmia that cannot be controlled.")]),
 F("On echo", "{a}On echo they are bright masses, {b}here in both ventricles.",
   "lib:images/mavroudis-pediatric/fig-40.3.jpg", "Mavroudis, Pediatric Cardiac Surgery, Fig. 40.3",
   [M("ring", "a", x=0.63, y=0.42, r=0.055, label="Rhabdomyoma", tone="hl", side="top", keep=True),
    M("ring", "b", x=0.59, y=0.635, r=0.06, label="Another, in the left ventricle", tone="hl", side="bottom")]),
 TB("The other tumours",
    "{m}A myxoma is excised promptly. {p}So is a papillary fibroelastoma, because it embolises. {s}Sarcomas are resected when possible. {r}Only the rhabdomyoma is watched.",
    ["Tumour", "Treatment"],
    [ROW(["Myxoma", "Prompt excision"], "m"), ROW(["Papillary fibroelastoma", "Excision: it embolises"], "p"),
     ROW(["Sarcomas", "Resection when possible"], "s"), ROW(["Rhabdomyoma", "Observation: it regresses"], "r", True)]),
 R("Take home. {a}Multiple tumours in an infant with tuberous sclerosis: wait, they regress. {answer}Rhabdomyoma is not treated by excision.",
   [("a", "Multiple tumours, an infant, **tuberous sclerosis:** wait")],
   "C · **Rhabdomyoma**"),
])
