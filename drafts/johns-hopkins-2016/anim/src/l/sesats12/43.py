from sb import *
from atlas import *
from cabgk import *
from propk import *
import ecgk

heart = SVG("0 0 1000 1240", heart_front() + ischemia("rca", .35) + graft("ao-om") + graft("lima")
            + txt(64, 966, "II, III", anchor="start", ident="t-v") + ecgk.strip("stemi", "ecg", x=60, y=990, w=880, h=230, secs=3.2, st=5))
cause = SVG("0 -70 1000 680", artery_long("normal") + txt(500, -16, "air", cls="big", ident="t-a") + txt(500, -16, "spasm", cls="big", ident="t-s") + txt(500, -16, "a blocked vessel", cls="big", ident="t-b"))

save(43, "ST elevation after CABG", "43", [
 Q("The question. Ten minutes after bypass surgery, with grafts to the left anterior descending and the obtuse marginal, a man has five millimetres of ST elevation in leads two and three. He is stable. The best next step?",
   "Ten minutes after CABG (LIMA to LAD, vein to OM): **5 mm ST elevation in II and III**. Haemodynamically **stable**, no arrhythmia.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Proceed to the catheterization laboratory.",
   ["Return to the operating room", "Place an intra-aortic balloon pump", "Proceed to the catheterization laboratory", "Observe and monitor the patient"], 2,
   "Proceed to the **catheterization laboratory**."),
 DIV,
 D("The wall that was not grafted",
   "{e}Leads two and three look at the inferior wall. {r}It is fed by the right coronary artery, which was not grafted. {i}That wall is now acutely ischaemic.",
   heart,
   [flow("#f-g-lima", color="#D9584A", r=7), flow("#f-g-ao-om", color="#D9584A", r=6), show("#t-v", "e"), drw("#ecg", "e", dur=2.2, note="ST elevation in II and III: the inferior wall."),
    pulse("#rca", "r", times=2, note="The right coronary artery: not grafted."), show("#isc-rca", "i", dur=1.0)]),
 D("Three causes, one test",
   "{a}Air may have entered the artery. {s}It may be in spasm. {b}Or it may be blocked. The bedside cannot tell these apart. {c}He is stable, so there is time: angiography names the cause {t}and treats it: nitrates for spasm, or opening the vessel.",
   cause,
   [flow("#f-al", "a", until="s", color="#FFFFFF", ring="#3F4D94", r=13, count=3, dur=1.2, note="Air: bubbles block the flow."), show("#t-a", "a"),
    hide("#t-a", "s", dur=.2), show("#t-s", "s"), *along_go("normal", "spasm", "s", dur=.9), note("Spasm: the wall clamps down.", "s"),
    hide("#t-s", "b", dur=.2), show("#t-b", "b"), *along_go("spasm", "occluded", "b", dur=.9), note("A clot blocks the vessel.", "b"),
    note("Stable: there is time for a diagnosis.", "c"),
    hide("#t-b", "t", dur=.2), *along_go("occluded", "stent", "t", dur=1.2), flow("#f-al", "t", at=1.0, color="#D9584A", r=8, count=5, note="Angiography names the cause, and treats it.")]),
 WN("{a}A blind return to theatre is for the unstable patient. {b}A balloon pump supports but does not diagnose. {c}Watching lets the muscle die.",
    [W("a", 0, "Blind: only for the **unstable** patient."), W("b", 1, "Supports, does **not diagnose**."), W("c", 3, "Lets the **muscle die**.")]),
 R("Take home. {a}New ST elevation after bypass surgery is ischaemia until proved otherwise. {b}Stable: angiography. Unstable: back to theatre. {answer}Proceed to the catheterization laboratory.",
   [("a", "New ST elevation: **acute ischaemia**"), ("b", "Stable: **angiography**. Unstable: theatre")],
   "The **catheterization laboratory**"),
])
