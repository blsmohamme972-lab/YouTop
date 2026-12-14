from sb import *
from atlas import *
from propk import *
from lax import *

RED = "#D9584A"; LEAK = "#A32E22"; VBL = "150 20 810 950"
d1 = SVG(VBL, lax("open", "leak", "dilated", sysmv="dilated", syslv="dilated") + lx_names())
d2 = SVG(VBL, lax("open", "closed", "dilated", ring=True, sysmv="closed", syslv="dilated") + lx_ring(True) + lx_avr(on=True) + lx_names(ao=None)
         + lab("l-ao", 520, 70, ["aorta 3.7 cm:", "under 4.5, it stays"], (414, 150)))

save(95, "Two leaking valves and a 3.7 cm aorta", "95", [
 Q("The question. An athlete with a bicuspid valve tires on exercise. He has severe aortic regurgitation, mitral regurgitation, and an aorta of three point seven centimetres. The best operation?",
   "Age 56, bicuspid valve, worse on exercise. **Severe aortic regurgitation**, LV 65/45 mm. **Mitral regurgitation** with pulmonary vein flow reversal. Ascending aorta **3.7 cm**.", ask="The best operation?"),
 A("The answer is {reveal}B. {state}Aortic valve replacement, with mitral valve repair.",
   ["Aortic valve and ascending aortic replacement", "Aortic valve replacement and mitral valve repair", "Aortic valve, ascending aortic replacement, and mitral valve repair", "Isolated aortic valve replacement"], 1,
   "**Aortic valve replacement** plus **mitral repair**."),
 DIV,
 D("Two valves leak",
   "{a}In diastole the bicuspid valve lets blood fall back: severe, with symptoms. It must be replaced. {m}In systole the mitral valve leaks too, reversing flow in the pulmonary veins: {l}it is repaired at the same operation.",
   d1,
   [*lax_beat("dilated", "open", "dilated", jet="mr", djet="ar"),
    flow("#f-lx-ar", "a", color=LEAK, r=6, count=3, dur=1.3, until="m", note="Severe aortic regurgitation: replace."),
    flow("#f-lx-mr", "m", color=LEAK, r=6, count=3, dur=1.3, note="Mitral leak; pulmonary vein flow reverses."),
    note("Repaired at the same operation.", "l")]),
 D("The aorta stays",
   "{v}A new aortic valve, {r}and a ring for the mitral. {o}A bicuspid aorta is replaced at four point five centimetres during other heart surgery: {s}at three point seven, his stays.",
   d2,
   [*lax_beat("closed", "open", "dilated", ring=True), *lx_avr_beat(),
    flow("#f-lx-out", color=RED, r=6, count=3, dur=2.2),
    pulse("#lx-avr", "v", times=2, note="A new aortic valve,"),
    pulse("#lx-ring", "r", times=2, note="and a ring for the mitral valve."),
    show("#l-ao", "o", note="Bicuspid aorta: replaced at 4.5 cm."),
    note("At 3.7 cm, his aorta stays.", "s")],
   hidden=["#lx-ac1", "#lx-ac2"]),
 WN("{a}Adding the ascending aorta, {c}with or without mitral repair, replaces a vessel below the threshold. {d}Valve replacement alone leaves the mitral leak.",
    [W("a", 0, "The aorta is **under 4.5 cm**."), W("c", 2, "Also replaces a **3.7 cm** aorta."), W("d", 3, "Leaves the **mitral leak**.")]),
 R("Take home. {a}Replace the leaking aortic valve, {b}repair the mitral, leave the aorta. {answer}Aortic valve replacement and mitral repair.",
   [("a", "Severe, symptomatic AR: **replace**"), ("b", "Mitral leak: **repair**. Aorta 3.7 cm: **leave**")],
   "**Aortic valve replacement + mitral repair**"),
])
