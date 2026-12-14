from sb import *
from atlas import *
from propk import *
from rootk import *

SW = 640; TX, TW = 120, 760
d1 = SVG("60 60 780 1130", aroot("normal") + scale("sc", 130, 1070, SW, [(0, .5, "good", "under 40 mm"), (.5, 1, "bad", "over 40 mm: more risk")], [(.4, "38"), (.6, "42")], start=.4))
surge = '<path id="lb" d="M130 770 C150 770 160 660 185 660 C210 660 220 770 245 770 C265 770 275 660 300 660 C325 660 335 770 360 770 C380 770 390 660 415 660 C440 660 450 770 475 770" fill="none" stroke="#D63C20" stroke-width="7" stroke-linecap="round"/>'
flat = '<path id="cs" d="M560 750 L880 750" fill="none" stroke="#2E7D66" stroke-width="7" stroke-linecap="round"/>'
d2 = SVG("0 0 1000 860", timeline("tl", TX, 230, TW, [(0, "32 weeks", "now"), (.62, "term", "caesarean"), (1, "after", "new root")]) + span("sb", TX, TX + .62 * TW, 430, col="sky", text="beta-blocker, echo watch")
         + txt(300, 600, "labour: pressure surges", ident="t-lb") + surge + txt(720, 600, "caesarean: steady", ident="t-cs") + flat)

save(53, "Marfan syndrome, pregnant, with a growing root", "53", [
 Q("The question. A woman with Marfan syndrome is thirty-two weeks pregnant. Her aortic root has grown from thirty-eight to forty-two millimetres. The best recommendation?",
   "27 years old, **Marfan syndrome**, **32 weeks pregnant**. Aortic root **38 mm** before pregnancy, now **42 mm** on CT angiography.", ask="The best recommendation for management?"),
 A("The answer is {reveal}A. {state}Elective caesarean section at term, followed by aortic root replacement.",
   ["Elective cesarean section at term followed by aortic root replacement", "Immediate cesarean section and aortic root replacement", "Immediate termination of pregnancy",
    "Vaginal delivery at term followed by aortic root replacement"], 0,
   "**Elective caesarean at term**, then aortic root replacement."),
 DIV,
 D("A root that grows in pregnancy",
   "{n}In Marfan syndrome the wall of the root is weak. {g}Pregnancy softens it further and adds volume: her root has grown from thirty-eight to forty-two millimetres. {r}Above forty, or growing, the risk of dissection climbs.",
   d1,
   [*rk_beat("normal", until="g"), note("In Marfan syndrome the root's wall is weak.", "n"),
    *rk_to("sinus", "g", dur=2.6), to("#sc-m", "g", x=.6 * SW, dur=2.6, note="38 to 42 mm: the root has grown."),
    *rk_beat("sinus", "r"), pulse("#rk", "r", times=2, note="Over 40 mm, or growing: dissection risk.")]),
 D("Reach term, avoid labour, then replace the root",
   "{b}Until term she stays on a beta-blocker, with echo surveillance. {c}A planned caesarean spares the aorta the pressure surges of labour, and lets the baby mature. {a}After delivery the root is replaced.",
   d2,
   [to("#tl-m", "b", x=.62 * TW, dur=4.0, ease="none"), show("#sb-x", "b"), drw("#sb", "b", dur=2.0, note="Until term: beta-blocker and echo watch."),
    show("#t-lb", "c"), drw("#lb", "c", dur=1.6), show("#t-cs", "c", at=1.2), drw("#cs", "c", dur=1.0, at=1.2, note="Caesarean spares the aorta labour's surges."),
    to("#tl-m", "a", x=TW, dur=1.2, note="After delivery: replace the root.")]),
 WN("{b}Delivery now means prematurity without a pressing maternal need. {c}Ending the pregnancy is not indicated. {d}Labour would stress a growing root.",
    [W("b", 1, "**Prematurity** without need."), W("c", 2, "**Not indicated**."), W("d", 3, "Labour **stresses** a growing root.")]),
 R("Take home. {a}A growing Marfan root is at risk in pregnancy. {b}Avoid labour; reach term. {answer}Elective caesarean at term, then root replacement.",
   [("a", "Marfan root over 40 mm or growing: **at risk**"), ("b", "**Avoid labour**; let the baby reach term")],
   "**Elective caesarean at term**, then root replacement"),
])
