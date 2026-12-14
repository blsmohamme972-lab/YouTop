from sb import *
from atlas import *
from propk import *
from aok import *

grow_ = SVG(VB_AO, aorta() + lab("l-r", 316, 420, "root", AOP["root"], anchor="end"))
disc = ('<circle cx="230" cy="210" r="112" fill="#F7DAD3" stroke="#A9574A" stroke-width="10"/>' + "".join(f'<path d="M{150 + 26 * k} {290 - 4 * k} L{310 - 26 * (5 - k)} {130 + 4 * (5 - k)}" stroke="#D9938A" stroke-width="3" opacity=".6"/>' for k in range(1, 5))
        + txt(230, 372, "area (cm²)") + txt(440, 236, "÷", cls="big") + person(610, 340, "p", h=270) + '<path d="M716 76 V340 M700 76 H732 M700 340 H732" fill="none" stroke="#3A3D42" stroke-width="4" stroke-linecap="round"/>' + txt(748, 220, "height (m)", anchor="start"))
ratio = SVG("0 0 1000 800", disc + scale("ra", 110, 560, 780, [(0, .5, "good", "follow"), (.5, 1, "bad", "replace the root")], [(0, "0"), (.5, "10"), (1, "20")]) + txt(110 + .6 * 780, 500, "12", cls="big", ident="t-12"))
graft = SVG(VB_AO, on(aorta(), "ao-an-root"))

save(22, "Marfan root: when to operate", "22", [
 Q("The question. A woman of thirty-five with Marfan syndrome has a growing aortic root aneurysm. Its cross-sectional area divided by her height is twelve. The most appropriate management?",
   "**Marfan syndrome**, 35 years old. The aortic root is **larger than last year**. Root **cross-sectional area / height = 12**.", ask="The most appropriate management?"),
 A("The answer is {reveal}B. {state}Aortic root replacement.",
   ["Angiotensin receptor blocker", "Aortic root replacement", "CT scan in six months", "Start a beta-blocker"], 1,
   "**Aortic root replacement**."),
 DIV,
 D("A root that widens",
   "{m}In Marfan syndrome the wall of the root is weak. {g}It widens from year to year, {r}and the danger is dissection.",
   grow_,
   [beat("#ao-heart", scale=.96, bpm=76), to("#ao-an-root", scale=.8, transformOrigin="50% 70%", dur=.01), to("#ao-an-root", "m", opacity=1, dur=.8, note="Marfan: the wall of the root is weak."),
    to("#ao-an-root", "g", scale=1.22, transformOrigin="50% 70%", dur=2.2, note="It widens from year to year."),
    pulse("#ao-an-root", "r", times=2, note="The danger is dissection.")]),
 D("Area over height",
   "{a}Divide the root's largest cross-sectional area, in square centimetres, by the height in metres. {t}Above ten, the root is replaced. {h}Hers is twelve.",
   ratio,
   [note("Root area (cm²) divided by height (m).", "a"), pulse("#ra", "t", times=1, note="Above 10: replace the root."),
    to("#ra-m", "h", x=.6 * 780, dur=1.4, note="Hers is 12."), show("#t-12", "h", at=1.2)]),
 D("Before it tears",
   "{x}The aneurysm is cut out, {p}and a graft takes the place of the root, before it can tear.",
   graft,
   [cam(None, "x", view="230 290 420 420"), to("#ao-an-root", "x", opacity=0, dur=1.0, at=.6, note="The aneurysm is cut out."),
    show("#ao-g-root", "p", note="A graft takes the place of the root.")]),
 WN("{a}An angiotensin blocker {d}or a beta-blocker slows the growth, but cannot replace surgery past the threshold. {c}Six more months of waiting risk a dissection.",
    [W("a", 0, "Slows growth; **no substitute** for surgery."), W("d", 3, "Slows growth; **no substitute** for surgery."), W("c", 2, "Waiting risks a **dissection**.")]),
 R("Take home. {a}Marfan root: area over height above ten means operate. {b}Growth adds to the case. {answer}Aortic root replacement.",
   [("a", "Marfan: root area / height **above 10**: operate"), ("b", "Growth from one scan to the next **adds to it**")],
   "**Aortic root replacement**"),
])
