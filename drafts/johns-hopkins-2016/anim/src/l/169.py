from sb import *
from atlas import *

GY, GH = 240, 320
ANT = "M540 430 C640 470 760 470 800 500 L820 900 L420 900 C500 780 540 600 540 430 Z"
INF = "M300 690 C400 770 560 850 720 770 L740 920 L300 920 Z"
svg = SVG("-130 30 1090 900", ext() + f"""
  <clipPath id="tc"><path d="{VENT_X}"/></clipPath><g clip-path="url(#tc)"><path id="ta" d="{ANT}" fill="#6C7186"/><path id="ti" d="{INF}" fill="#6C7186"/></g>
  {gauge("ge", -112, GY, 100, GH, "#C97868", "ejection fraction", 0.62)}
  {lab("l-a", 790, 130, ["Anterior:", "front, apex,", "septum"], (680, 640), "bad", frm=(830, 230))}
  {lab("l-i", 790, 760, ["Inferior:", "less muscle"], (560, 850), "hl", frm=(800, 790))}
  {lab("l-p", -112, 700, ["yet a small", "posterolateral infarct", "can make the", "mitral valve leak"], cls="s", lh=30)}
""")

save(169, "Ischemic mitral regurgitation", "34.4", [
 Q("The question. Which is true regarding ischemic mitral regurgitation?",
   "Which is true regarding **ischemic mitral regurgitation**?"),
 A("The correct answer is {reveal}C. {state}An anterior infarction produces a substantially reduced ejection fraction compared with an inferior infarction.",
   ["Sphericity does not accompany recurrent MR after ventricular reduction", "IMR is solely dependent on global LV dilation", "An anterior infarction reduces ejection fraction far more than an inferior one",
    "A small posterolateral infarction has little effect on the subvalvar apparatus", "Reverse remodeling is more predictable if the LV exceeds 65 mm"], 2,
   "**Anterior** infarction lowers the ejection fraction far more than **inferior**."),
 DIV,
 D("How much muscle is lost",
   "{a}The LAD feeds the front wall, the apex and much of the septum. An anterior infarction takes a large part of the pump, and the ejection fraction falls far. {i}An inferior infarction takes less muscle, and the ejection fraction falls less. {p}Yet size is not everything. Even a small posterolateral infarct can distort the papillary muscles and chords, and make the mitral valve leak.",
   svg,
   [show("#ta", "a", opacity=0.5, dur=1.0, note="Anterior infarction: a large territory; the ejection fraction falls far."), to("#gef", at=0.8, attr=gset(GY, GH, 0.28), dur=1.6), show("#l-a", at=0.3),
    hide("#ta", "i", dur=0.6, note="Inferior infarction: less muscle lost; a smaller fall."), hide("#l-a", dur=0.2), to("#gef", attr=gset(GY, GH, 0.62), dur=0.6), show("#ti", at=0.7, opacity=0.5, dur=0.8), to("#gef", at=1.4, attr=gset(GY, GH, 0.5), dur=1.2), show("#l-i", at=0.9),
    show("#l-p", "p", note="A small posterolateral infarct can still distort the subvalvular apparatus.")],
   hidden=["#ta", "#ti", "#l-a", "#l-i", "#l-p"]),
 WN("Why not the others? {b}Ischemic regurgitation does not depend on global dilatation alone. {d}A small posterolateral infarct can distort the subvalvular apparatus. {e}A ventricle above 65 millimetres makes reverse remodelling less likely.",
    [W("b", "B · global dilation only", "local distortion matters too"), W("d", "D · small posterolateral infarct", "it **can** cause regurgitation"), W("e", "E · LV above 65 mm", "reverse remodelling is **less** likely")]),
 R("Take home. {a}The LAD territory is the largest. {answer}An anterior infarction reduces the ejection fraction far more than an inferior one.",
   [("a", "LAD: front wall, apex, septum")],
   "C · **Anterior MI: far lower ejection fraction**"),
])
