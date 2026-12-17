from sb import *
from atlas import *
from cabgk import *
from propk import *
from devk import *
import ecgk

heart = SVG("0 0 1000 1240", heart_front() + ischemia("lad", .3) + graft("ao-om") + graft("lima") + lab("l-k", 826, 880, ["failed", "graft"], (752, 520), "bad")
            + txt(64, 966, "V2 to V6", anchor="start", ident="t-v") + ecgk.strip("stemi", "ecg", x=60, y=990, w=880, h=230, secs=3.2, st=4.5))
pump = SVG("190 100 600 920", iabp() + lab("l-b", 700, 560, "balloon", (664, 560)))

save(99, "Graft failure after CABG", "99", [
 Q("The question. Hours after bypass surgery with a mammary graft to the left anterior descending, a woman has repeated ventricular fibrillation and new ST elevation in the anterior leads. The best next step?",
   "Hours after CABG (LIMA to LAD): **recurrent VF**, and new **ST elevation in V2 to V6**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Place an intra-aortic balloon pump and perform coronary angiography.",
   ["Nitroglycerin and amiodarone drips, and observe", "Place an implantable cardioverter defibrillator", "Intra-aortic balloon pump and coronary angiography", "Repeat sternotomy and check the grafts with a flow meter"], 2,
   "An **intra-aortic balloon pump** and **coronary angiography**."),
 DIV,
 D("The mammary graft has failed",
   "{k}The new mammary graft has kinked, gone into spasm or clotted. {i}The front wall of the left ventricle is starved: {e}ST elevation in the chest leads, and repeated ventricular fibrillation.",
   heart,
   [flow("#f-g-lima", until="k", color="#D9584A", r=7), flow("#f-g-ao-om", color="#D9584A", r=6), to("#g-lima", "k", opacity=.4, dur=.8), show("#l-k", at=.4),
    show("#isc-lad", "i", dur=1.1, note="The front wall is starved."), show("#t-v", "e"), drw("#ecg", dur=2.4, note="New ST elevation: an acute graft failure.")]),
 D("Support, then look",
   "{b}The balloon inflates in diastole and pushes blood back into the coronary arteries, {d}then deflates just before the heart ejects, easing its work. {a}Angiography then finds the fault in the graft, for a catheter fix or a return to theatre.",
   pump,
   [balloon("b"), show("#l-b", "b"), flow("#f-ia-up", at=.3, color="#D9584A", r=7, count=4, dur=1.3), flow("#f-ia-cor1", at=.8, color="#D9584A", r=5, count=3, dur=1.1), flow("#f-ia-cor2", at=.8, color="#D9584A", r=5, count=3, dur=1.1, note="Diastole: more coronary flow."),
    note("Systole: less work for the ventricle.", "d"), hide("#l-b", "a", dur=.2), cam("#ia-heart", "a", pad=110, note="Angiography finds the fault in the graft.")]),
 WN("{a}Drips and observation lose time. {b}A defibrillator does not treat ischaemia. {c}A blind re-exploration may miss the cause.",
    [W("a", 0, "Observation **loses time**."), W("b", 1, "Does not treat **ischaemia**."), W("c", 3, "Blind: may **miss** the cause.")]),
 R("Take home. {a}New ST elevation after bypass surgery means a failing graft. {b}Support with a balloon pump and image at once. {answer}Balloon pump and coronary angiography.",
   [("a", "New ST elevation after CABG: **a failing graft**"), ("b", "**Support**, then **image** at once")],
   "**Balloon pump** and **coronary angiography**"),
])
