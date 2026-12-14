from sb import *
from atlas import *
from propk import *
from lax import *

heart = lambda: lax(ring=True, sysmv="sam") + lx_ring(on=True) + lx_names()
sam = SVG(VB, heart() + lab("l-ot", 170, 300, ["outflow", "tract"], LXP["lvot"]))
ctl = (bag("vol", -40, 50, 130, 180, "#9CC3E6", .92, "fluid") + txt(-40, 304, "inotropes", cls="big", anchor="start", ident="ino")
       + '<path id="ino-x" d="M-48 290 H190" fill="none" stroke="%s" stroke-width="7" stroke-linecap="round"/>' % BAD
       + gauge("bp", -36, 344, 56, 140, "#C7392B", "", .35) + txt(36, 428, "pressure", cls="big", anchor="start"))
fix = SVG("-70 20 1030 950", heart() + ctl)

save(4, "Systolic anterior motion after repair", "4", [
 Q("The question. After a mitral repair with a twenty-eight millimetre ring, the echo off bypass shows severe regurgitation and systolic anterior motion. The best next step?",
   "Mitral repair: quadrangular resection, annular plication, **28 mm ring**. Off bypass: **severe MR** and **systolic anterior motion**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Give volume, discontinue inotropes, and increase blood pressure.",
   ["To replace the mitral valve with a prosthetic valve", "Re-repair the valve with a posterior leaflet sliding plasty", "Give volume, discontinue inotropes, and increase blood pressure", "Place an Alfieri stitch"], 2,
   "**Give volume, stop inotropes, raise the blood pressure**."),
 DIV,
 D("Drawn into the outflow",
   "{s}In systole the anterior leaflet is drawn into the outflow tract. {o}It blocks the outflow and holds the valve open, {l}so the valve leaks.",
   sam,
   [*lax_beat("sam", "open", ring=True, jet="mrp"), flow("#f-lx-out", color="#D9584A", r=7, count=3, dur=1.6),
    pulse("#lx-al", "s", times=2, note="The anterior leaflet is drawn into the outflow."),
    note("It blocks the outflow and holds the valve open.", "o"), note("So the valve leaks.", "l")]),
 D("Fill, calm, tighten",
   "{v}A small, empty, hard-squeezing ventricle draws the leaflet in. {f}So fill it, {i}stop the inotropes, {p}and raise the pressure it pumps against. {k}Most cases settle.",
   fix,
   [*lax_beat("sam", "open", ring=True, jet="mrp", until="k"), note("An empty, vigorous ventricle draws it in.", "v"),
    to("#volf", "f", attr=bag_set("vol", .3), dur=2.0, note="Fill the ventricle."),
    drw("#ino-x", "i", dur=.8, note="Stop the inotropes."),
    to("#bpf", "p", attr=gset(344, 140, .8), dur=1.6, note="Raise the afterload."),
    *lax_beat("closed", "open", ring=True, cue="k", note="Most cases settle.")]),
 WN("{b}A sliding plasty is for motion that persists. {d}An Alfieri stitch is a rescue, {a}and replacement the last resort.",
    [W("b", 1, "Only if it **persists**."), W("d", 3, "A **rescue** only."), W("a", 0, "The **last resort**.")]),
 R("Take home. {a}Systolic anterior motion after repair: medical measures first. {b}Revise the repair only if it persists. {answer}Volume, no inotropes, a higher pressure.",
   [("a", "SAM after repair: **medical measures first**"), ("b", "Revise the repair only if it **persists**")],
   "**Volume, no inotropes, higher pressure**"),
])
