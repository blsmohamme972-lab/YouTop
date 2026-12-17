from sb import *
from atlas import *
from propk import *
from aok import *

d1 = SVG(VB_ARCH, on(aorta(brain=True, heart=False), *FLA, "ao-tear-arch"))
d2 = SVG(VB_ARCH, on(aorta(brain=True, heart=False), *FLA, "ao-tear-arch"))

save(41, "A tear in the arch", "41", [
 Q("The question. At repair of a type A dissection, under circulatory arrest, a tear runs along the greater curve of the arch into the bases of the head vessels. The best arch strategy?",
   "Emergency **type A dissection** repair; circulatory arrest, open distal anastomosis. **A tear along the greater curvature of the arch, involving the base of the head vessels**.", ask="The best operative strategy for the arch?"),
 A("The answer is {reveal}C. {state}Total arch replacement with antegrade cerebral perfusion.",
   ["Transverse hemi-arch replacement", "Ascending aortic replacement with primary repair of the tear", "Total arch replacement with antegrade cerebral perfusion",
    "Total arch replacement with frozen elephant trunk"], 2,
   "**Total arch replacement**, with antegrade cerebral perfusion."),
 DIV,
 D("The tear lies in the arch itself",
   "{t}The tear runs along the roof of the arch, under the head vessels. {h}A hemi-arch replaces only the underside: the torn roof stays behind, {r}to rupture or dissect again.",
   d1,
   [flow("#f-ao-fl-a", color="#C9B1DE", r=6, count=4, dur=2.6), flow("#f-ao-true", color="#D9584A", r=7, count=4, dur=2.4),
    cam(None, "t", view="330 110 430 388"), pulse("#ao-tear-arch", "t", times=3, at=.8, note="A tear along the roof of the arch."), cam(cue="h"),
    to("#ao-fl-asc", "h", opacity=0, dur=.8), to("#ao-g-asc, #ao-g-hemi", "h", opacity=1, dur=1.2, note="Hemi-arch: only the underside is replaced."),
    pulse("#ao-tear-arch", "r", times=3, note="The torn roof stays: rupture, redissection.")]),
 D("Replace the whole arch, feed the brain",
   "{p}Cannulas in the carotid arteries keep cold blood flowing to the brain while the body's circulation is stopped. {g}The whole arch is replaced, {v}and the head vessels are sewn to the graft.",
   d2,
   [cam(None, "p", view="300 0 440 397"), cam(cue="g"), show("#ao-acp", "p"), flow("#f-ao-rcc", "p", color="#D9584A", r=6, count=3, dur=1.4, at=.5, note="Cold blood to the brain; the body waits."), flow("#f-ao-lcc", "p", color="#D9584A", r=6, count=3, dur=1.4, at=.5),
    to("#ao-fl-asc, #ao-fl-arch, #ao-tear-arch", "g", opacity=0, dur=.8), to("#ao-g-asc, #ao-g-arch", "g", opacity=1, dur=1.4, note="The whole arch is replaced."),
    pulse("#ao-inn, #ao-lcc, #ao-lsc", "v", times=2, note="Head vessels sewn to the new graft.")]),
 WN("{a}A hemi-arch leaves the torn arch behind. {b}Stitches do not hold in dissected wall. {d}A frozen elephant trunk adds a stent this tear does not need.",
    [W("a", 0, "Leaves the **torn arch** behind."), W("b", 1, "Dissected wall **does not hold** stitches."), W("d", 3, "Adds a stent **not needed** here.")]),
 R("Take home. {a}A tear in the arch: the arch must go. {b}A long arrest needs antegrade brain perfusion. {answer}Total arch replacement with antegrade cerebral perfusion.",
   [("a", "Tear in the arch: **replace the whole arch**"), ("b", "Long arrest: **antegrade cerebral perfusion**")],
   "**Total arch replacement** with antegrade cerebral perfusion"),
])
