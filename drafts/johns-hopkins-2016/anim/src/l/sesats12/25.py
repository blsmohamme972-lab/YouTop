from sb import *
from atlas import *
from propk import *
from lax import *

heart = lambda: lax(lv="small", ring=True, sysmv="sam", syslv="small") + lx_ring(on=True) + lx_names()
sam = SVG(VB, heart() + lab("l-ot", 170, 300, ["outflow", "tract"], LXP["lvot"]))
fill = SVG("-70 20 1030 950", heart() + bag("vol", -40, 60, 160, 200, "#9CC3E6", .92, "volume"))

save(25, "Systolic anterior motion: volume first", "25", [
 Q("The question. After a mitral repair with posterior resection and a full band, the echo after bypass shows systolic anterior motion of the anterior leaflet. The best next step?",
   "Mitral repair: **quadrangular resection, annular plication, full annuloplasty band**. Echo after bypass: **systolic anterior motion**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Volume resuscitation.",
   ["Revision of the MV repair and folding annuloplasty", "MV replacement with a mechanical valve", "Volume resuscitation", "Placement of an intra-aortic balloon pump"], 2,
   "**Volume resuscitation** comes first."),
 DIV,
 D("What the echo shows",
   "{s}The anterior leaflet is drawn into the outflow tract in systole. {o}The outflow is obstructed, {l}and the valve leaks backwards.",
   sam,
   [*lax_beat("sam", "open", "small", ring=True, jet="mrp", dur=.38), flow("#f-lx-out", color="#D9584A", r=7, count=3, dur=1.6),
    pulse("#lx-al", "s", times=2, note="The leaflet is drawn into the outflow."),
    note("The outflow is obstructed.", "o"), note("And the valve leaks backwards.", "l")]),
 D("A small, empty ventricle",
   "{u}Just after bypass the ventricle is small, underfilled, and contracting hard: that draws the leaflet in. {f}Volume fills the ventricle out, {k}the leaflet stays in its place, and most cases resolve.",
   fill,
   [*lax_beat("sam", "open", "small", ring=True, jet="mrp", dur=.38, until="f"), note("Small, underfilled, contracting hard.", "u"),
    to("#volf", "f", attr=bag_set("vol", .25), dur=2.4, note="Volume fills the ventricle out."),
    *lax_to("f", lv="normal", ring=True, dur=2.0, at=.3),
    *lax_beat("closed", "open", ring=True, cue="k", note="The leaflet stays in its place.")]),
 WN("{a}Revision is for motion that persists after medical measures. {b}Replacement is the last resort. {d}A balloon pump lowers the afterload and worsens the obstruction.",
    [W("a", 0, "Only if it **persists**."), W("b", 1, "The **last resort**."), W("d", 3, "Less afterload: **more obstruction**.")]),
 R("Take home. {a}Systolic anterior motion after repair: fill the ventricle first, {b}stop inotropes, raise afterload, slow the heart. {answer}Volume resuscitation.",
   [("a", "SAM after repair: **fill the ventricle**"), ("b", "Stop inotropes, raise afterload, slow the heart")],
   "**Volume resuscitation**"),
])
