from sb import *
from atlas import *
from propk import *
from lax import *

V = "110 20 850 950"
bite = SVG(V, lax(lv="dilated", ring=True, sysmv="closed", syslv="dilated") + lx_ring(True) + lx_bite() + lx_names() + lab("l-nc", 560, 300, ["aortic", "cusp"], (466, 392)))
fix = SVG(V, lax(av="caught", lv="dilated", ring=True, sysmv="closed", syslv="dilated") + lx_ring(True) + lx_bite() + lx_avr() + lx_names() + lab("l-nv", 560, 300, ["new", "valve"], (428, 386)))

save(32, "New aortic regurgitation after mitral repair", "32", [
 Q("The question. A woman with cardiomyopathy and an ejection fraction of thirty-five percent has a difficult mitral and tricuspid repair. The echo afterwards shows new aortic regurgitation. The best next step?",
   "Cardiomyopathy, **ejection fraction 35%**. Mitral and tricuspid repair; **exposure of the mitral valve was difficult**. Echo after the repair: **new aortic regurgitation**.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Resume bypass and replace the aortic valve.",
   ["Placement of intra-aortic balloon pump and inotropic support with epinephrine", "Volume administration and vasopressor support with neosynephrine", "Resumption of CPB and re-replacement of the mitral valve prosthesis", "Resumption of CPB and replacement of the aortic valve"], 3,
   "**Resume bypass** and **replace the aortic valve**."),
 DIV,
 D("A stitch in the wrong valve",
   "{n}The anterior mitral annulus is continuous with the aortic valve. {s}A ring stitch placed too deep there has caught an aortic cusp, {r}and the valve now leaks into a weak ventricle.",
   bite,
   [cam(None, "n", view="300 240 330 369", dur=1.3), pulse("#lx-ac2", "n", times=2, note="The annulus adjoins the aortic valve."),
    drw("#lx-bite", "s", dur=1.0, note="A deep ring stitch catches an aortic cusp."),
    *lax_to("s", av="caught", lv="dilated", ring=True, dur=.8, at=1.0, only=("ac1 path", "ac2 path")),
    cam(None, "r"), *lax_beat("closed", av="caught-open", lv="dilated", ring=True, djet="ar", cue="r", note="The valve leaks into a weak ventricle."),
    flow("#f-lx-ar", "r", color="#C7392B", r=8, count=4, dur=1.0)]),
 D("Back on bypass",
   "{c}No drug frees a tethered cusp, and this ventricle will not tolerate the leak. {v}So bypass is resumed, {w}the aortic valve is replaced, {z}and the leak is gone.",
   fix,
   [*lax_beat("closed", av="caught-open", lv="dilated", ring=True, djet="ar", until="v"), note("No drug frees a tethered cusp.", "c"),
    note("Bypass is resumed.", "v"), to("#lx-jet-ar", "v", opacity=0, dur=.3),
    hide("#lx-bite", "w"), hide("#lx-ac1", "w"), hide("#lx-ac2", "w"), cam(None, "w", view="300 240 330 369", dur=1.1), show("#lx-avr", "w", at=.3, note="The aortic valve is replaced."), show("#l-nv", "w", at=.6),
    cam(None, "z"), hide("#l-nv", "z"),
    *lax_beat("closed", "open", "dilated", ring=True, cue="z", note="The leak is gone."), *lx_avr_beat("z")]),
 WN("{a}A balloon pump is contraindicated in aortic regurgitation. {b}Volume and a vasopressor increase the leak. {c}The mitral valve was repaired, and is not the problem.",
    [W("a", 0, "**Contraindicated** in aortic regurgitation."), W("b", 1, "A vasopressor **increases** the leak."), W("c", 2, "The mitral repair is **not the problem**.")]),
 R("Take home. {a}New aortic regurgitation after mitral surgery: a stitch in a cusp. {b}Go back on bypass. {answer}Replace the aortic valve.",
   [("a", "New AR after mitral surgery: **a stitch in a cusp**"), ("b", "A weak ventricle **cannot tolerate** it")],
   "**Resume CPB, replace the aortic valve**"),
])
