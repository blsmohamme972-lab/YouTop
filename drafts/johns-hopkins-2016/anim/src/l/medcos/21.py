from sb import *
from atlas import *
from parts import badge

BG = "#F3F0EA"
svg = SVG("100 30 1200 940", heart() + f"""
  <path id="vd" d="M459 500 C480 492 512 490 541 496 L524 560 C500 556 478 556 457 562 Z" fill="{MIX}"/>
  <path id="cusp" {LEAF} d="M560 486 C548 510 530 528 506 540 C526 516 540 500 548 484 Z"/>
  <path id="fai" d="M540 420 C548 470 560 520 590 600 C610 650 620 700 610 760" fill="none" stroke="none"/>
  <g id="co"><path d="M696 282 L724 300 L696 318 Z" fill="{BG}"/><path d="M792 282 L764 300 L792 318 Z" fill="{BG}"/></g>
  {tube("M650 252 C652 232 654 214 656 196", 26, "mix", "pda")}
  {lab("l-c", 860, 120, ["coarctation: in infants", "with large defects,", "repaired early"], (744, 300), "bad", frm=(854, 114))}
  {lab("l-a", 860, 520, ["an aortic cusp sags", "into the defect:", "regurgitation grows"], (530, 520), "bad", frm=(854, 514))}
  {badge("b-p", 860, 760, "PDA: ~1 in 4 failing infants", "#C0392B")}
""")

save(21, "What comes with a VSD", "21", [
 Q("The question. Which statements about ventricular septal defects are true?", "**VSDs**: which statements are true?"),
 A("The answers are {reveal}A, B and D. {state}Coarctation goes with large defects in young infants; aortic incompetence can develop and progress; and a ductus is present in a quarter of failing infants.",
   ["Coarctation: large defects, repair before 3 months", "Aortic incompetence can develop and progress", "In the US, doubly committed VSDs are the commonest with AI", "PDA in about a quarter of infants in failure"], [0, 1, 3],
   "**A, B, D**."),
 DIV,
 D("Company it keeps",
   "{v}A large ventricular septal defect seldom comes alone. {c}Coarctation goes with large defects, in infants who need repair within three months. {a}An aortic cusp can sag into the defect, and the aortic regurgitation grows over time. {p}And about one failing infant in four also has a patent ductus.",
   svg,
   [show("#vd", "v", pop=True),
    show("#co", "c", pop=True, note="Coarctation with a large VSD: early repair."), show("#l-c", at=0.3),
    show("#cusp", "a", dur=0.6, note="Cusp prolapse into the VSD: progressive AI."), show("#l-a", at=0.4), flow("#fai", at=0.8, count=6, dur=1.6, color="#C0392B", r=8),
    show("#pda", "p", dur=0.6, note="PDA in about a quarter of infants in failure."), pulse("#pda", at=0.6, times=2, scale=1.1), show("#b-p", at=0.4, pop=True)],
   hidden=["#vd", "#cusp", "#co", "#pda", "#l-c", "#l-a", "#b-p"]),
 WN("{c}In the United States, aortic insufficiency is seen most often with perimembranous defects. Doubly committed defects carry the highest risk, but are common mainly in Asian patients.",
    [W("c", "Doubly committed: commonest with AI in the US", "In the US, **perimembranous** defects are.")]),
 R("Take home. {a}Coarctation, a sagging cusp, and a duct. {answer}A, B and D.",
   [("a", "Coarctation, **aortic regurgitation**, PDA")],
   "A, B, D"),
])
