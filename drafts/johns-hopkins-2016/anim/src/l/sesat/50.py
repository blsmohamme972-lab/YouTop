from sb import *
from atlas import *
from propk import *
from lax import *

H = lambda: lax("open", "closed", "dilated", la="big", sysmv="tethered", syslv="dilated")
cal = '<g id="cal" opacity="0"><path d="M372 640 L796 640 M372 620 L372 660 M796 620 L796 660" stroke="#25282D" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
d1 = SVG(VB, H() + lx_names() + cal + txt(584, 624, "6.8 cm", ident="t-cm") + txt(166, 112, "EF 18%", cls="big", anchor="start", ident="t-ef"))
d2 = SVG(VB_LVAD, H() + lx_lvad() + txt(586, 988, "pump", anchor="start", ident="l-p") + lab("l-g", 52, 1096, "outflow graft", (176, 1006), frm=(170, 1062))
         + txt(812, 846, "or a new heart", ident="t1") + txt(812, 894, "cancer-free", ident="t2") + txt(812, 940, "for 8 years", ident="t3"))

save(50, "End-stage anthracycline cardiomyopathy", "50", [
 Q("The question. Eight years after doxorubicin for breast cancer, with no recurrence, a woman keeps returning in heart failure. Ejection fraction eighteen percent, severe mitral regurgitation, narrow QRS. The next step?",
   "Doxorubicin for breast cancer **8 years ago, no recurrence**. Recurrent heart failure on optimal therapy. **EF 18%**, left ventricle **6.8 cm**, **severe mitral regurgitation**; normal coronaries; **QRS 95 ms**.", ask="The most appropriate next step?"),
 A("The answer is {reveal}D. {state}Evaluation for an assist device or a transplant.",
   ["Cardiac resynchronization therapy", "Mitral valve replacement", "Transcatheter mitral valve repair", "Ventricular assist device or heart transplant evaluation"], 3,
   "**Evaluate for an assist device or a transplant**."),
 DIV,
 D("The muscle is the disease",
   "{m}Doxorubicin has poisoned the muscle: the ventricle is dilated and barely contracts. {l}As it widens, it pulls the mitral leaflets apart, and the valve leaks. {v}The leak is a result, not the cause.",
   d1,
   [*lax_beat("tethered", "open", "dilated", jet="mr", dur=.55),
    show("#t-ef", "m"), show("#cal", "m", at=.6), show("#t-cm", "m", at=.6), note("Poisoned muscle: dilated, barely moving.", "m"),
    note("The wide ventricle pulls the leaflets apart.", "l"), note("The leak is a result, not the cause.", "v")]),
 D("Replace the pump",
   "{p}An assist device takes blood from the apex and drives it into the aorta: {u}the ventricle unloads and the leak lessens. {t}Free of cancer for eight years, she can also be listed for a transplant.",
   d2,
   [*lax_beat("tethered", "open", "dilated", jet="mr", dur=.55, until="u"),
    show("#lvad", "p"), to("#lvad-rotor", "p", rotation=360, svgOrigin="502 1020", repeat=24, dur=.7, ease="none"), show("#l-p", "p", at=.6), show("#l-g", "p", at=1.2),
    flow("#f-lvad", "p", color="#D9584A", r=7, count=6, dur=3.2, at=.6, note="Apex to pump to aorta."),
    *lax_to("u", dur=1.8, mv="open", av="closed", lv="unloaded", la="big"), note("The ventricle unloads; the leak lessens.", "u"),
    show("#t1", "t"), show("#t2", "t", at=.4), show("#t3", "t", at=.4), note("Free of cancer 8 years: transplant too.", "t")]),
 WN("{a}Resynchronisation needs a wide QRS; hers is narrow. {b}Replacing the valve, {c}or clipping it, treats the leak, not the failing muscle.",
    [W("a", 0, "Needs a **wide QRS**; hers is 95 ms."), W("b", 1, "Treats the leak, **not the muscle**."), W("c", 2, "Treats the leak, **not the muscle**.")]),
 R("Take home. {a}End-stage failure on optimal therapy needs a new pump. {b}The leak follows the ventricle. {answer}Assist device or transplant evaluation.",
   [("a", "End-stage on optimal therapy: **replace the pump**"), ("b", "Functional regurgitation **follows the ventricle**")],
   "**VAD or heart transplant evaluation**"),
])
