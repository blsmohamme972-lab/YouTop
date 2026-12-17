from sb import *
from atlas import *
from propk import *
import aok
from aok import on, aorta

COLD = "#2F7FB8"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
P = aok.BR["rsc"][0]; Rc = aok.BR["rcc"][0]; S0 = aok.C(1.62); Da, Db = aok.C(1.9), aok.C(2.1)
pl = [aok._bt(P, .78 * (1 - k / 8)) for k in range(9)]
fax = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pl) + " C%.0f %.0f %.0f %.0f %.0f %.0f" % (*Rc[1], *Rc[2], *Rc[3])
AB = f"M{S0[0]:.0f} {S0[1]:.0f} C590 214 470 148 372 146 C322 145 272 152 226 160"
fab = f"M226 160 C272 152 322 145 372 146 C470 148 590 214 {S0[0]:.0f} {S0[1]:.0f} L{Da[0]:.0f} {Da[1]:.0f} L{Db[0]:.0f} {Db[1]:.0f}"
labs = lab("l-abr", 214, 222, ["aberrant", "right", "subclavian"], (296, 158), size="s", frm=(270, 196)) + lab("l-br", 590, 62, "brain", size="s")
pic = SVG(aok.VB_ARCH, tube(AB, 20, "art", "abr") + aorta(brain=True) + fp("f-axn", fax) + fp("f-abx", fab) + labs)

save(106, "Protecting the brain when the right subclavian is aberrant", "106", [
 Q("The question. A seven centimetre arch aneurysm needs repair under circulatory arrest. The right subclavian artery is aberrant, arising from the distal arch. The best cerebral protection?",
   "7 cm aneurysm of the aortic arch. CT: an **aberrant right subclavian artery** from the distal arch. Besides deep hypothermic arrest, the best **cerebral protection**?", ask="The best cerebral protection?"),
 A("The answer is {reveal}B. {state}Antegrade perfusion through both carotid arteries, cannulated directly.",
   ["Antegrade perfusion through the right subclavian artery with a side graft", "Antegrade perfusion by direct cannulation of both common carotid arteries",
    "Antegrade perfusion by direct cannulation of the left subclavian artery", "Retrograde perfusion by direct cannulation of the superior vena cava"], 1,
   "**Cannulate both common carotid arteries** directly."),
 DIV,
 D("The usual route is missing",
   "{n}Normally a cannula in the right subclavian feeds the right carotid through the innominate artery. {a}Here there is no innominate: the right subclavian leaves the distal arch, behind the others. {x}Blood pumped into it never reaches a carotid.",
   pic,
   [cam(), to("#ao-can-ax", "n", opacity=1, dur=.5), flow("#f-axn", "n", color=COLD, r=5, count=4, dur=2.2, until="a", note="Usually: subclavian, innominate, carotid."),
    hide("#ao-rsc", "a"), to("#ao-can-ax", "a", opacity=0, dur=.3), show("#abr", "a"), show("#l-abr", "a", note="No innominate: an aberrant subclavian."),
    to("#ao-can-ax", "x", opacity=1, dur=.4), flow("#f-abx", "x", color=COLD, r=5, count=4, dur=2.6),
    to("#ao-brain-isc", "x", opacity=.6, dur=1.6, at=.8, note="Its blood never reaches a carotid.")]),
 D("Straight into the carotids",
   "{c}So each common carotid artery is cannulated directly, through the open arch. {f}Cold blood runs up both sides, {b}and the whole brain is perfused while the arch is replaced.",
   pic,
   [cam(), to("#ao-brain-isc", opacity=.6, dur=.01),
    show("#ao-acp", "c", note="Each carotid is cannulated directly."),
    flow("#f-ao-rcc", "f", color=COLD, r=6, count=3, dur=1.6), flow("#f-ao-lcc", "f", color=COLD, r=6, count=3, dur=1.6, note="Cold blood runs up both sides."),
    to("#ao-brain-isc", "b", opacity=0, dur=1.6, note="The whole brain is perfused.")],
   hidden=["#ao-rsc"]),
 WN("{a}A graft on the aberrant subclavian, {c}or a cannula in the left subclavian, feeds an arm, not the brain. {d}Retrograde perfusion protects less well.",
    [W("a", 0, "Feeds the arm, **not a carotid**."), W("c", 2, "Does not perfuse the **carotids**."), W("d", 3, "Protects **less well**.")]),
 R("Take home. {a}Aberrant right subclavian: no innominate artery. {b}Perfuse the brain through both carotids. {answer}Direct cannulation of both common carotid arteries.",
   [("a", "Aberrant right subclavian: **no innominate**"), ("b", "Perfuse through **both carotids**")],
   "**Cannulate both common carotids**"),
])
