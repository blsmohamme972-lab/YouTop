from sb import *
from atlas import *

FLAP = "M676 236 C700 300 716 380 722 440 C726 480 722 520 712 560 L770 560 C780 500 782 440 776 380 C766 300 740 240 712 200 Z"
svg = SVG("-60 40 1220 900", coarct() + f"""
  <g id="cl"><rect x="640" y="360" width="190" height="22" rx="10" fill="#4E545B"/><rect x="640" y="590" width="190" height="22" rx="10" fill="#4E545B"/></g>
  <path id="sut" d="M690 480 C720 470 750 470 780 480" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="4 8"/>
  <g id="fl"><path d="{FLAP}" fill="#E7887A" stroke="#8C2B21" stroke-width="4"/><path d="{FLAP}" {STITCH}/></g>
  {lab("l-c", 860, 160, ["a tight narrowing just", "past the left subclavian,", "by the duct"], (740, 480), "bad", frm=(854, 154))}
  {lab("l-r", 860, 160, ["A · cut it out, join the", "ends: all abnormal", "tissue removed"], cls="good")}
  {lab("l-f", 860, 160, ["C · turn the left", "subclavian down to", "widen it: own tissue"], (740, 400), "good", frm=(854, 154))}
""")

save(7, "Neonatal coarctation repair", "7", [
 Q("The question. Which methods are acceptable to repair symptomatic isolated coarctation in a newborn?", "Newborn **coarctation**: which repairs are acceptable?"),
 A("The answers are {reveal}A and C. {state}Resection with end-to-end anastomosis, and subclavian flap aortoplasty.",
   ["Resection with end-to-end anastomosis", "Prosthetic patch aortoplasty", "Subclavian flap aortoplasty", "Prosthetic tube graft"], [0, 2],
   "**Resection** and **subclavian flap**."),
 DIV,
 D("Two repairs that grow",
   "{c}The narrowing lies just past the left subclavian artery, near the duct. {r}One repair cuts the narrow segment out and joins the ends, removing all the abnormal tissue. {f}The other turns the left subclavian artery down over the narrowing, to widen it with the baby's own tissue. Both are living tissue, and both grow with the child.",
   svg,
   [pulse("#co", "c", times=2, scale=1.04, note="Coarctation: juxtaductal, beyond the left subclavian."), show("#l-c", at=0.3),
    show("#cl", "r", pop=True, note="Resection and end-to-end anastomosis."), hide("#co", at=1.0, dur=0.6), show("#sut", at=1.4, dur=0.4), hide("#cl", at=2.2, dur=0.4), hide("#l-c", dur=0.2), show("#l-r", at=0.3),
    hide("#sut", "f", dur=0.3), show("#co", at=0.2, dur=0.4), show("#fl", at=0.8, dur=1.2, note="Subclavian flap aortoplasty: autologous, grows."), hide("#l-r", dur=0.2), show("#l-f", at=0.3)],
   hidden=["#cl", "#sut", "#fl", "#l-c", "#l-r", "#l-f"]),
 WN("{b}A prosthetic patch is avoided: an aneurysm can form opposite it. {d}And a prosthetic tube cannot grow, so the narrowing returns.",
    [W("b", "Prosthetic patch", "**Aneurysm** opposite the patch."), W("d", "Prosthetic tube", "**Cannot grow** with the child.")]),
 R("Take home. {a}In a newborn, repair with tissue that grows. {answer}Resection with end-to-end anastomosis, or a subclavian flap.",
   [("a", "Living tissue that **grows**")],
   "A, C · **Resection**, **subclavian flap**"),
])
