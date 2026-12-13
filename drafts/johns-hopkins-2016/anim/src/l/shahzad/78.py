from sb import *
from atlas import *

own, T = inset(ext(), (100, 30, 820, 900), (-470, 300), 0.5, frame=False)
GR = "M652 300 C660 200 560 150 420 150 C200 150 60 220 -40 300 C-100 350 -150 390 -205 420"
svg = SVG("-490 -40 1430 1000", f"""
  <g id="own" opacity=".55">{own}</g>
  <g id="don">{ext()}</g>
  <g id="ja"><path d="M330 160 C200 180 60 260 -130 330" fill="none" stroke="#C0392B" stroke-width="16" stroke-linecap="round"/><path d="M330 160 C200 180 60 260 -130 330" {STITCH} style="stroke-width:3"/></g>
  <g id="jl"><path d="M180 480 L-60 470" stroke="#D9A08F" stroke-width="30" stroke-linecap="round"/><path d="M180 480 L-60 470" {STITCH} style="stroke-width:3"/></g>
  <g id="gr"><path d="{GR}" fill="none" stroke="#8C7A46" stroke-width="30" stroke-linecap="round"/><path d="{GR}" fill="none" stroke="#E9DDB8" stroke-width="22" stroke-linecap="round" stroke-dasharray="3 9"/></g>
  <path id="gap" d="M652 300 C660 230 620 200 560 200" fill="none" stroke="#E8472A" stroke-width="6" stroke-dasharray="10 10"/>
  {lab("l-o", -470, 240, ["the patient's own heart"], cls="s", lh=30)}
  {lab("l-d", 700, 20, ["the donor heart,", "beside it"], cls="", lh=34)}
  {lab("l-j", -470, 860, ["joined directly:", "aorta to aorta,", "atrium to atrium"], cls="good")}
  {lab("l-g", -470, 860, ["the donor pulmonary", "artery is too short:", "a graft bridges it"], cls="hl")}
""")

save(78, "Heterotopic heart transplantation", "78", [
 Q("The question. In a heterotopic heart transplant, the patient's own heart stays, and the donor heart is joined beside it. A prosthetic graft is needed to reconstruct which vessel?",
   "Heterotopic (**double heart**) transplant: a **prosthetic graft** is needed for"),
 A("The correct answer is {reveal}B. {state}The pulmonary artery.",
   ["The aorta", "The pulmonary artery", "The left atrium", "The IVC", "The SVC"], 1,
   "A conduit for the **pulmonary artery**."),
 DIV,
 D("Two hearts working together",
   "{o}In a heterotopic transplant, the patient's own heart is left in place. {d}The donor heart is set beside it, in the right chest. {j}The aortas are joined directly, and so are the atria. {g}But the donor's pulmonary artery is not long enough to reach without tension and kinking. So a graft is sewn in, to carry it to the patient's pulmonary artery.",
   svg,
   [show("#own", "o", dur=0.8, note="The recipient heart is left in place."), show("#l-o", at=0.3),
    show("#don", "d", dur=0.8, note="Donor heart placed in the right chest: a 'double heart'."), show("#l-d", at=0.4),
    drw("#ja path", "j", dur=1.0, note="Direct anastomoses: aorta end-to-side; left atria side-to-side."), drw("#jl path", at=0.6, dur=1.0), show("#l-j", at=0.4),
    show("#gap", "g", dur=0.4, note="The donor main pulmonary artery is too short: tension and kinking."), pulse("#gap", at=0.4, times=2), hide("#l-j", dur=0.2), show("#l-g", at=0.3),
    hide("#gap", at=1.6, dur=0.2), drw("#gr path", at=1.8, dur=1.6, note="A conduit (graft) reconstructs the pulmonary artery.")],
   hidden=["#own", "#don", "#gap", "#l-o", "#l-d", "#l-j", "#l-g"]),
 P("Why keep the old heart?",
   "{a}A heterotopic transplant is used rarely, mostly when the patient's lung vessels have a high resistance. {b}The patient's own right ventricle keeps helping against it, while the donor heart adds its output.",
   [I("a", "Rare: high **pulmonary vascular resistance**"), I("b", "Both hearts pump: a **double heart**", icon="check")]),
 R("Take home. {a}Everything joins directly except one vessel. {answer}The pulmonary artery needs a graft.",
   [("a", "Heterotopic transplant: **PA conduit**")],
   "B · **The pulmonary artery**"),
])
