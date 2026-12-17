from sb import *
from atlas import *
from propk import *
from rootk import *

sick = SVG(VB_RK, aroot() + lab("l-s", 700, 470, "sinus", (CX + 196, Y1 - 120)) + lab("l-a", 186, 600, "annulus", (CX - 100, Y1), anchor="end"))
david = SVG(VB_RK, aroot("aneurysm", p=rk_graft("reimplant")) + lab("l-g", 700, 300, "graft", (CX + 92, 330)) + lab("l-n", 186, 600, ["annulus,", "held"], (CX - 92, Y1 + 12), anchor="end"))
yacoub = SVG(VB_RK, bare(aroot("remodel", p=rk_graft("remodel", on=True))) + lab("l-f", 186, 566, ["annulus,", "free"], (CX - 82, Y1 - 6), anchor="end"))

save(26, "Marfan root with good cusps: reimplantation", "26", [
 Q("The question. A young man with Marfan syndrome has an acute type A dissection, a five point eight centimetre root, and a normal valve that leaks mildly. The best operation?",
   "Marfan syndrome, 26 years old. **Acute type A dissection**; **root 5.8 cm**, ascending 4.8 cm, arch 3.8 cm. **Trileaflet valve**, mild-moderate regurgitation.", ask="The most appropriate management?"),
 A("The answer is {reveal}A. {state}Valve-sparing root replacement by reimplantation, with the ascending aorta and hemi-arch.",
   ["Ascending and hemi-arch replacement, valve-sparing root replacement by re-implantation", "Ascending and hemi-arch replacement, valve-sparing root replacement by remodeling",
    "Supracoronary ascending and hemi-arch replacement with aortic valve resuspension", "Supracoronary ascending and hemi-arch replacement with mechanical aortic valve replacement"], 0,
   "**Valve-sparing root replacement by reimplantation**, with ascending and hemi-arch."),
 DIV,
 D("Good cusps in a sick root",
   "{m}In Marfan syndrome the whole root is abnormal. {d}As it widens, the normal cusps are pulled apart, {l}and the valve leaks.",
   sick,
   [*rk_beat("normal", until="d"), note("Marfan: the whole root is abnormal.", "m"),
    *rk_to("aneurysm", "d", dur=2.0, note="It widens; the cusps are pulled apart."), show("#l-s", "d", at=2.0), show("#l-a", "d", at=2.0),
    *rk_beat("aneurysm", "l", jet=True, note="The valve leaks.")]),
 D("The valve goes inside a graft",
   "{c}The sinuses are cut away; the cusps are kept. {g}The valve is sewn inside a graft that reaches below the annulus, {f}so the annulus cannot widen later.",
   david,
   [to("#rk", "c", opacity=.3, dur=1.0, note="The sinuses are cut away; the cusps stay."),
    *rk_to("tube", "g", dur=1.4), to("#rk", "g", opacity=0, dur=.8), to("#rk-g-reimplant", "g", opacity=1, dur=1.0, at=.5, note="The valve is sewn inside a graft."), show("#l-g", "g", at=1.2),
    show("#l-n", "f"), *rk_beat("tube", "f", note="The annulus is held: it cannot widen.")]),
 D("Why not remodelling",
   "{r}Remodelling sews the graft above the annulus, {w}which stays free to widen: the leak returns.",
   yacoub,
   [*rk_beat("remodel", until="w"), note("Remodelling: sewn above the annulus.", "r"), show("#l-f", "r", at=.8),
    to("#rk-arrows", "w", opacity=1, dur=.5, note="The free annulus widens; the leak returns."),
    to("#rk-L path", "w", attr={"d": cusps_d("apart", 92)[0]}, dur=1.2, at=.6), to("#rk-R path", "w", attr={"d": cusps_d("apart", 92)[1]}, dur=1.2, at=.6),
    to("#rk-jet", "w", opacity=.8, dur=.5, at=1.6)]),
 WN("{b}So remodelling fails in Marfan syndrome. {c}A supracoronary graft leaves the diseased root. {d}A mechanical valve sacrifices a good valve.",
    [W("b", 1, "The annulus **dilates** later."), W("c", 2, "Leaves the **diseased root**."), W("d", 3, "Sacrifices a **good valve**.")]),
 R("Take home. {a}A Marfan root with good cusps: keep the valve, {b}and hold the annulus inside the graft. {answer}Reimplantation.",
   [("a", "Marfan root, good cusps: **spare the valve**"), ("b", "Reimplantation **holds the annulus**")],
   "**Valve-sparing reimplantation**, ascending, hemi-arch"),
])
