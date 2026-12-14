from sb import *
from atlas import *
from propk import *
from aok import *

V, ZV = "190 0 760 1030", "300 0 517 700"; RD, LI = "#D9584A", "#C9B1DE"
JET = side(.70, 1.60, 14, d1=27); hit = C(1.6, 26); tip = C(.68, 12)
jet = f'<path id="jet" d="{JET}" fill="none" stroke="#FFF6E8" stroke-width="9" stroke-linecap="round" opacity="0"/><circle id="hit" cx="{hit[0]:.0f}" cy="{hit[1]:.0f}" r="20" fill="none" stroke="#FFF6E8" stroke-width="7" opacity="0"/>'
spray = "".join(f'<path id="sp{i}" d="{side(.70, s1, d0, d1=d1)}" fill="none" stroke="none"/>' for i, (s1, d0, d1) in enumerate(((1.0, 12, 16), (.98, 8, -4), (.94, 4, -20))))
cap = f'<g id="disp"><circle cx="{tip[0]:.0f}" cy="{tip[1]:.0f}" r="13" fill="#F4F1EA" stroke="#25282D" stroke-width="4"/><circle cx="{tip[0] - 5:.0f}" cy="{tip[1]:.0f}" r="2.6" fill="#25282D"/><circle cx="{tip[0] + 5:.0f}" cy="{tip[1] - 3:.0f}" r="2.6" fill="#25282D"/><circle cx="{tip[0] + 2:.0f}" cy="{tip[1] + 6:.0f}" r="2.6" fill="#25282D"/></g>'
d1 = SVG(V, on(aorta(), "ao-can-cen") + jet + lab("l-c", 330, 60, ["end-hole", "cannula"], C(.64, 60)))
d2 = SVG(V, on(aorta(), *FLB, "ao-can-cen") + spray + cap + lab("l-c", 330, 60, ["dispersion", "cannula"], C(.64, 60)))

save(68, "A dissection from the cannula's jet", "68", [
 Q("The question. Just after bypass starts through a Seldinger aortic cannula, echo shows a dissection in the descending aorta. The cannulation site and arch are intact. The next step?",
   "CABG; the ascending aorta cannulated by the **Seldinger technique**. After bypass starts, TEE shows a **dissection in the descending aorta**. Cannulation site normal; **no dissection in the arch**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}A short dispersion cannula, in the same site.",
   ["Switch to femoral arterial cannulation", "Switch to femoral arterial cannulation, then cool and perform arch replacement",
    "Switch to short dispersion type aortic cannula in the same cannulation site", "Switch to a short dispersion cannula in the same site, then cool and replace the arch"], 2,
   "**A short dispersion cannula** in the same site."),
 DIV,
 D("A jet against the far wall",
   "{c}The cannula has a single end-hole, aimed down the aorta. {j}Its narrow, fast jet strikes the wall beyond the arch {f}and lifts the intima: a dissection that starts in the descending aorta.",
   d1,
   [cam(None, "c", view=ZV, dur=1.2), flow("#f-ao-true", color=RD, r=6, count=3, dur=2.6), note("One end-hole, aimed down the aorta.", "c"),
    to("#jet", "j", opacity=.9, dur=.4), flow("#jet", "j", color="#FFE3B0", r=4, count=6, dur=.55), to("#hit", "j", opacity=1, dur=.3, at=.5), pulse("#hit", "j", times=3, at=.6, note="A fast jet strikes the far wall."),
    *flon("B", "f", note="It lifts the intima: a dissection."), flow("#f-ao-fl-b", "f", color=LI, r=6, count=4, dur=2.4, at=1.0)]),
 D("Spread the flow",
   "{s}A short cannula with side openings spreads the same flow gently: no jet. {t}Flow still enters the true channel from above, {n}and the intact arch needs no replacement.",
   d2,
   [cam(None, view=ZV, dur=.01), show("#disp", "s"), *[flow(f"#sp{i}", "s", color="#FFE3B0", r=5, count=2, dur=1.5) for i in range(3)], note("Side openings spread the flow: no jet.", "s"),
    flow("#f-ao-true", "t", color=RD, r=6, count=4, dur=2.6, note="Still antegrade, into the true channel."),
    pulse("#ao-inn, #ao-lcc, #ao-lsc", "n", times=2, note="The arch is intact: no arch replacement.")]),
 WN("{a}Femoral cannulation would perfuse the dissected aorta from below and could extend the false channel. {b}The same, with a needless arch replacement. {d}The right cannula, but a needless arch replacement.",
    [W("a", 0, "Retrograde flow may **extend** the false channel."), W("b", 1, "Retrograde, and a **needless** arch operation."), W("d", 3, "The arch is **intact**.")]),
 R("Take home. {a}A dissection downstream of an end-hole cannula: blame the jet. {b}Remove the jet, keep antegrade flow. {answer}A short dispersion cannula, same site.",
   [("a", "Downstream of an end-hole cannula: **the jet**"), ("b", "Remove the jet, keep **antegrade flow**")],
   "**Short dispersion cannula, same site**"),
])
