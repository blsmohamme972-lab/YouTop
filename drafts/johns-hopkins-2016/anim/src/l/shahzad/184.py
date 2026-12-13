from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD, SCAR

svg = SVG("100 40 1160 940", DEFS + lv_long(LVN) + f"""
  <path id="scar" class="neutral" d="{SCAR}" opacity=".9"/>
  <path id="jet" d="M450 320 C446 270 436 210 424 150" fill="none" stroke="none"/>
  {lab("l-i", 840, 300, ["an infarct: the", "ventricle remodels", "and widens"], cls="bad")}
  {lab("l-t", 840, 300, ["the papillary muscles", "move out and tether", "normal leaflets:", "they cannot meet"], cls="hl")}
  {lab("l-m", 840, 300, ["after an infarct,", "5-year mortality", "over 60%"], cls="bad")}
""")

save(184, "Ischaemic mitral regurgitation", "184", [
 Q("The question. Ischaemic mitral regurgitation follows remodelling of the left ventricle after an infarct. Which statement about it is correct?",
   "Which is correct about **ischaemic mitral regurgitation**?"),
 A("The correct answer is {reveal}A. {state}After myocardial infarction, ischaemic mitral regurgitation carries a five-year mortality over sixty percent.",
   ["5-year mortality over 60% after MI", "Repair gives better 5-year survival than replacement", "Chordal cutting raises recurrence and harms the LV",
    "EDD over 45 mm predicts poor reverse remodelling", "Tenting height over 2.5 mm predicts recurrence"], 0,
   "5-year mortality **over 60%**."),
 DIV,
 D("Normal leaflets, pulled apart",
   "{i}After an infarct, the left ventricle remodels and widens. {t}The papillary muscles are pulled outward, and tether the leaflets so they cannot meet. The leaflets themselves are normal. {m}When this leak follows an infarct, five-year mortality is over sixty percent.",
   svg,
   [pulse("#lw", "i", times=2, scale=1.02, note="Post-infarction LV remodelling."), show("#l-i", at=0.3)]
   + lv_morph(to, LVD, 1.8, cue="t", note="Papillary displacement tethers normal leaflets: central MR.") + [show("#scar", "t", at=1.6, dur=0.6), flow("#jet", "t", at=1.8, count=6, dur=1.2, color="#C0392B", r=10), hide("#l-i", "t", dur=0.2), show("#l-t", "t", at=0.3),
    hide("#l-t", "m", dur=0.2), show("#l-m", at=0.3, note="Ischaemic MR after MI: 5-year mortality > 60%."), flow("#jet", at=0.2, count=4, dur=1.2, color="#C0392B", r=10)],
   hidden=["#scar", "#l-i", "#l-t", "#l-m"]),
 WN("{c}Cutting secondary chords relieves tethering: it lowers recurrence, and has not been shown to harm the ventricle. {b}Repair was not clearly better than replacement for survival. {d}And poor reverse remodelling is predicted by a diameter above sixty-five millimetres, not forty-five.",
    [W("c", "Chordal cutting harms", "It **reduces** recurrence."), W("b", "Repair beats replacement", "Not clearly; **CTSN**: no survival difference."), W("d", "EDD > 45 mm", "The cut-off is **65 mm**.")]),
 R("Take home. {a}A remodelled ventricle tethers normal leaflets. {answer}After an infarct, it means a five-year mortality over sixty percent.",
   [("a", "Normal leaflets, **displaced papillary muscles**")],
   "A · 5-year mortality **> 60%**"),
])
