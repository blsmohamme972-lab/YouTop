from sb import *
from atlas import *

FIS = "M470 652 C500 600 540 664 580 612 C610 580 640 624 670 604"
svg = SVG("-110 30 1030 900", f"""
  {ext()}
  <ellipse cx="470" cy="654" rx="17" ry="12" fill="#7C3A30" stroke="#5A2A22" stroke-width="3"/>
  {artery(FIS, 17, "mix", "fis")}
  <path id="ff" fill="none" stroke="none" d="{FIS} C676 680 668 780 630 868"/>
  <g id="lig"><path d="M566 596 C590 600 596 632 578 644 C560 640 552 608 566 596 Z" fill="none" stroke="#25282D" stroke-width="5"/><path d="M586 600 L612 572 M590 606 L622 596" stroke="#25282D" stroke-width="4" stroke-linecap="round" fill="none"/><circle cx="586" cy="602" r="6" fill="#25282D"/></g>
  <g id="l-f"><path class="lead" d="M520 632 L420 850 L300 850"/><circle class="dot" cx="300" cy="850" r="5"/><text class="s" x="288" y="842" text-anchor="end">broad fistula: right ventricle</text><text class="s" x="288" y="874" text-anchor="end">to a coronary artery</text></g>
  <g id="l-s"><text class="bad big" x="-96" y="150">Steal</text><text class="s" x="-96" y="190">blood leaves the</text><text class="s" x="-96" y="222">coronary system</text></g>
  <g id="l-l"><text class="good big" x="-96" y="150">Tied on the</text><text class="good big" x="-96" y="198">surface</text><text class="s" x="-96" y="238">the steal is gone</text></g>
""")

save(334, "Pulmonary atresia with intact septum", "70.4", [
 Q("The question. Which is correct regarding pulmonary atresia with intact septum and right ventricular hypoplasia?",
   "Which is correct regarding **PA-IVS and RV hypoplasia**?"),
 A("The correct answer is {reveal}E. {state}Broad fistulas to the right ventricle can be directly ligated on the surface of the heart.",
   ["Mild RV hypoplasia: best treated with valvotomy and patch augmentation of the RVOT", "Moderate RV hypoplasia: best treated with valvotomy and a systemic-pulmonary shunt",
    "Valvotomy is usually sufficient to relieve RV hypertension in severe RV hypoplasia", "Decompression of the RV does not result in regression of narrow sinusoids", "Broad fistulas to the RV can be directly ligated on the surface of the heart"], 4,
   "Broad fistulas can be **ligated on the surface** of the heart."),
 DIV,
 D("A tunnel on the surface",
   "{f}In this lesion, the right ventricle can open into a coronary artery through a broad fistula. {s}Blood runs through it, and steals from the coronary flow. {l}If the heart's supply does not depend on the right ventricle, the fistula is simply tied where it runs on the surface.",
   svg,
   [show("#fis", "f", dur=0.8, note="A broad fistula between the right ventricle and a coronary artery."), show("#l-f", at=0.5),
    flow("#ff", "s", until="l", count=5, dur=2.0, color="#AEBBEC", r=7, note="It steals from the coronary circulation."), show("#l-s", at=0.4),
    hide("#l-s", "l", dur=0.3), show("#lig", pop=True, note="Ligated directly on the epicardium."), to("#fis", at=0.8, opacity=0.4, dur=0.8), show("#l-l", at=0.6), pulse("#lad", at=1.4)],
   hidden=["#fis", "#lig", "#l-f", "#l-s", "#l-l"]),
 P("The ventricle decides the rest",
   "{a}A reasonable right ventricle is decompressed, by valvotomy or a transannular patch, often with a shunt. {b}A severely hypoplastic one goes down the single ventricle path. {c}And a ventricle that the coronaries depend on must never be decompressed.",
   [I("a", "Reasonable RV: **decompress**, often with a shunt"), I("b", "Severe hypoplasia: **single-ventricle** path"), I("c", "RV-dependent coronaries: decompression **can be fatal**", tone="bad", icon="alert")]),
 WN("{c}In severe hypoplasia a valvotomy is not enough. {d}And decompression can make narrow sinusoids regress.",
    [W("c", 2, "Severe hypoplasia: valvotomy is **not enough**"), W("d", 3, "Narrow sinusoids **can regress**")]),
 R("Take home. {a}A broad fistula runs on the epicardium, within reach. {answer}It can be directly ligated on the surface of the heart.",
   [("a", "Coronaries not RV-dependent: **tie the fistula**")],
   "E · **Ligate broad fistulas on the surface**"),
])
