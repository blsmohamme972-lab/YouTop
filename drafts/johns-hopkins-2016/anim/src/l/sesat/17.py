from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

W_ = 700
chart = (txt(150, 778, "Ejection fraction", anchor="start") + scale("ef", 150, 840, W_, [(0, .667, "bad", ""), (.667, 1, "good", "")], [(.667, "60%")]) + txt(150 + .333 * W_, 912, "45%", ident="v-ef")
         + txt(150, 958, "End-systolic diameter", anchor="start") + scale("sd", 150, 1020, W_, [(0, .667, "good", ""), (.667, 1, "bad", "")], [(.667, "40 mm")]) + txt(150 + .833 * W_, 1092, "45 mm", ident="v-sd"))
fail = SVG("0 0 1000 1110", lx_fit(lax(sysmv="prolapse") + lx_names()) + chart)
rep = SVG(VB, lax(sysmv="prolapse") + lx_ring() + lx_names())

save(17, "Severe mitral regurgitation, no symptoms", "17", [
 Q("The question. A healthy woman without symptoms has severe mitral regurgitation from posterior leaflet prolapse. Her ejection fraction is forty-five percent, her end-systolic diameter forty-five millimetres. The best next step?",
   "45 years, healthy, **no symptoms**, sinus rhythm. Severe regurgitation from **posterior leaflet prolapse**. **EF 45%**, end-systolic diameter **45 mm**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Proceed with mitral valve surgery.",
   ["Optimize medical therapy and then repeat echocardiogram in 6 months", "Proceed with mitral valve surgery when the patient becomes symptomatic",
    "Proceed with mitral valve surgery", "Proceed with transcatheter mitral valve repair"], 2,
   "**Proceed with mitral valve surgery** now."),
 DIV,
 D("A ventricle that is already failing",
   "{p}Blood escapes into the atrium with each beat. {e}That easy exit flatters the ejection fraction, so sixty percent or less already means failure. {d}So does an end-systolic diameter of forty millimetres.",
   fail,
   [*lax_beat("prolapse", jet="mra", note="Posterior leaflet prolapse: severe regurgitation."),
    to("#ef-m", "e", x=.333 * W_, dur=1.2, note="EF 60% or less: the ventricle is failing."), show("#v-ef", "e", at=1.0),
    to("#sd-m", "d", x=.833 * W_, dur=1.2, note="Diameter 40 mm or more: the same."), show("#v-sd", "d", at=1.0)]),
 D("Repair it now",
   "{r}A posterior prolapse is almost always repairable, {n}with new chords and a ring. {c}The valve closes again, and the result lasts.",
   rep,
   [*lax_beat("prolapse", jet="mra", until="n", note="Almost always repairable."),
    show("#lx-ring", "n"), *lax_to("n", ring=True, dur=.6), to("#lx-c3, #lx-c4", "n", stroke="#2F6FA8", attr={"stroke-width": 5}, dur=.4, note="New chords and a ring."),
    *lax_beat("closed", ring=True, cue="c", note="The valve closes again."), flow("#f-lx-out", "c", color="#D9584A", r=8, count=4, dur=1.2)]),
 WN("{a}Medicines do not mend a valve. {b}Once symptoms come, the ventricle may not recover. {d}Transcatheter repair is for high surgical risk.",
    [W("a", 0, "No medicine **mends a valve**."), W("b", 1, "The ventricle may **not recover**."), W("d", 3, "For **high surgical risk** only.")]),
 R("Take home. {a}Severe primary regurgitation: operate when the ejection fraction falls to sixty percent, {b}or the end-systolic diameter reaches forty millimetres. {answer}Proceed with mitral valve surgery.",
   [("a", "Severe primary MR: operate at **EF 60% or less**"), ("b", "or end-systolic diameter **40 mm or more**")],
   "**Mitral valve surgery now**"),
])
