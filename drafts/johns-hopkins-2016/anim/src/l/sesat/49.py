from sb import *
from atlas import *
from propk import *
from clink import peri, peri_to, h4_to, h4_valves, press

d1 = SVG("70 70 840 900", peri("normal", calc=True))
leg = ('<path d="M250 668 L304 668" stroke="#D9584A" stroke-width="7" stroke-linecap="round"/>' + txt(316, 680, "left ventricle", anchor="start")
       + '<path d="M560 668 L614 668" stroke="#5B6EBA" stroke-width="7" stroke-linecap="round"/>' + txt(626, 680, "right ventricle", anchor="start"))
d2 = SVG("0 0 1000 720", txt(260, 84, "constriction", cls="big") + press("a", 60, 176, 400, 300) + txt(740, 84, "restriction", cls="big") + press("b", 540, 176, 400, 300, "restriction")
         + txt(260, 548, "discordant", cls="big", ident="r1") + txt(740, 548, "concordant", cls="big", ident="r2") + txt(740, 600, "left above right", ident="r3") + leg)

save(49, "Restriction or constriction after radiation", "49", [
 Q("The question. Heart failure after mediastinal radiation. At catheterisation the left ventricular end-diastolic pressure is above the right, and the ventricular pressures are concordant. The diagnosis?",
   "Past **mediastinal radiation**; heart failure with an S3. Doppler: minimal respiratory variation in filling. Catheter: **LVEDP > RVEDP**, **no ventricular interdependence**, **concordant** left and right ventricular pressures.", ask="The principal diagnosis?"),
 A("The answer is {reveal}D. {state}Restrictive cardiomyopathy.",
   ["Interstitial pulmonary fibrosis", "Pericardial constriction", "Recurrent infiltrative cardiac lymphoma", "Restrictive cardiomyopathy"], 3,
   "**Restrictive cardiomyopathy**, not constriction."),
 DIV,
 D("A rigid shell, or stiff muscle?",
   "{c}Radiation can scar the pericardium into a rigid shell: constriction. {r}Or it can stiffen the muscle itself: restriction. {b}Both limit filling and look alike at the bedside.",
   d1,
   [*[loop(sel, attr={"d": d}, dur=.5) for sel, d in h4_valves("closed").items()],
    *[to(sel, "c", attr=a, dur=1.6) for sel, a in peri_to("thick").items()], show("#calc", "c", at=1.0), note("Constriction: a rigid shell.", "c"),
    hide("#calc", "r"), *[to(sel, "r", attr=a, dur=1.2) for sel, a in peri_to("normal").items()], *[to(sel, "r", attr={"d": d}, dur=1.6, at=.6) for sel, d in h4_to("restrictive").items()],
    note("Restriction: the muscle itself is stiff.", "r"), note("Both limit filling and look alike.", "b")],
   hidden=["#calc"]),
 D("Breathing tells them apart",
   "{k}In constriction the shell couples the ventricles: equal diastolic pressures, and in inspiration one peak falls as the other rises. {s}In restriction both peaks fall together, {l}and the left diastolic pressure stays above the right.",
   d2,
   [drw("#a-lv", "k", dur=2.6, ease="none", note="Constriction: equal diastolic pressures."), drw("#a-rv", "k", dur=2.6, ease="none"),
    to("#a-el, #a-er", "k", opacity=1, dur=.8, at=4.2, note="One peak falls as the other rises."), show("#r1", "k", at=7.0),
    drw("#b-lv", "s", dur=2.4, ease="none", note="Restriction: both peaks fall together."), drw("#b-rv", "s", dur=2.4, ease="none"),
    to("#b-el, #b-er", "s", opacity=1, dur=.8, at=2.4), show("#r2", "s", at=2.8),
    show("#r3", "l", note="The left diastolic pressure is higher.")]),
 WN("{a}Pulmonary fibrosis does not raise the left filling pressure. {b}Constriction gives equal pressures and discordant peaks. {c}Nothing suggests recurrent lymphoma.",
    [W("a", 0, "Left filling pressure **would be normal**."), W("b", 1, "**Equal** pressures, **discordant** peaks."), W("c", 2, "Nothing suggests **tumour**.")]),
 R("Take home. {a}Discordant peaks, equal pressures: constriction. {b}Concordant, left above right: restriction. {answer}Restrictive cardiomyopathy.",
   [("a", "**Discordant**, equal pressures: constriction"), ("b", "**Concordant**, left above right: restriction")],
   "**Restrictive cardiomyopathy**"),
])
