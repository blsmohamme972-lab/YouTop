from sb import *
from atlas import *
from propk import *
import lax as L
from lax import lax, lax_beat, lax_to

RED = "#D9584A"; GY, GH = 330, 380
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
def pic(f):
    o = lax("open", "leak") + L.lx_names()
    o += '<g id="gp">' + gauge("ed", -30, GY, 64, GH, "#8E5C80", "", f) + '</g>' + txt(-50, 240, "end-diastolic", "big", anchor="start") + txt(-50, 290, "pressure", "big", anchor="start")
    o += lab("l-lung", 690, 62, ["backs up to", "the lungs"], (884, 196), size="big")
    o += fp("f-ar", "M404 170 C412 280 420 350 425 392 C428 460 440 560 496 720") + fp("f-mv", "M660 250 C660 360 650 430 640 480 C628 560 600 640 580 720") + fp("f-pv", "M700 262 C780 244 830 214 900 192")
    return SVG("-70 20 1040 950", o)
d1, d2 = pic(.25), pic(.88)

save(118, "Acute aortic regurgitation", "118", [
 Q("The question. A man with aortic valve endocarditis develops acute aortic regurgitation. In response, the left ventricle does what?",
   "Aortic valve endocarditis, then **acute aortic regurgitation**. In response to the regurgitation, the left ventricle...", ask="What happens in the left ventricle?"),
 A("The answer is {reveal}C. {state}Its end-diastolic pressure rises.",
   ["Has decreased systolic stroke volume", "Has increased blood volume during systole", "Increases end-diastolic pressure", "Pressure overloads"], 2,
   "Its **end-diastolic pressure rises**."),
 DIV,
 D("No time to stretch",
   "{r}In diastole blood pours back through the leaking valve, {f}on top of the normal filling from the atrium. {s}The ventricle has had no time to dilate: it is small and stiff for this volume, {p}so its end-diastolic pressure climbs steeply, {l}and backs up into the lungs.",
   d1,
   [*lax_beat(mv="closed", av="open", lv="normal", djet="ar", dur=.5),
    flow("#f-ar", "r", color=RED, r=7, count=3, dur=1.5, note="Blood pours back through the leaking valve,"),
    flow("#f-mv", "f", color=RED, r=7, count=3, dur=1.5, note="on top of normal filling from the atrium."),
    pulse("#lx-n-lv", "s", times=2, note="No time to dilate: small and stiff."),
    to("#edf", "p", attr=gset(GY, GH, .88), dur=1.6, note="End-diastolic pressure climbs steeply,"),
    show("#l-lung", "l"), flow("#f-pv", "l", color="#8E5C80", r=7, count=3, dur=1.4, note="and backs up into the lungs.")]),
 D("A slow leak is different",
   "{c}When the leak develops slowly, the ventricle dilates and becomes compliant: {h}it holds the same volume at a near-normal pressure. {a}That is why acute regurgitation is the emergency.",
   d2,
   [*lax_beat(mv="closed", av="open", lv="normal", djet="ar", dur=.5, until="c"),
    *lax_to("c", mv="open", av="leak", lv="dilated", dur=1.8, note="A slow leak: the ventricle dilates."),
    *lax_beat(mv="closed", av="open", lv="dilated", cue="h", djet="ar", dur=.5),
    to("#edf", "h", attr=gset(GY, GH, .34), dur=1.6, note="Same volume, near-normal pressure."),
    note("Acute regurgitation is the emergency.", "a")],
   hidden=["#l-lung"]),
 WN("{a}The total stroke volume goes up, not down. {b}The extra blood arrives in diastole, not systole. {d}And this is a volume load, not a pressure load.",
    [W("a", 0, "Total stroke volume **rises**."), W("b", 1, "The extra volume comes in **diastole**."), W("d", 3, "A **volume** load, not a pressure load.")]),
 R("Take home. {a}Acute aortic regurgitation floods a ventricle that cannot stretch. {b}Filling pressure soars, and the lungs flood. {answer}End-diastolic pressure rises.",
   [("a", "A flood into a ventricle that **cannot stretch**"), ("b", "Filling pressure soars: **pulmonary oedema**")],
   "**End-diastolic pressure rises**"),
])
