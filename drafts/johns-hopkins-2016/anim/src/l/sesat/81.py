from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

V = "110 20 850 950"
curtain = SVG(V, lax(ring=True, sysmv="closed") + lx_ring(True) + lx_bite() + lx_names() + lab("l-nc", 560, 300, ["non-coronary", "cusp"], (466, 392)))
leak = SVG(V, lax(av="caught", ring=True, sysmv="closed") + lx_ring(True) + lx_bite() + lx_names())

save(81, "Distension after mitral repair", "81", [
 Q("The question. A man has a mitral repair with neochords and a complete annuloplasty ring. While weaning from bypass, the left ventricle distends. The most likely cause?",
   "P2 prolapse: mitral repair with neochords and a **complete annuloplasty ring**. Weaning from bypass: **significant left ventricular distension**.", ask="The most likely cause?"),
 A("The answer is {reveal}C. {state}Entrapment of the non-coronary cusp of the aortic valve.",
   ["Air in the right coronary artery", "Atrioventricular rupture", "Entrapment of the non-coronary cusp of aortic valve", "Injury to the circumflex coronary artery"], 2,
   "**A ring stitch has caught the non-coronary cusp**: acute aortic regurgitation."),
 DIV,
 D("Neighbours",
   "{n}The anterior mitral annulus and the aortic valve are neighbours, joined by a thin curtain. {s}A ring stitch placed there can bite the non-coronary cusp {h}and hold it back.",
   curtain,
   [cam(None, "n", view="300 240 330 369", dur=1.3), pulse("#lx-ac2", "n", times=2, note="Neighbours: the annulus and the aortic valve."),
    drw("#lx-bite", "s", dur=1.0, note="A ring stitch can bite the non-coronary cusp."),
    *lax_to("h", av="caught", ring=True, dur=.8, only=("ac1 path", "ac2 path"), note="The cusp is held: it cannot close.")]),
 D("The ventricle fills from the aorta",
   "{d}In diastole, blood falls back through the held cusp, {v}and the ventricle distends. {t}Echo shows the new aortic regurgitation. {x}The stitch is removed and replaced.",
   leak,
   [*lax_beat("closed", av="caught-open", ring=True, djet="ar", until="v", note="In diastole, blood falls back through the held cusp."),
    flow("#f-lx-ar", until="v", color="#C7392B", r=8, count=4, dur=1.0),
    *lax_to("v", lv="dilated", av="caught", ring=True, dur=1.4, note="The ventricle distends."),
    *lax_beat("closed", av="caught-open", lv="dilated", ring=True, djet="ar", cue="t", until="x", note="Echo: new aortic regurgitation."),
    hide("#lx-bite", "x"), to("#lx-jet-ar", "x", opacity=0, dur=.4), *lax_to("x", lv="normal", av="closed", ring=True, dur=1.2, note="The stitch is removed and replaced.")]),
 WN("{a}Air in the right coronary artery weakens the right ventricle. {b}An atrioventricular rupture bleeds. {d}A caught circumflex artery stops the lateral wall, without distension.",
    [W("a", 0, "Weakens the **right** ventricle."), W("b", 1, "It **bleeds**."), W("d", 3, "A **lateral wall** defect, no distension.")]),
 R("Take home. {a}Stitches in the anterior mitral annulus lie beside the aortic valve. {b}New aortic regurgitation after mitral surgery: a caught cusp. {answer}Entrapment of the non-coronary cusp.",
   [("a", "The anterior annulus lies **beside the aortic valve**"), ("b", "New AR after mitral surgery: **a caught cusp**")],
   "**Entrapment of the non-coronary cusp**"),
])
