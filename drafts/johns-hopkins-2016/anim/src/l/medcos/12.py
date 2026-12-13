from sb import *
from atlas import *
from parts import badge, brain_small, lv_long, lv_morph, LVN, LVD

svg = SVG("-100 -200 1300 1120", coarct() + brain_small(False) + f"""
  <ellipse id="veg" cx="752" cy="452" rx="20" ry="16" fill="#E8D9A0" stroke="#8C7A46" stroke-width="3"/>
  <ellipse id="bleed" cx="560" cy="-80" rx="34" ry="26" fill="#C0392B" opacity=".85"/>
  {badge("b-1", -80, 760, "1 · endocarditis", "#C0392B")}
  {badge("b-2", -80, 820, "2 · stroke, cerebral bleed", "#C0392B")}
  {lab("l-p", -80, 120, ["high pressure above", "the narrowing"], cls="bad")}
  {lab("l-v", 900, 480, ["infection on the", "narrowing (or on a", "bicuspid valve)"], (774, 456), "bad", frm=(894, 474))}
  {lab("l-b", 760, -120, ["hypertension and", "berry aneurysms"], (596, -84), "bad", frm=(754, -126))}
""")
svg2 = SVG("100 40 1160 940", lv_long(LVN) + f"""
  {badge("b-3", 760, 760, "3 · heart failure", "#C0392B")}
  {lab("l-t", 760, 300, ["years against high", "pressure: thick,", "then failing"], cls="bad")}
""")

save(12, "Untreated coarctation", "12", [
 Q("The question. Which of these are complications of untreated coarctation of the aorta?", "**Untreated coarctation**: which complications?"),
 A("The answers are {reveal}A, C and D. {state}Endocarditis, stroke, and congestive heart failure.",
   ["Endocarditis", "Pulmonary vascular disease", "Cerebrovascular accident", "Congestive heart failure"], [0, 2, 3],
   "**Endocarditis**, **stroke**, **heart failure**."),
 DIV,
 D("Pressure above the narrowing",
   "{p}Above the narrowing, the pressure stays high. {v}Infection can settle on the coarctation itself, or on a bicuspid aortic valve: endocarditis. {b}High pressure, and the berry aneurysms that go with coarctation, cause strokes and brain bleeds.",
   svg,
   [show("#l-p", "p", at=0.2), pulse("#neck", at=0.3, times=2, scale=1.04, note="Upper-body hypertension."),
    show("#veg", "v", pop=True, note="Endocarditis or endarteritis at the coarctation or bicuspid valve."), show("#l-v", at=0.3), show("#b-1", at=0.6, pop=True),
    show("#bleed", "b", pop=True, note="Hypertension and berry aneurysms: stroke, haemorrhage."), show("#l-b", at=0.3), show("#b-2", at=0.6, pop=True)],
   hidden=["#veg", "#bleed", "#b-1", "#b-2", "#l-p", "#l-v", "#l-b"]),
 D("The ventricle gives way",
   "{t}The left ventricle works for years against the high pressure. {f}At last it dilates and fails: congestive heart failure.",
   svg2,
   [show("#l-t", "t", at=0.2), pulse("#lw", at=0.3, times=2, scale=1.02)]
   + lv_morph(to, LVD, 1.8, cue="f", note="Chronic pressure load: LV dilatation and failure.") + [show("#b-3", "f", at=1.6, pop=True)],
   hidden=["#b-3", "#l-t"]),
 WN("{b}Pulmonary vascular disease is not a complication: isolated coarctation has no shunt that floods the lungs.",
    [W("b", "Pulmonary vascular disease", "**No shunt** to the lungs.")]),
 R("Take home. {a}Pressure above, infection at the narrowing, and a tired ventricle. {answer}Endocarditis, stroke, and heart failure.",
   [("a", "Infection, **stroke**, **failure**")],
   "A, C, D"),
])
