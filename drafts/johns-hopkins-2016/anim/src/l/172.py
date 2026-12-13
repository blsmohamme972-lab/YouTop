from sb import *
from atlas import *

CUFF = '<rect x="70" y="252" width="280" height="40" rx="20" fill="#DADFE6" stroke="#4E545B" stroke-width="4"/>'
svg = SVG("0 60 1000 860", DEFS + f"""
  <g id="mech">{CUFF}<path d="M150 250 L186 150 M270 250 L234 150" stroke="#2C2F34" stroke-width="15" stroke-linecap="round"/></g>
  <g id="bio">{CUFF}<path d="M100 252 L100 190 C100 150 140 150 140 190 L140 206 C160 232 180 232 190 206 L190 190 C190 150 230 150 230 190 L230 206 C250 232 270 232 280 206 L280 190 C280 150 320 150 320 190 L320 252 Z" fill="#F1E6CB" stroke="#8C7A46" stroke-width="5" stroke-linejoin="round"/></g>
  <g id="clot">{vol("M186 190 C200 160 232 164 236 196 C232 224 196 222 186 190 Z", "liver", lx=.4, ly=.3)}</g>
  {vol("M470 470 C470 330 850 330 850 470 C850 640 760 780 660 820 C560 780 470 640 470 470 Z", "mus", "ut", lx=.3, ly=.2)}
  <path d="M510 480 C510 384 810 384 810 480 C810 620 740 730 660 768 C580 730 510 620 510 480 Z" fill="#FAEDE8" stroke="#A9574A" stroke-width="2.5"/>
  {vol("M700 400 C770 400 808 440 800 500 C756 484 720 450 700 400 Z", "liver", "plac", lx=.4, ly=.3)}
  <path d="M752 470 C720 520 700 560 672 600" fill="none" stroke="#B07A8E" stroke-width="9" stroke-linecap="round"/>
  <g id="fet"><path id="fb" d="M600 560 C560 600 570 690 640 700 C700 704 720 640 690 600 C670 570 630 560 600 560 Z" fill="#F1CDB4" stroke="#A8805A" stroke-width="4"/><circle id="fh" cx="610" cy="540" r="46" fill="#F1CDB4" stroke="#A8805A" stroke-width="4"/></g>
  <path id="fm" d="M210 300 C230 420 330 400 470 420 C560 400 680 380 750 430" fill="none" stroke="none"/><path id="fc" d="M752 470 C720 520 700 560 672 600" fill="none" stroke="none"/>
  {lab("l-m", 60, 380, ["Mechanical valve:", "warfarin for life"], cls="hl")}
  {lab("l-w", 60, 560, ["warfarin crosses", "the placenta"], cls="bad")}
  {lab("l-t", 380, 150, ["pregnancy: high risk", "of valve thrombosis"], (232, 190), "bad", frm=(376, 150))}
  {lab("l-b", 60, 380, ["Bioprosthesis:", "no warfarin"], cls="good")}
  {lab("l-d", 60, 560, ["the price: it wears", "out sooner"], cls="s", lh=30)}
  <text class="mono" x="560" y="852">UTERUS, PLACENTA, CHILD</text>
""")

save(172, "Mitral valve surgery", "35.2", [
 Q("The question. A bioprosthetic valve is preferable to a mechanical valve for mitral valve replacement in which patient?",
   "A **bioprosthetic** valve is preferable to a mechanical one for:"),
 A("The correct answer is {reveal}B. {state}The 35 year old woman with rheumatic mitral stenosis who wishes to conceive.",
   ["45-year-old man, endocarditis with emboli despite antibiotics", "35-year-old woman, rheumatic severe MS, who wishes to conceive", "60-year-old man, atrial fibrillation on warfarin, severe MS", "55-year-old woman with severe MS"], 1,
   "A woman who **wishes to conceive**: a **bioprosthesis**."),
 DIV,
 D("Warfarin and the child",
   "{m}A mechanical valve needs warfarin for life. {w}Warfarin crosses the placenta, and can harm the unborn child. {t}Pregnancy also carries a high risk of clot on a mechanical valve, whichever anticoagulant is used. {b}A bioprosthesis needs no warfarin, so the child is safe. {d}The price is that it wears out sooner in a young patient, and will need replacing.",
   svg,
   [show("#l-m", "m", note="A mechanical valve needs lifelong warfarin."), pulse("#mech", at=0.2, times=2, scale=1.05),
    flow("#fm", "w", until="b", count=5, dur=2.0, color="#B4452F", r=8, note="Warfarin crosses the placenta and can harm the fetus."), flow("#fc", at=1.6, until="b", count=3, dur=1.4, color="#B4452F", r=7), to("#fb, #fh", at=2.4, fill="#D9A7A0", dur=1.0), show("#l-w", at=0.4),
    show("#clot", "t", pop=True, note="Pregnancy: a high risk of mechanical valve thrombosis."), show("#l-t", at=0.3),
    hide("#mech, #clot, #l-m, #l-w, #l-t", "b", dur=0.4, note="A bioprosthesis needs no anticoagulation."), show("#bio", at=0.3, dur=0.6), to("#fb, #fh", at=0.6, fill="#F1CDB4", dur=1.0), show("#l-b", at=0.5),
    show("#l-d", "d", note="The price: earlier structural degeneration in the young.")],
   hidden=["#bio", "#clot", "#l-m", "#l-w", "#l-t", "#l-b", "#l-d"]),
 P("The other patients",
   "{a}A patient already on warfarin for atrial fibrillation gains nothing by avoiding a mechanical valve. {b}Age and infection alone do not decide it.",
   [I("a", "Already on **warfarin**: no gain from a bioprosthesis"), I("b", "The deciding fact here: a wish for **pregnancy**")]),
 R("Take home. {a}Warfarin and pregnancy do not go together. {answer}For the young woman who wishes to conceive, choose a bioprosthetic valve.",
   [("a", "Warfarin **crosses the placenta**")],
   "B · **The woman who wishes to conceive**"),
])
