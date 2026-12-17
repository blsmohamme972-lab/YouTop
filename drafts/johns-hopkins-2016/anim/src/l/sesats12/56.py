from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

DUSK = "#8E8494"; RD = "#D9584A"
two = SVG(VB, lax(sysmv="rupture") + lx_feeders() + lx_names() + lab("l-al", 170, 936, "anterolateral", LXP["pm1"]) + lab("l-pm", 720, 906, "posteromedial", LXP["pm2"]))
fix = SVG(VB, lax(torn=True, sysmv="rupture") + '<path id="re" d="M702 654 C690 664 676 676 664 688" fill="none" stroke="#2F6FA8" stroke-width="6" stroke-linecap="round"/>' + lx_mvr() + lx_names())

save(56, "Papillary muscle rupture: one artery", "56", [
 Q("The question. A woman is in shock two days into an infarction, with an occluded dominant circumflex artery, three-vessel disease and severe mitral regurgitation. A balloon pump is in place. The best management of the regurgitation?",
   "Shock, 2 days of chest pain. **Occluded dominant circumflex**, 90% LAD and RCA. **Severe mitral regurgitation**. Balloon pump in place.", ask="The best management of the MR?"),
 A("The answer is {reveal}D. {state}Mitral valve replacement.",
   ["Placement of mitral clip in catheterization laboratory", "Mitral valve repair with quadrangular resection and annuloplasty ring", "Reimplantation of ruptured papillary muscle", "Mitral valve replacement"], 3,
   "**Mitral valve replacement**, with the remaining chords kept."),
 DIV,
 D("One artery feeds that muscle",
   "{t}Two muscles hold the valve. {a}The anterolateral has two arteries. {p}The posteromedial has one, from the dominant artery. {o}Hers is occluded: {r}the muscle died {x}and tore: {y}the leaflet flails.",
   two,
   [*lax_beat(until="x"), pulse("#lx-pm1, #lx-pm2", "t", times=1),
    flow("#f-lx-fd1a", "a", color=RD, r=6, count=3, dur=1.1), flow("#f-lx-fd1b", "a", color=RD, r=6, count=3, dur=1.1), note("Anterolateral: two arteries.", "a"),
    flow("#f-lx-fd2", "p", until="o", color=RD, r=6, count=3, dur=1.0), note("Posteromedial: a single artery.", "p"),
    show("#lx-occ", "o"), to("#lx-pm2, #lx-pmh", "r", fill=DUSK, dur=.8, note="No flow: the muscle dies."),
    *lax_to("x", torn=True, dur=.5), show("#lx-pmh", "x"),
    *lax_beat("rupture", cue="y", torn=True, jet="mra", note="Rupture: acute severe regurgitation.")]),
 D("Dead muscle holds no stitch",
   "{s}Sewing the head back needs living tissue: {x}stitches cut through dead muscle. {v}In shock she needs one quick, reliable operation: a new valve, {c}the remaining chords kept, with bypass grafts.",
   fix,
   [to("#lx-pm2, #lx-pmh", fill=DUSK, dur=.01), *lax_beat("rupture", torn=True, jet="mra", until="s"),
    drw("#re", "s", dur=.9, note="Reimplantation: a stitch into the stump."),
    hide("#re", "x", dur=.4, note="It cuts through dead muscle."), pulse("#lx-pm2", "x", times=2),
    hide("#lx-pl, #lx-pmh, #lx-c3, #lx-c4", "v", dur=.4), *lax_to("v", mv="spared", torn=True, dur=.6, only=("al path", "c1", "c2")), show("#lx-mvr", "v", note="Replacement: quick and reliable."),
    *lax_beat("spared", cue="c", torn=True), *lx_mvr_beat("c"), flow("#f-lx-out", "c", color=RD, r=8, count=4, dur=1.2), note("Remaining chords kept; grafts added.", "c")]),
 WN("{a}A clip leaves the coronaries untreated. {b}Resection with a ring is a repair for degenerative prolapse. {c}A muscle sewn back into dead tissue tears out again.",
    [W("a", 0, "Coronaries left **untreated**."), W("b", 1, "A repair for **degenerative** prolapse."), W("c", 2, "Dead muscle **holds no stitch**.")]),
 R("Take home. {a}The posteromedial papillary muscle has a single blood supply. {b}When it ruptures: replace the valve, urgently, and graft. {answer}Mitral valve replacement.",
   [("a", "Posteromedial muscle: a **single** blood supply"), ("b", "Rupture: **replace** the valve, urgently, and graft")],
   "**Mitral valve replacement**"),
])
