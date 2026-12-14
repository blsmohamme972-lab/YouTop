from sb import *
from atlas import *
from propk import *
from cabgk import flowp
from aok import *

ao = SVG(VB_AO, aorta(brain=True) + flowp("f-ar", "M400 472 C394 520 382 566 372 612") + lab("l-t", 300, 372, "tear", AOP["tear_a"], anchor="end"))
ct = SVG(VB_CT, ct_aorta() + '<rect id="scan" x="100" y="74" width="800" height="7" fill="#9CC3E6" opacity=".8"/>')

save(20, "Suspected type A dissection", "20", [
 Q("The question. A man has severe chest pain, a loud diastolic murmur, then hypotension that needs intubation and vasoactive drugs. An acute type A dissection is suspected. The best next step is a stat what?",
   "Severe chest pain, sudden breathlessness, a **loud diastolic murmur**. Then hypotension: **intubated, on vasoactive drugs**. **Acute type A dissection** suspected.", ask="The best next step: a stat..."),
 A("The answer is {reveal}B. {state}A CT scan of the chest and abdomen, followed by operative repair.",
   ["Aortogram followed by operative repair", "CT scan of the chest and abdomen followed by operative repair", "MR angiography followed by operative repair", "Transthoracic echocardiogram followed by operative repair"], 1,
   "**CT of the chest and abdomen**, then **operative repair**."),
 DIV,
 D("A wall split in two",
   "{t}A tear in the ascending aorta lets blood split the wall. {f}The false channel runs round the arch and down. {r}At the root it unseats the valve: his diastolic murmur.",
   ao,
   [beat("#ao-heart", scale=.96, bpm=100), flow("#f-ao-true", color="#D9584A", r=7, count=4, dur=2.4),
    to("#ao-tear-a", "t", opacity=1, dur=.4, note="A tear in the ascending aorta."), show("#l-t", "t"), to("#ao-fl-asc", "t", opacity=1, dur=.8, at=.5),
    to("#ao-fl-arch", "f", opacity=1, dur=.6), to("#ao-fl-isth", "f", opacity=1, dur=.6, at=.5), to("#ao-fl-desc", "f", opacity=1, dur=.6, at=1.0), to("#ao-fl-abd", "f", opacity=1, dur=.6, at=1.5),
    flow("#f-ao-fl-a", "f", color="#C9B1DE", r=6, count=5, dur=2.6, note="The false channel runs round the arch."),
    cam(None, "r", view="230 290 420 420"), note("At the root, the valve leaks.", "r"), flow("#f-ar", "r", at=1.0, color="#C7392B", r=7, count=4, dur=1.1)]),
 D("One scan, minutes",
   "{c}CT takes minutes. {a}It shows the flap in the ascending aorta, {d}the whole extent, and the branch vessels: {o}a map for the surgeon.",
   ct,
   [to("#scan", "c", y=690, dur=2.2, note="CT: minutes, and available everywhere."), hide("#scan", "c", at=2.2),
    pulse("#cta-asc", "a", times=2), to("#cta-fl-a", "a", opacity=1, dur=.6, note="The flap in the ascending aorta: type A."),
    to("#cta-fl-d", "d", opacity=1, dur=.6, note="The whole extent, and the branch vessels."), to("#cta-eff", "d", opacity=1, dur=.6, at=.8),
    note("A map; then the operating room.", "o")]),
 WN("{a}Aortography is slow and invasive. {c}Magnetic resonance takes too long for an unstable, intubated patient. {d}A transthoracic echo cannot map a dissection.",
    [W("a", 0, "**Slow** and invasive."), W("c", 2, "Too long; **unsafe** when unstable."), W("d", 3, "Cannot **map** a dissection.")]),
 R("Take home. {a}Suspected type A dissection: one fast scan of the whole aorta, {b}then surgery. {answer}CT, then operative repair.",
   [("a", "Suspected type A: **one fast scan** of the whole aorta"), ("b", "Then **straight to surgery**")],
   "**CT of chest and abdomen**, then repair"),
])
