from sb import *
from atlas import *

svg = SVG("0 60 1000 990", DEFS + person(330, 520, "fa", "mix", 260) + person(560, 520, "mo", "neu", 200) + f"""
  <path id="lines" d="M330 560 L560 560 M445 560 L445 610 M180 610 L740 610 M180 610 L180 640 M360 610 L360 640 M540 610 L540 640 M720 610 L720 640" fill="none" stroke="#8F8A80" stroke-width="5"/>
  <g id="kids">{person(180, 900, "c1", "mix", 250)}{person(360, 900, "c2", "neu", 190)}{person(540, 900, "c3", "mix", 250)}{person(720, 900, "c4", "neu", 190)}</g>
  <g id="chr"><rect x="840" y="160" width="56" height="400" rx="28" fill="#DDD8CF" stroke="#8F8A80" stroke-width="4"/><rect x="840" y="300" width="56" height="20" fill="#8F8A80"/><rect x="840" y="400" width="56" height="34" fill="#C0392B"/>
   <text class="s" x="868" y="600" text-anchor="middle">chromosome 15</text><text class="bad" x="910" y="424">FBN1</text></g>
  {lab("l-d", 40, 120, ["Autosomal dominant:", "one parent is enough,", "1 in 2 children"], cls="hl")}
  {lab("l-p", 40, 120, ["Fully penetrant:", "every carrier", "has the disease"], cls="good")}
  {lab("l-g", 40, 1000, ["fibrillin-1 holds the lens and scaffolds the aortic elastin"], cls="")}
""")

save(43, "Marfan syndrome", "43", [
 Q("The question. Which statement about Marfan syndrome is correct?",
   "Which statement about **Marfan syndrome** is correct?"),
 A("The correct answer is {reveal}D. {state}Marfan syndrome is fully penetrant.",
   ["It is transmitted as an autosomal recessive trait", "It results from mutations in the fibrillin-2 gene", "The mutated gene is on chromosome 13",
    "Marfan syndrome is fully penetrant", "VEGF signalling may be the final common pathway"], 3,
   "Marfan syndrome is **fully penetrant**."),
 DIV,
 D("One parent is enough",
   "{d}Marfan syndrome is autosomal dominant. One affected parent is enough, and each child has a one in two chance. {p}It is fully penetrant: everyone who carries the mutation has the disease, though its features vary, even within a family. {g}The gene, F B N 1, lies on chromosome fifteen. It makes fibrillin-1, which holds the lens in place and forms the scaffold for elastin in the aorta.",
   svg,
   [show("#fa, #mo", "d", dur=0.6, note="Autosomal dominant: 50% risk for each child."), show("#lines", at=0.4, dur=0.4), show("#kids", at=0.8, dur=0.6), pulse("#c1, #c3", at=1.6, times=2, scale=1.03), show("#l-d", at=0.4),
    hide("#l-d", "p", dur=0.2, note="Full penetrance; variable expression."), show("#l-p", at=0.3), pulse("#fa, #c1, #c3", at=0.6, times=2, scale=1.03),
    show("#chr", "g", dur=0.6, note="FBN1 on chromosome 15: fibrillin-1, microfibrils."), pulse("#chr", at=1.0, times=2, scale=1.03), show("#l-g", at=0.6)],
   hidden=["#fa", "#mo", "#lines", "#kids", "#chr", "#l-d", "#l-p", "#l-g"]),
 WN("Why not the others? {a}It is dominant, not recessive. {b}The gene is fibrillin-1. {c}It lies on chromosome fifteen. {e}And the common pathway is T G F beta, not V E G F.",
    [W("a", "A · recessive", "**dominant**"), W("b", "B · fibrillin-2", "**fibrillin-1**"), W("c", "C · chromosome 13", "chromosome **15**"), W("e", "E · VEGF", "**TGF-β**")]),
 R("Take home. {a}Dominant, fibrillin-1, chromosome fifteen, T G F beta. {answer}Marfan syndrome is fully penetrant.",
   [("a", "**FBN1**, chromosome **15**, TGF-β")],
   "D · **Fully penetrant**"),
])
