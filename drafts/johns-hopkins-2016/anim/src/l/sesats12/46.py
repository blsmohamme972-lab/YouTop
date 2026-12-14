from sb import *
from atlas import *
from cabgk import *
from propk import *
from lvk import *

ST = {"antlat": "stunned", "inflat": "stunned"}; LAT = ("antlat", "inflat"); REST = [n for n in SEG if n not in LAT]
base = short_axis(ST) + sa_art("antlat", True) + txt(500, 484, "LV", cls="big") + lab("l-lat", 846, 620, ["lateral", "wall"], sa_pt("inflat")) + lab("l-sep", 30, 150, "septum", sa_pt("antsep"))
now = SVG("20 60 960 770", base)
later = SVG("20 60 960 900", base + timeline("tl", 160, 900, 680, [(0, "off bypass", ""), (.5, "hours", ""), (1, "days", "")]))

save(46, "Stunned myocardium", "46", [
 Q("The question. After an infarction a woman has emergency bypass surgery, with grafts to the left anterior descending and the obtuse marginal. Off bypass, her lateral wall is swollen and contracts poorly. What is this?",
   "ST elevation MI, then emergency CABG (LIMA to LAD, vein to OM). After bypass the **lateral wall is oedematous and hypocontractile**.", ask="This finding is consistent with?"),
 A("The answer is {reveal}C. {state}Stunned myocardium.",
   ["Hibernating myocardium", "Infarcted myocardium", "Stunned myocardium", "Border-zone myocardium"], 2,
   "**Stunned myocardium**: alive, reperfused, slow to recover."),
 DIV,
 D("Flow is back; the wall is not",
   "{v}The left ventricle in cross-section, beating. {l}The lateral wall was starved, briefly and severely, and now has its flow back. {s}It is alive, but swollen and weak: stunned by calcium overload and oxygen free radicals at reperfusion.",
   now,
   [*sa_beat(ST), flow("#f-sa-antlat", "l", color="#D9584A", r=7, count=5, dur=1.8, note="Flow is back, through the new graft."),
    pulse("#l-lat", "s", times=2, note="Alive, but swollen and weak: stunned.")]),
 D("It recovers by itself",
   "{h}Over hours to days the swelling settles, {k}and the wall moves again, by itself, {i}with inotropic support meanwhile if needed. {n}Nothing more has to be opened.",
   later,
   [*sa_beat(ST, only=REST, until="k"), *sa_beat(ST, only=LAT, until="h"), flow("#f-sa-antlat", color="#D9584A", r=7, count=5, dur=1.8),
    to("#tl-m", "h", x=680, dur=3.0), *sa_fix(LAT, "h", dur=1.5), *sa_beat({}, "k"), note("Hours to days: it moves again.", "k"),
    note("Inotropes in the meantime, if needed.", "i"), note("Nothing more has to be opened.", "n")]),
 WN("{a}Hibernating muscle is chronically underperfused and wakes after revascularisation. {b}Infarcted muscle is dead. {c}The border zone is the rim around an infarct.",
    [W("a", 0, "**Chronic** low flow; wakes after revascularisation."), W("b", 1, "**Dead**: later thin and scarred."), W("c", 3, "Only the **rim** around an infarct.")]),
 R("Take home. {a}Stunned: flow restored, function delayed. {b}Hibernating: flow still low, function asleep. {answer}Stunned myocardium.",
   [("a", "Stunned: **flow back**, function delayed"), ("b", "Hibernating: **flow low**, function asleep")],
   "**Stunned myocardium**"),
])
