from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

ven = SVG(VB, lax(sysmv="tethered", syslv="dilated") + lx_names())
G = '<g transform="translate(205,-6) scale(.66)">' + lax(lv="dilated", la="big", ring=True, sysmv="tethered") + lx_ring(True) + '</g>'
trial = SVG("0 0 1000 1010", G + txt(40, 76, "After ring repair", anchor="start")
            + bars("b", 150, 740, 560, [("Ring repair: leak again at 1 year", 33, "amb", "33%"), ("Ring repair: at 2 years", 59, "bad", "59%"), ("Replacement: at 2 years", 4, "good", "4%")], gap=104, vmax=100))

save(54, "Severe ischaemic MR at CABG", "54", [
 Q("The question. A man of seventy-six has three-vessel disease and a poor ventricle. Echo shows severe mitral regurgitation with a central jet and slight posterior leaflet prolapse. The best next step?",
   "76 years, angina and dyspnoea. **3-vessel disease**, EF 40%. **Severe mitral regurgitation, central jet**, slight prolapse of the posterior leaflet.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Bypass grafting plus chordal-sparing mitral valve replacement.",
   ["CABG plus mitral valve (MV) repair with a complete annuloplasty band", "CABG plus chordal sparing MV replacement",
    "Percutaneous catheter intervention and a transcatheter MV procedure", "CABG plus MV repair with triangular resection and an annuloplasty band"], 1,
   "**CABG plus chordal-sparing mitral valve replacement**."),
 DIV,
 D("A central jet, near-normal leaflets",
   "{d}His damaged ventricle has widened, {p}moving the papillary muscles apart. {t}Both leaflets are pulled down, so they meet too low {j}and leak in the centre. {n}The leaflets are innocent.",
   ven,
   [*lax_to("d", lv="dilated", la="big", dur=1.3, note="The damaged ventricle widens."),
    pulse("#lx-pm1, #lx-pm2", "p", times=2, note="The papillary muscles move apart."),
    *lax_beat("tethered", lv="dilated", cue="t", jet="mr", note="Both leaflets pulled down: they meet too low."),
    flow("#f-lx-mr", "j", color="#C7392B", r=8, count=4, dur=.9), note("The leaflets are nearly normal: not the cause.", "n")]),
 D("Repair or replace: the trial",
   "{s}A randomised trial compared ring repair with replacement. Survival was the same. {o}But after repair a third leaked again within a year, {w}and over half within two. {r}After replacement, almost none.",
   trial,
   [*lax_beat("closed", lv="dilated", ring=True, until="o", note="Survival: the same in both groups."),
    *lax_beat("tethered", lv="dilated", ring=True, cue="o", jet="mr"), *grow("b", 0, "o"), *grow("b", 1, "w"), *grow("b", 2, "r")]),
 WN("{a}A band alone often fails here. {c}Stents with a catheter valve procedure are less complete than surgery. {d}Triangular resection treats a prolapse that is not the cause.",
    [W("a", 0, "A band alone **often fails** here."), W("c", 2, "**Less complete** than surgery in 3-vessel disease."), W("d", 3, "The prolapse is **not the cause**.")]),
 R("Take home. {a}A central jet through normal leaflets in a damaged ventricle is ischaemic regurgitation. {b}When severe, replace and spare the chords. {answer}Bypass grafting plus chordal-sparing replacement.",
   [("a", "Central jet, normal leaflets, damaged ventricle: **ischaemic MR**"), ("b", "Severe: **replace**, sparing the chords")],
   "**CABG plus chordal-sparing MVR**"),
])
