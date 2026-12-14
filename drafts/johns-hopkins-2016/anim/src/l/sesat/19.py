from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

DUSK = "#8E8494"; RD = "#D9584A"
tear = SVG(VB, lax(sysmv="rupture") + lx_feeders(("fd2",)) + lx_names() + lab("l-pm", 800, 870, ["papillary", "muscle"], LXP["pm2"]))
fix = SVG(VB, lax(torn=True, sysmv="rupture") + lx_mvr() + lx_names())
cabg = SVG("0 0 1000 950", heart_front() + stenosis("lad", .25, "tight") + stenosis("rca", .3, "occluded") + beyond("rca", .3) + graft("lima") + graft("ao-rca"))

save(19, "Papillary muscle rupture", "19", [
 Q("The question. A diabetic woman is in pulmonary oedema, with severe mitral regurgitation from a ruptured papillary muscle. Her right coronary artery is occluded and the left anterior descending narrowed. The best next management?",
   "Acute **pulmonary oedema**. Echo: severe mitral regurgitation from a **ruptured papillary muscle**. Occluded right coronary artery, severe LAD stenosis.", ask="The best next management?"),
 A("The answer is {reveal}A. {state}Chordal-sparing mitral valve replacement, with bypass grafting.",
   ["Chordal-sparing mitral valve replacement and coronary artery bypass grafting", "Mitral valve repair with construction of neochords and undersized mitral annuloplasty",
    "Percutaneous coronary intervention with a drug-eluting stent to right coronary artery", "Percutaneous mitral valve repair and placement of intra-aortic balloon pump"], 0,
   "**Chordal-sparing mitral valve replacement** and CABG."),
 DIV,
 D("A muscle torn through",
   "{n}A papillary muscle lives on small arteries. {i}The occluded right coronary artery starved this one: {r}it died and tore. {f}Its leaflet flails into the atrium, {j}and blood pours back.",
   tear,
   [*lax_beat(until="r"), flow("#f-lx-fd2", until="i", color=RD, r=6, count=3, dur=1.0),
    show("#lx-occ", "i"), to("#lx-pm2, #lx-pmh", "i", fill=DUSK, dur=1.0, note="No flow: the muscle dies."),
    *lax_to("r", torn=True, dur=.5, note="It tears through."), show("#lx-pmh", "r"),
    *lax_beat("rupture", cue="f", torn=True, jet="mra", note="The leaflet flails into the atrium."),
    flow("#f-lx-mra", "j", color="#C7392B", r=8, count=4, dur=.9), note("Torrential regurgitation: pulmonary oedema.", "j")]),
 D("Replace it, keep the chords",
   "Dead muscle holds no stitch. {v}So the valve is replaced, {c}and the remaining chords are kept to preserve the ventricle's shape.",
   fix,
   [to("#lx-pm2, #lx-pmh", fill=DUSK, dur=.01), *lax_beat("rupture", torn=True, jet="mra", until="v", note="Dead muscle holds no stitch: a repair fails."),
    hide("#lx-pl, #lx-pmh, #lx-c3, #lx-c4", "v", dur=.4), *lax_to("v", mv="spared", torn=True, dur=.6, only=("al path", "c1", "c2")), show("#lx-mvr", "v", note="A new valve."),
    *lax_beat("spared", cue="c", torn=True), *lx_mvr_beat("c"), flow("#f-lx-out", "c", color=RD, r=8, count=4, dur=1.2),
    pulse("#lx-c1, #lx-c2", "c", times=2, note="Chords kept: the ventricle keeps its shape.")]),
 D("And graft both arteries",
   "{l}The left anterior descending {r}and the right coronary artery are grafted as well.",
   cabg,
   [to("#laa", opacity=.25, dur=.01), *sew("lima", "l", note="Mammary artery to the LAD."), *sew("ao-rca", "r", note="Vein to the right coronary artery."), hide("#by-rca", "r", at=1.2)]),
 WN("{b}New chords and a ring need healthy muscle. {c}A stent leaves the valve torn. {d}A clip with a balloon pump does not restore its support.",
    [W("b", 1, "Needs **healthy muscle** to hold."), W("c", 2, "The valve stays **torn**."), W("d", 3, "Does not **restore the support**.")]),
 R("Take home. {a}Papillary muscle rupture: replace the valve, sparing the chords. {b}Graft the coronaries too. {answer}Chordal-sparing replacement with bypass grafting.",
   [("a", "Papillary muscle rupture: **replace**, spare the chords"), ("b", "**Graft** the coronaries at the same operation")],
   "**Chordal-sparing MVR and CABG**"),
])
