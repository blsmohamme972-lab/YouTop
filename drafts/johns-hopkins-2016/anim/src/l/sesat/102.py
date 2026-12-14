from sb import *
from atlas import *
from propk import *
from lax import *
import mitralk as mk

sam = SVG(VB, lax(sysmv="sam") + lx_names() + lab("l-ot", 170, 300, ["outflow", "tract"], LXP["lvot"]))
plasty = SVG(mk.VB_MV, mk.mitral("p2prolapse", "cut-quad hole:quad sut-p2 plic") + lab("l-ao", 700, 92, ["aortic", "valve"], (578, 190)) + lab("l-p", 640, 928, "posterior leaflet", (520, 700)))

save(102, "Systolic anterior motion that persists", "102", [
 Q("The question. After a mitral repair for Barlow's disease, the anterior leaflet crosses the outflow tract, with a gradient, despite volume and beta-blockade. The best next step?",
   "Mitral repair for **Barlow's disease**. Echo: the anterior leaflet extends **across the outflow tract**, gradient raised **despite volume loading and beta-blockade**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Re-clamp the aorta and perform a posterior leaflet sliding plasty.",
   ["Administer an inotropic agent", "Insert an intra-aortic balloon pump", "Re-clamp the aorta and perform a posterior leaflet sliding plasty", "Re-clamp the aorta and place a smaller mitral annuloplasty ring"], 2,
   "**Re-clamp** and perform a **posterior leaflet sliding plasty**."),
 DIV,
 D("Drawn into the outflow",
   "{s}In each systole the anterior leaflet is drawn against the septum. {o}It blocks the outflow, and the valve leaks. {m}Medical measures have failed, so the repair itself must change.",
   sam,
   [*lax_beat("sam", "open", jet="mrp"), flow("#f-lx-out", color="#D9584A", r=7, count=3, dur=1.6),
    pulse("#lx-al", "s", times=2, note="The anterior leaflet is drawn to the septum."),
    note("It blocks the outflow, and the valve leaks.", "o"), note("Volume and beta-blockade have failed.", "m")]),
 D("A posterior leaflet that is too tall",
   "{t}The posterior leaflet is too tall, and pushes the line of closure forward. {c}A slice of it is removed, {l}and the two halves slide together, lower. {b}Closure moves back, away from the outflow.",
   plasty,
   [pulse("#p2", "t", times=2, note="A tall posterior leaflet pushes closure forward."),
    show("#cut-quad", "c", note="A slice of the posterior leaflet is removed."), show("#hole", "c", at=.9), hide("#cut-quad", "c", at=.9),
    to("#hole", "l", attr={"d": mk.HOLE["p2prolapse"]["shut"]}, dur=1.2), *mk.mv_to(to, "closed", frm="p2prolapse", cue="l", dur=1.3),
    hide("#hole", "l", at=1.2), show("#sut-p2", "l", at=1.1), show("#plic", "l", at=1.1), note("The two halves slide together: a lower leaflet.", "l"),
    pulse("#mv-coapt", "b", times=2, note="Closure moves back, away from the outflow.")]),
 WN("{a}An inotrope squeezes the ventricle harder: more obstruction. {b}A balloon pump unloads it: worse too. {d}A smaller ring pushes closure further forward.",
    [W("a", 0, "A harder squeeze: **more obstruction**."), W("b", 1, "Less afterload: **worse**."), W("d", 3, "Closure moves **further forward**.")]),
 R("Take home. {a}Persistent systolic anterior motion after repair: {b}lower the posterior leaflet. {answer}Re-clamp, and a posterior leaflet sliding plasty.",
   [("a", "SAM that **persists** after medical measures"), ("b", "**Lower** the posterior leaflet")],
   "**Posterior leaflet sliding plasty**"),
])
