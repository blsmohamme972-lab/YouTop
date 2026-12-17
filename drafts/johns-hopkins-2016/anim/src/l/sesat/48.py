from sb import *
from atlas import *
from propk import *
import cabgk
from cpbk import veins_front, CVP

COLD = "#2F74D6"
d1 = SVG("0 0 1000 950", cabgk.heart_front() + veins_front() + txt(20, 548, "cannula", anchor="start", ident="l-c") + lab("l-s", 762, 932, "coronary sinus", CVP["cs"]))
d2 = SVG("0 0 1000 950", cabgk.heart_front() + veins_front(True).replace('id="cv-cool" opacity="0"', 'id="cv-cool"')
         + txt(476, 668, "right ventricle:", ident="l-rv1") + txt(476, 712, "little solution", ident="l-rv2"))

save(48, "Retrograde cardioplegia", "48", [
 Q("The question. What is the principal concern for achieving effective delivery of retrograde cardioplegia for myocardial protection?",
   "**Retrograde cardioplegia**, given through the coronary sinus, for myocardial protection.", ask="The principal concern for effective delivery?"),
 A("The answer is {reveal}A. {state}An uneven distribution to the myocardium.",
   ["An uneven distribution to the myocardium", "The presence of a persistent left superior vena cava", "The risk of causing myocardial edema", "The risk of coronary sinus rupture"], 0,
   "**Uneven distribution** to the myocardium."),
 DIV,
 D("Backwards through the veins",
   "{c}A balloon cannula sits in the coronary sinus, behind the heart. {f}Cold solution runs backwards: along the sinus, down the great cardiac vein, into the capillaries. {l}The left ventricle is well supplied, even beyond a blocked artery.",
   d1,
   [show("#cv-cath", "c", note="A balloon cannula in the coronary sinus."), show("#l-c", "c", at=.3), show("#l-s", "c", at=.9),
    flow("#f-cv-cs", "f", color=COLD, r=7, count=4, dur=1.6), flow("#f-cv-gcv", "f", color=COLD, r=6, count=5, dur=2.6, at=.8, note="Cold solution runs backwards in the veins."),
    flow("#f-cv-mar", "f", color=COLD, r=5, count=3, dur=1.8, at=1.2),
    to("#cv-cool", "l", opacity=1, dur=1.8, note="The left ventricle is well supplied.")]),
 D("The right ventricle is left out",
   "{v}But the veins of the right ventricle open straight into the right atrium, and small veins drain into the chambers. {r}They bypass the sinus, so the right ventricle and septum get little. {a}That is why retrograde is combined with antegrade delivery.",
   d2,
   [flow("#f-cv-cs", color=COLD, r=7, count=3, dur=1.6, until="a"), flow("#f-cv-gcv", color=COLD, r=6, count=4, dur=2.6, until="a"),
    pulse("#cv-acv1, #cv-acv2, #cv-acv3", "v", times=2), flow("#f-cv-ra1", "v", color="#3F4D94", r=5, count=2, dur=1.1), flow("#f-cv-ra2", "v", color="#3F4D94", r=5, count=2, dur=1.1, at=.2),
    flow("#f-cv-ra3", "v", color="#3F4D94", r=5, count=2, dur=1.1, at=.4), note("These veins open straight into the atrium.", "v"),
    show("#l-rv1", "r"), show("#l-rv2", "r", at=.3), note("Right ventricle and septum get little.", "r"),
    hide("#l-rv1, #l-rv2", "a"), flow("#f-an-lad", "a", color=COLD, r=6, count=4, dur=1.8), flow("#f-an-rca", "a", color=COLD, r=6, count=4, dur=1.8), flow("#f-an-cx", "a", color=COLD, r=6, count=3, dur=1.4),
    to("#cv-cool-rv", "a", opacity=1, dur=1.6, at=.8, note="So add antegrade delivery.")]),
 WN("{b}A persistent left superior vena cava, {c}myocardial oedema {d}and rupture of the sinus are real but uncommon; watching the line pressure and the anatomy guards against them.",
    [W("b", 1, "Real, but **uncommon**."), W("c", 2, "Avoided by watching the **pressure**."), W("d", 3, "Rare: watch the **line pressure**.")]),
 R("Take home. {a}Retrograde cardioplegia protects the left ventricle well, {b}but the right ventricle and septum poorly. {answer}The concern is uneven distribution.",
   [("a", "Retrograde: **good for the left ventricle**"), ("b", "**Right ventricle and septum**: poorly reached")],
   "**Uneven distribution** to the myocardium"),
])
