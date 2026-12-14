from sb import *
from atlas import *
from propk import *
import aok
from aok import on, aorta

RED = "#D9584A"
p0, p1 = aok.C(1.47, 34), aok.C(1.47, 4)
extra = (f'<path id="newtear" d="M{p0[0]:.0f} {p0[1]:.0f} L{p1[0]:.0f} {p1[1]:.0f}" stroke="#4E0F0B" stroke-width="9" stroke-linecap="round" fill="none"/>'
         f'<path id="f-retro" d="{aok.side(1.47, .1, 20)}" fill="none" stroke="none"/>')
labs = lab("l-sg", 720, 540, ["stent", "graft"], (673, 500)) + lab("l-nt", 720, 250, "new tear", (626, 242))
VBX = "190 0 760 1030"
d1 = SVG(VBX, on(aorta(), "ao-tevar", "ao-fl-desc", "ao-fl-abd") + extra + labs)
d2 = SVG(VBX, on(aorta(), "ao-tevar", "ao-fl-desc", "ao-fl-abd", "ao-fl-arch", "ao-fl-asc") + extra + labs)

save(92, "A new dissection after a stent graft", "92", [
 Q("The question. Two days after a stent graft for a type B dissection, a man has sudden chest pain. CT shows a retrograde type A dissection. The best next step?",
   "Day 2 after TEVAR for type B dissection: sudden chest pain. CT: **retrograde type A dissection** of the ascending aorta, flow in both lumens.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Replace the ascending aorta and the whole arch, down to the stent graft.",
   ["Anti-impulse infusion therapy with repeat imaging in 24 hours", "Ascending aorta and hemiarch replacement",
    "Ascending aorta and total arch replacement to the TEVAR stent graft", "Proximal TEVAR coverage over new entry tear to zone II"], 2,
   "**Ascending and total arch replacement**, sewn to the stent graft."),
 DIV,
 D("The tear at the top of the stent graft",
   "{t}The stent graft sealed the first tear. {n}But its stiff upper end can tear the wall where it lands. {c}From there the false lumen runs backwards, through the arch, into the ascending aorta. {k}Left alone, it ruptures into the pericardium.",
   d1,
   [flow("#f-ao-out", color=RED, r=7, count=4, dur=3.4, until="c"),
    pulse("#ao-tevar", "t", times=2, note="The stent graft sealed the first tear."),
    show("#newtear", "n"), show("#l-nt", "n", note="A new tear at the graft's upper end."),
    to("#ao-fl-arch", "c", opacity=1, dur=.8), to("#ao-fl-asc", "c", opacity=1, dur=.8, at=.6), flow("#f-retro", "c", color="#7A2B33", r=6, count=4, dur=2.2, note="The false lumen runs back to the root."),
    to("#ao-eff", "k", opacity=.8, dur=1.0, note="Untreated: rupture and tamponade.")]),
 D("Down to the stent graft",
   "{h}A hemiarch replaces the ascending aorta, {l}but leaves the torn arch, and the entry, behind. {t}A total arch replacement reaches the stent graft: {f}the new graft is sewn to it, and the tear is gone.",
   d2,
   [to("#ao-fl-asc", "h", opacity=0, dur=.6), to("#ao-g-asc, #ao-g-hemi", "h", opacity=1, dur=1.0, note="Hemiarch: the ascending aorta replaced,"),
    pulse("#newtear", "l", times=3, note="but the torn arch and its entry remain."),
    to("#ao-g-hemi", "t", opacity=0, dur=.5), to("#ao-fl-arch, #newtear", "t", opacity=0, dur=.6), to("#ao-g-arch", "t", opacity=1, dur=1.2, note="Total arch: down to the stent graft."),
    flow("#f-ao-out", "f", color=RED, r=7, count=4, dur=3.2, note="Graft sewn to stent graft; tear removed.")],
   hidden=["#l-nt"]),
 WN("{a}Drugs and a repeat scan leave an ascending dissection free to rupture. {d}More stent graft further up cannot treat it. {b}And a hemiarch stops short of the tear.",
    [W("a", 0, "Free to **rupture** and tamponade."), W("d", 3, "A stent cannot treat the **ascending** aorta."), W("b", 1, "Stops **short of the tear**.")]),
 R("Take home. {a}Retrograde type A after a stent graft is an emergency. {b}The repair must reach the stent graft. {answer}Ascending and total arch replacement.",
   [("a", "Retrograde type A after TEVAR: **emergency**"), ("b", "The repair must **reach the stent graft**")],
   "**Ascending and total arch replacement**"),
])
