from sb import *
from atlas import *
from propk import *
from rightk import pa_cath

KD = "M290 200 C400 196 448 290 410 372 C392 410 392 450 410 488 C448 570 400 664 290 660 C186 660 130 560 130 430 C130 300 186 200 290 200 Z"
RV, IV, RA = "M410 436 C470 452 560 440 636 420", "M640 150 L640 800", "M520 170 C520 300 470 392 400 420"
vein = lambda i, w, o: f'<g id="{i}" opacity="{o}">' + tube(RV, w, "ven", cap="round") + '</g>'
ivc = lambda i, w, o: f'<g id="{i}" opacity="{o}">' + tube(IV, w, "ven") + '</g>'
d1 = SVG("60 110 980 720", ivc("iv", 44, 1) + ivc("ivc-big", 64, 0) + vein("kv", 18, 1) + vein("kv-big", 34, 0) + kidney() + f'<path id="kwash" d="{KD}" fill="#4B4A7E" opacity="0"/>'
         + f'<path id="f-ka" d="{RA}" fill="none" stroke="none"/><path id="f-kv" d="{RV} C642 340 642 250 640 160" fill="none" stroke="none"/>'
         + txt(100, 164, "creatinine 1.6", cls="big", anchor="start", ident="c16") + txt(100, 164, "creatinine 2.8", cls="big", anchor="start", ident="c28")
         + gauge("gv", 760, 330, 60, 300, "#5B6EBA", "", .35) + txt(790, 262, "venous") + txt(790, 300, "pressure") + gauge("go", 920, 330, 60, 300, "#D9584A", "", .7) + txt(950, 262, "cardiac") + txt(950, 300, "output")
         + lab("l-ivc", 690, 790, "vena cava", (654, 740)))
d2 = SVG("100 40 1200 920", heart() + pa_cath(True) + gauge("gv", 990, 330, 60, 300, "#5B6EBA", "", .92) + txt(1020, 252, "filling", cls="big") + txt(1020, 300, "pressure", cls="big")
         + gauge("go", 1190, 330, 60, 300, "#D9584A", "", .3) + txt(1220, 300, "output", cls="big")
         + txt(1120, 150, "creatinine 2.8", cls="big", ident="c28") + txt(1120, 150, "creatinine 1.6", cls="big", ident="c16")
         + txt(1120, 740, "diuretic", cls="big", ident="g1") + txt(1120, 800, "vasodilator", cls="big", ident="g2") + txt(1120, 860, "inotrope", cls="big", ident="g3"))

save(55, "Cardiorenal failure before an assist device", "55", [
 Q("The question. A woman awaiting an assist device is twenty kilos overloaded. Her creatinine has risen from one point six to two point eight. The most appropriate therapy?",
   "Dilated cardiomyopathy, considered for an LVAD. **20 kg over dry weight**, left and right-sided congestion. Creatinine **2.8 mg/dL** (1.6 two months ago).", ask="The most appropriate therapy?"),
 A("The answer is {reveal}B. {state}Tailored therapy directed by a pulmonary artery catheter.",
   ["Give a fluid challenge followed by intravenous diuretics", "Initiate pulmonary artery catheter-directed tailored therapy", "Initiate renal replacement therapy",
    "Rule out organic renal disease prior to initiating treatment"], 1,
   "**Tailored therapy guided by a pulmonary artery catheter**."),
 DIV,
 D("Congestion chokes the kidney",
   "{c}Twenty kilos of extra fluid raise the venous pressure, which backs up into the kidney, {o}while the failing heart sends little forward. {k}Squeezed from both sides, the kidney filters less: the creatinine climbs.",
   d1,
   [flow("#f-ka", color="#D9584A", r=6, count=3, dur=1.8, until="o"), flow("#f-kv", color="#5B6EBA", r=6, count=3, dur=2.2, until="c"),
    to("#gvf", "c", attr=gset(330, 300, .92), dur=1.6, note="20 kg of fluid: venous pressure is high."), to("#kv-big, #ivc-big", "c", opacity=1, dur=1.2), flow("#f-kv", "c", color="#5B6EBA", r=6, count=2, dur=5.0),
    to("#gof", "o", attr=gset(330, 300, .3), dur=1.4, note="And the heart sends little forward."), flow("#f-ka", "o", color="#D9584A", r=5, count=1, dur=3.4),
    to("#kwash", "k", opacity=.34, dur=1.2), hide("#c16", "k"), show("#c28", "k", at=.2, note="The kidney filters less: creatinine climbs.")]),
 D("Measure, then tailor",
   "{p}A pulmonary artery catheter measures the filling pressures and the cardiac output. {t}Diuretics, vasodilators and inotropes are then adjusted to the numbers: {f}the pressures fall, the output rises, {k}and the kidney usually recovers.",
   d2,
   [drw("#pac-line, #pac-core", "p", dur=2.6, note="The catheter floats to the pulmonary artery."), to("#pac-bal", "p", opacity=1, dur=.3, at=2.6),
    show("#g1", "t"), show("#g2", "t", at=.5), show("#g3", "t", at=1.0, note="Drugs are adjusted to the numbers."),
    to("#gvf", "f", attr=gset(330, 300, .45), dur=1.6), to("#gof", "f", attr=gset(330, 300, .7), dur=1.6, at=.8, note="Pressures fall, the output rises."),
    hide("#c28", "k"), show("#c16", "k", at=.2, note="The kidney usually recovers.")],
   hidden=["#pac-bal"]),
 WN("{a}A fluid challenge adds to the congestion. {c}Dialysis is premature: the kidney is congested, not destroyed. {d}Searching for intrinsic kidney disease only delays treatment.",
    [W("a", 0, "**Adds** to the congestion."), W("c", 2, "Premature: **congested**, not destroyed."), W("d", 3, "Only **delays** treatment.")]),
 R("Take home. {a}Kidney function that falls with congestion is cardiorenal. {b}Measure, then tailor the drugs. {answer}Pulmonary artery catheter-directed therapy.",
   [("a", "Creatinine up with congestion: **cardiorenal**"), ("b", "**Measure**, then tailor the drugs")],
   "**PA catheter-directed tailored therapy**"),
])
