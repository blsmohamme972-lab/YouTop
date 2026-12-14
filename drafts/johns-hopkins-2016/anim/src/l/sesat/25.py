import math
from sb import *
from atlas import *
from propk import *
from mouthk import *
import aok
from aok import aorta, on, VB_AO, AOP

arrow = '<path id="arr" d="M150 196 L330 196 M166 182 L150 196 L166 210 M314 182 L330 196 L314 210" fill="none" stroke="#D63C20" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" opacity="0"/>'
signs = SVG("20 10 940 720", face() + arrow + throat(at=(470, 30)) + lab("l-e", 240, 690, "wide-set eyes", anchor="middle", size="big") + lab("l-u", 710, 690, "bifid uvula", anchor="middle", size="big"))

def wavy(P, n=5, amp=12):
    pts = []
    for k in range(n * 8 + 1):
        t = k / (n * 8); (x, y), (tx, ty) = aok._bp(P, t), aok._bt(P, t); m = math.hypot(tx, ty) or 1
        o = amp * math.sin(t * n * math.pi) * min(1, t * 5); pts.append((x - ty / m * o, y + tx / m * o))
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
tort = '<g id="tort" opacity="0">' + "".join(tube(wavy(aok.BR[k][0], n, a), aok.BR[k][1], "art", cap="round") for k, n, a in (("rcc", 5, 12), ("lcc", 5, 12), ("ilr", 5, 13), ("ill", 5, 13))) + '</g>'
an = aok._bulge("an-inf", 2.87, 3.0, 22, 22) + f'<circle id="an-spl" cx="{AOP["cel"][0] - 4:.0f}" cy="{AOP["cel"][1]:.0f}" r="17" fill="#D9584A" stroke="#8C2B21" stroke-width="3.5" opacity="0"/>'
pa = aok.C(2.94, -30); pc = aok._bp(aok.BR["rcc"][0], .62)
art = SVG(VB_AO, on(aorta(), "ao-an-root") + an + tort + lab("l-t", 330, 70, "tortuous", (pc[0] - 6, pc[1]), anchor="end") + lab("l-a", 440, 860, "aneurysms", pa, anchor="end"))

save(25, "Bifid uvula, wide-set eyes, twisted arteries", "25", [
 Q("The question. A tall young man with asthma has a six centimetre root aneurysm, wide-spaced eyes, a bifid uvula, and tortuous arteries with aneurysms throughout. The most likely diagnosis?",
   "21-year-old man, asthma and eczema. Tall, long fingers, translucent skin, pectus. **Wide-spaced eyes, bifid uvula**. **6 cm root aneurysm**; other aneurysms, **generalized arterial tortuosity**.", ask="This most likely describes:"),
 A("The answer is {reveal}B. {state}Loeys-Dietz syndrome.",
   ["Ehlers-Danlos syndrome", "Loeys-Dietz syndrome", "Marfan syndrome", "Turner syndrome"], 1,
   "**Loeys-Dietz syndrome** fits best."),
 DIV,
 D("The face gives it away",
   "{e}Two signs on the face point away from Marfan syndrome: widely spaced eyes, {u}and a uvula split in two. {t}Both come from a fault in TGF-beta signalling.",
   signs,
   [to("#fc-eye-a", "e", x=-30, dur=1.2), to("#fc-eye-b", "e", x=30, dur=1.2), to("#arr", "e", opacity=1, dur=.5, at=1.0, note="Widely spaced eyes."), show("#l-e", "e", at=1.0),
    to("#thr-uv", "u", attr={"d": UVULA["bifid"]}, dur=1.2, note="A uvula split in two."), show("#l-u", "u"), pulse("#thr-uv", "u", at=1.3, times=2),
    note("Both: a fault in TGF-beta signalling.", "t")]),
 D("Arteries that twist and widen",
   "{t}The arteries are tortuous, {a}and aneurysms form throughout the body, not only at the root. {d}They dissect at smaller diameters than in Marfan syndrome, so surgery is offered earlier.",
   art,
   [beat("#ao-heart", scale=.96, bpm=76),
    to("#ao-rcc, #ao-lcc, #ao-ilr, #ao-ill", "t", opacity=0, dur=1.0), to("#tort", "t", opacity=1, dur=1.0, note="The arteries are tortuous."), show("#l-t", "t", at=.6),
    to("#an-inf", "a", opacity=1, dur=.8, note="Aneurysms throughout the body."), to("#an-spl", "a", opacity=1, dur=.8, at=.5), show("#l-a", "a", at=.6),
    pulse("#ao-an-root", "d", times=2, note="They dissect at smaller diameters.")]),
 WN("{a}Vascular Ehlers-Danlos has neither the bifid uvula nor the wide-set eyes. {c}Marfan syndrome shares the build, but not the tortuosity. {d}Turner syndrome affects girls of short stature.",
    [W("a", 0, "No bifid uvula, no **wide-set eyes**."), W("c", 2, "Same build; **no tortuosity**."), W("d", 3, "**Short** girls; coarctation.")]),
 R("Take home. {a}Bifid uvula, wide-set eyes, tortuous arteries: {b}aneurysms everywhere, operated early. {answer}Loeys-Dietz syndrome.",
   [("a", "Bifid uvula, wide-set eyes, **arterial tortuosity**"), ("b", "Dissects at **smaller diameters**: operate earlier")],
   "**Loeys-Dietz syndrome**"),
])
