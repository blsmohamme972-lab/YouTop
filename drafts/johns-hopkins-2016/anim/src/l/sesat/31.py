from sb import *
from atlas import *
from cabgk import *
from propk import *

LES = stenosis("lad", .25, "tight") + stenosis("rca", .3, "tight") + stenosis("cx", .35, "tight")
size = SVG("0 0 1000 1190", heart_front() + LES + txt(500, 1000, "ascending aorta, with a bicuspid valve")
           + scale("ao", 160, 1090, 680, [(0, .5, "good", "watch"), (.5, 1, "bad", "replace at other surgery")], [(0, "3.5"), (.5, "4.5 cm"), (1, "5.5")]))
grafts = SVG("0 0 1000 950", heart_front() + LES + graft("lima") + graft("rima-rca") + graft("y-om"))

save(31, "Bicuspid valve, 4.2 cm aorta, CABG", "31", [
 Q("The question. A diabetic man has three-vessel coronary disease, and a bicuspid aortic valve with mild regurgitation, a normal root, and an ascending aorta of four point two centimetres. The best strategy?",
   "Diabetes, **3-vessel disease**. Bicuspid valve: mild regurgitation, no stenosis. Root 3.6 cm; **ascending aorta 4.2 cm**.", ask="The best treatment strategy?"),
 A("The answer is {reveal}B. {state}Bypass grafting with arterial grafts, and nothing else.",
   ["CABG and replacement of the ascending aorta", "CABG with arterial grafts", "Multivessel coronary artery stenting", "Valve-sparing aortic root replacement and CABG"], 1,
   "**CABG with arterial grafts**; the aorta and the valve are left."),
 DIV,
 D("Is the aorta big enough to replace?",
   "{a}With a bicuspid valve, the ascending aorta is replaced during another heart operation once it reaches four point five centimetres. {m}His is four point two: it is watched. {v}The root is normal, and a mildly leaking valve needs nothing.",
   size,
   [to("#laa", opacity=.25, dur=.01), pulse("#ao", "a", times=2, note="Replace at 4.5 cm, during other heart surgery."),
    to("#ao-m", "m", x=238, dur=1.5, note="4.2 cm: watched."), note("Normal root; mild regurgitation: nothing to do.", "v")]),
 D("What he needs: grafts",
   "{d}A diabetic with three-vessel disease does better with surgery than with stents, {g}and arterial grafts last longest: both mammary arteries {y}and a radial artery as a Y graft.",
   grafts,
   [to("#laa", opacity=.25, dur=.01), pulse("#st-lad, #st-rca, #st-cx", "d", times=2, note="Diabetes and 3-vessel disease: surgery."),
    *sew("lima", "g"), *sew("rima-rca", "g", at=1.0), *sew("y-om", "y", note="All arterial: the longest patency.")]),
 WN("{a}Replacing the aorta is for four point five centimetres or more. {b}Stenting does worse here. {c}The root is normal.",
    [W("a", 0, "Only at **4.5 cm** or more."), W("b", 2, "**Worse** than surgery in a diabetic."), W("c", 3, "The root is **normal** (3.6 cm).")]),
 R("Take home. {a}Bicuspid valve at another operation: replace the aorta at four point five centimetres. {b}Below that, do only what is needed. {answer}Bypass grafting with arterial grafts.",
   [("a", "Bicuspid valve, other surgery: aorta at **4.5 cm**"), ("b", "At 4.2 cm: **watch it**")],
   "**CABG with arterial grafts**"),
])
