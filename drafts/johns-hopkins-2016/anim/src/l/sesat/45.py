from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 950", heart_front() + stenosis("lm", .5, "tight") + graft("lima") + lab("l-g", 826, 880, ["patent", "LIMA"], (752, 520)))
ct = SVG("40 -80 920 860", chest_axial(adh=True) + lab("l-lima", 650, 110, "LIMA graft", (556, 160)) + lab("l-rv", 196, 250, ["right", "ventricle"], (520, 250)))

save(45, "Before a redo CABG", "45", [
 Q("The question. A man with a patent left mammary graft to the left anterior descending now has a tight left main lesion and needs a redo bypass operation. What comes next?",
   "Prior CABG with a **patent LIMA to the LAD**. Now a tight **left main** lesion: redo CABG is planned.", ask="The best next interventions?"),
 A("The answer is {reveal}A. {state}A CT scan with contrast, an echocardiogram and an assessment of the conduits.",
   ["CT with contrast, echocardiography, conduit assessment", "Fractional flow reserve, CT with contrast, echocardiography", "Intravascular ultrasound of the left main, CT, conduit assessment", "Nuclear stress testing, echocardiography, conduit assessment"], 0,
   "**CT with contrast, echocardiography** and **conduit assessment**."),
 DIV,
 D("The graft that must not be cut",
   "{g}The old mammary graft still feeds the left anterior descending. {m}With a tight left main, most of the left ventricle now depends on it. {c}Cut it at re-entry, and a large anterior infarction follows.",
   heart,
   [flow("#f-g-lima", "g", color="#D9584A", r=7), show("#l-g", "g"), cam("#st-lm", "m", pad=200), show("#st-lm", at=.6, pop=True), pulse("#st-lm", at=1.2, times=2),
    cam(cue="c"), pulse("#g-lima", "c", times=2, note="Injury at re-entry: a large anterior infarction.")]),
 D("What the CT shows",
   "{s}The CT shows how close the graft and the heart lie behind the sternum, {w}so the saw stops in time. {e}Echo shows the ventricle and valves; {v}the conduit study shows what grafts are left.",
   ct,
   [cam(None, "s", view="300 -70 400 400"), show("#l-lima, #l-rv", at=.6, stagger=.3), pulse("#cx-lima", at=1.2, times=2),
    to("#saw", "w", y=100, dur=1.6, note="The saw stops at the back table."),
    cam(cue="e"), note("Echo: the ventricle and the valves.", "e"), note("Conduits: which veins and arteries are left.", "v")]),
 WN("{a}Flow reserve and {b}intravascular ultrasound add nothing: the left main is clearly tight. {c}Nor does a stress test in unstable angina.",
    [W("a", 1, "The left main is **clearly** significant."), W("b", 2, "The same: nothing left to **measure**."), W("c", 3, "Unstable angina: **no** stress test needed.")]),
 R("Take home. {a}The patent graft behind the sternum is the danger. {b}Image it before the saw. {answer}CT, echo and conduit assessment.",
   [("a", "A patent LIMA **behind the sternum**: the danger"), ("b", "**CT** plans a safe re-entry")],
   "**CT, echocardiography, conduit assessment**"),
])
