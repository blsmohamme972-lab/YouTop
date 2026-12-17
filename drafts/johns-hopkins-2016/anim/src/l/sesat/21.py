from sb import *
from atlas import *
from propk import *
from aok import *

tb = SVG(VB_AO, aorta(gut=True, kidneys=True) + lab("l-t", 716, 330, "tear", AOP["tear_b"]))
ctl = (pill("bb", 236, 836, "tab", "ven") + txt(276, 848, "beta-blocker", anchor="start", ident="bb-t")
       + txt(206, 920, "Heart rate under 60", anchor="start", ident="t-hr") + txt(206, 970, "Systolic 100 to 120", anchor="start", ident="t-bp"))
rx = SVG(VB_AO, on(aorta(), *FLB) + ctl)

save(21, "Uncomplicated type B dissection", "21", [
 Q("The question. A man has an acute type B dissection, from the left subclavian artery to the infrarenal aorta. Pressure one sixty over ninety; equal pulses, no abdominal pain. The best next step?",
   "Acute **type B dissection**, left subclavian to infrarenal aorta; descending aorta 3.8 cm. **BP 160/90**. Neurologically intact, **no abdominal pain, equal pulses**.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Beta-blockade in the intensive care unit, with pressure monitoring and pain control.",
   ["Beta-blockade in the ICU with serial blood pressure monitoring and pain control", "Vasodilators in the ICU with serial blood pressure monitoring and pain control", "Prepare the patient for endovascular therapy of the descending thoracic aorta", "Prepare the patient for open descending thoracic replacement"], 0,
   "**Beta-blockade in the ICU**, with pressure monitoring and pain control."),
 DIV,
 D("Torn, but nothing threatened",
   "{t}The tear lies beyond the left subclavian artery, and the false channel runs down the aorta. {u}But gut, kidneys and legs are all perfused: it is uncomplicated.",
   tb,
   [beat("#ao-heart", scale=.95, bpm=96), flow("#f-ao-true", color="#D9584A", r=7, count=4, dur=2.4),
    *flon("B", "t", note="A tear beyond the left subclavian artery."), show("#l-t", "t"),
    flow("#f-ao-fl-b", "t", at=1.2, color="#C9B1DE", r=6, count=4, dur=2.2),
    flow("#f-ao-sma", "u", color="#D9584A", r=5, count=3, dur=1.2), flow("#f-ao-ill", "u", color="#D9584A", r=6, count=3, dur=1.2), flow("#f-ao-ilr", "u", color="#D9584A", r=6, count=3, dur=1.2),
    pulse("#ao-gut, #ao-kid-r, #ao-kid-l", "u", times=2, note="Gut, kidneys, legs perfused: uncomplicated.")]),
 D("Soften every beat",
   "{f}Every heartbeat strikes the torn wall. {b}A beta-blocker slows the heart and softens each beat, {p}so the stress on the wall falls. {v}A vasodilator is added only afterwards.",
   rx,
   [beat("#ao-heart", scale=.92, bpm=112, until="b"), flow("#f-ao-true", color="#D9584A", r=7, count=6, dur=1.1),
    pulse("#ao-tear-b", "f", times=3, note="Every heartbeat strikes the torn wall."),
    show("#bb", "b"), show("#bb-t", "b", at=.2, note="A beta-blocker slows and softens each beat."), beat("#ao-heart", "b", scale=.97, bpm=56), flow("#f-ao-true", "b", color="#D9584A", r=7, count=3, dur=2.8),
    show("#t-hr", "p"), show("#t-bp", "p", at=.6, note="The stress on the wall falls."),
    note("A vasodilator only after the beta-blocker.", "v")]),
 WN("{b}A vasodilator alone causes reflex tachycardia, and more wall stress. {c}A stent graft {d}or open replacement is for complications: malperfusion, rupture, pain that persists.",
    [W("b", 1, "Alone: **reflex tachycardia**."), W("c", 2, "For **complications** only."), W("d", 3, "For **complications** only.")]),
 R("Take home. {a}Uncomplicated type B dissection: medical treatment. {b}Slow the heart first, then lower the pressure. {answer}Beta-blockade in the intensive care unit.",
   [("a", "Uncomplicated type B: **medical treatment**"), ("b", "**Beta-blocker first**, then a vasodilator")],
   "**Beta-blockade in the ICU**"),
])
