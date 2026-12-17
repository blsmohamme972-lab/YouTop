from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

PH = LVS["dysk"]["ph"]; base = lax(lv="dysk", scar=True, sysmv="tethered")
why = SVG(VB, base + lx_names() + lab("l-sc", 850, 780, "scar", LXP["scar"]))
ring = SVG("0 0 1000 1040", lx_fit(base + lx_ring() + lx_mvr(ph=PH) + lx_names()) + txt(150, 800, "Leak again within 2 years", anchor="start")
           + bars("b", 150, 866, 560, [("Ring repair", 59, "bad", "59%"), ("Replacement", 4, "good", "4%")], gap=104, vmax=100))

save(29, "Ischaemic MR with inferior dyskinesis", "29", [
 Q("The question. At bypass surgery, a man of seventy-three has inferior dyskinesis and severe functional mitral regurgitation. The best step after revascularisation?",
   "73 years, 3-vessel disease, old MI. EF 45% with **inferior dyskinesis**. TEE: **severe functional mitral regurgitation**.", ask="The best next step after revascularization?"),
 A("The answer is {reveal}A. {state}Chordal-sparing mitral valve replacement with a bioprosthesis.",
   ["Chordal-sparing mitral valve replacement using a bioprosthesis", "Mitral valve repair utilizing a partial semirigid annuloplasty ring",
    "Mitral valve replacement utilizing a mechanical prosthesis", "Repeat intra-operative TEE to re-access mitral regurgitation"], 0,
   "**Chordal-sparing replacement** with a bioprosthesis."),
 DIV,
 D("The wall pulls the leaflet",
   "{w}His inferior wall is scar. It bulges out with each beat {p}and drags its papillary muscle along. {t}The posterior leaflet is held down and cannot close.",
   why,
   [*lax_beat("tethered", lv="dysk", jet="mrp"), pulse("#lx-scar", "w", times=2, note="Scar: it bulges out in systole."),
    pulse("#lx-pm2", "p", times=2, note="The papillary muscle is dragged outwards."),
    pulse("#lx-pl", "t", times=2, note="Posterior leaflet tethered: it cannot close."), flow("#f-lx-mrp", "t", color="#C7392B", r=8, count=4, dur=.9)]),
 D("A ring does not release it",
   "{r}A ring narrows the annulus, {k}and at first the valve closes. {l}But the leaflet stays tethered, and within two years over half of repairs leak again. {v}Replacement, {b}with the chords kept, lasts.",
   ring,
   [show("#lx-ring", "r"), *lax_to("r", lv="dysk", ring=True, dur=.7, note="A ring narrows the annulus."),
    *lax_beat("closed", lv="dysk", ring=True, cue="k", until="l"),
    *lax_beat("tethered", lv="dysk", ring=True, cue="l", until="v", jet="mrp", note="Still tethered: the leak returns."), *grow("b", 0, "l"),
    hide("#lx-ring", "v", dur=.3), *lax_to("v", mv="spared", lv="dysk", dur=.6), show("#lx-mvr", "v", note="Replacement."), *grow("b", 1, "v"),
    *lax_beat("spared", lv="dysk", cue="b"), *lx_mvr_beat("b", ph=PH), note("Chords kept: durable.", "b")]),
 WN("{b}A partial ring leaves the tethering. {c}A mechanical valve means warfarin for life, and at his age tissue is enough. {d}Anaesthesia makes leaks look smaller, so this one is truly severe.",
    [W("b", 1, "The **tethering** remains."), W("c", 2, "Lifelong **warfarin**, no gain at 73."), W("d", 3, "Severe under anaesthesia is **truly severe**.")]),
 R("Take home. {a}Functional regurgitation is a disease of the ventricle. {b}When severe with basal dyskinesis, replace and spare the chords. {answer}Chordal-sparing replacement with a bioprosthesis.",
   [("a", "Functional MR: a disease of the **ventricle**"), ("b", "Severe, basal dyskinesis: **replace**, spare the chords")],
   "**Chordal-sparing bioprosthetic MVR**"),
])
