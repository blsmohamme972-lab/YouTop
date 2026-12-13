from sb import *
from atlas import *
from parts import badge

BG = "#F3F0EA"
svg = SVG("-60 30 1320 940", heart() + tube("M650 252 C652 232 654 214 656 196", 26, "mix", "pda") + f"""
  <g id="av"><path d="M520 436 C532 418 550 412 566 420" fill="none" stroke="#8C7A46" stroke-width="18" stroke-linecap="round"/><path d="M520 436 C532 418 550 412 566 420" fill="none" stroke="#F1E6CB" stroke-width="10" stroke-linecap="round"/></g>
  <g id="co"><path d="M696 282 L724 300 L696 318 Z" fill="{BG}"/><path d="M792 282 L764 300 L792 318 Z" fill="{BG}"/></g>
  <g id="bln"><ellipse cx="543" cy="428" rx="20" ry="36" transform="rotate(-35 543 428)" fill="#F2CB5C" stroke="#9A7420" stroke-width="4"/></g>
  {lab("l-v", 860, 520, ["a thick, dysplastic", "unicuspid or bicuspid", "valve"], (543, 428), "bad")}
  {badge("b-c", 860, 120, "coarctation", "#C0392B")}{badge("b-p", 860, 190, "PDA", "#8E6FB0")}{badge("b-m", 860, 260, "mitral stenosis", "#C0392B")}
  {lab("l-l", 860, 760, ["success depends on a", "left ventricle big", "enough for the body"], (640, 640), "good")}
""")

save(41, "Critical aortic stenosis in the newborn", "41", [
 Q("The question. Which characterize critical aortic stenosis in the newborn?", "**Critical neonatal AS**: which are true?"),
 A("The answers are {reveal}B and D. {state}It may come with coarctation, a ductus and mitral stenosis; and valvotomy succeeds only with an adequate left ventricle.",
   ["Usually commissural fusion of a trileaflet valve", "May come with coarctation, PDA, mitral stenosis", "Medical management until AVR is possible", "Valvotomy success depends on the LV"], [1, 3],
   "**B** and **D**."),
 DIV,
 D("A small valve, a small left heart",
   "{v}The valve is thick and dysplastic, unicuspid or bicuspid. {c}It is often part of a wider left heart obstruction: coarctation, a patent ductus, and mitral stenosis. {b}The valve must be opened promptly, by balloon or by surgery. {l}Success depends on whether the left ventricle is big enough to carry the body.",
   svg,
   [show("#av", "v", dur=0.4), pulse("#av", at=0.4, times=2, scale=1.1, note="Dysplastic unicuspid or bicuspid valve."), show("#l-v", at=0.4),
    show("#co", "c", pop=True, note="Associated coarctation, PDA, mitral stenosis."), show("#b-c", at=0.2, pop=True), show("#pda", at=0.6, dur=0.4), show("#b-p", at=0.8, pop=True), pulse("#mv", at=1.0, times=2, scale=1.06), show("#b-m", at=1.2, pop=True),
    show("#bln", "b", pop=True, note="Prompt balloon or surgical valvotomy."), pulse("#bln", at=0.4, times=2, scale=1.2),
    pulse("#lv", "l", times=2, scale=1.05, note="LV adequacy decides the outcome."), show("#l-l", at=0.3)],
   hidden=["#av", "#co", "#pda", "#bln", "#l-v", "#l-l", "#b-c", "#b-p", "#b-m"]),
 WN("{a}Commissural fusion of a three-leaflet valve is not the usual cause. {c}The newborn cannot wait for a valve replacement.",
    [W("a", "Fused trileaflet valve", "Usually **dysplastic** uni- or bicuspid."), W("c", "Medical management", "The valve must be **opened now**.")]),
 R("Take home. {a}Open the valve now, and hope the left ventricle can carry the load. {answer}B and D.",
   [("a", "Left heart obstruction; **LV size decides**")],
   "B, D"),
])
