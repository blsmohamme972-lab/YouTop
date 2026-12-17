from sb import *
from atlas import *
from propk import *
from aok import *

V = "190 0 760 800"; base = lambda: on(aorta() + lsa_kit(), "ao-pseudo"); RD = "#D9584A"
d1 = SVG(V, base() + lab("l-m", 750, 470, ["mammary", "graft"], (548, 408)))
d2 = SVG(V, base() + lab("l-b", 724, 96, "bypass", (690, 136)))

save(52, "Covering the left subclavian artery", "52", [
 Q("The question. A stent graft for a chronic post-traumatic pseudoaneurysm must cover the left subclavian artery to gain a landing zone. When is a carotid-subclavian bypass or transposition absolutely indicated first?",
   "Chronic **post-traumatic pseudoaneurysm**; planned TEVAR with **coverage of the left subclavian artery** for an adequate proximal landing zone.", ask="Pre-emptive carotid-subclavian bypass is absolutely indicated when:"),
 A("The answer is {reveal}D. {state}A patent mammary graft to the anterior descending artery.",
   ["The posterior inferior cerebellar artery is not a terminal artery", "The vertebral artery arises from the aortic arch", "The patient is right-handed",
    "A patent LIMA graft to the LAD is shown at catheterization"], 3,
   "**A patent mammary graft to the LAD** makes it mandatory."),
 DIV,
 D("The graft lives on the subclavian",
   "{a}The pseudoaneurysm sits just beyond the left subclavian artery. {l}The mammary graft leaves that artery to feed the front of the heart. {s}A stent graft across its mouth cuts the inflow: {i}a large anterior infarction.",
   d1,
   [beat("#ao-heart", scale=.96, bpm=80), flow("#f-ao-lima", color=RD, r=5, count=3, dur=2.4, until="s"),
    pulse("#ao-pseudo", "a", times=3, note="A false aneurysm beyond the subclavian."),
    pulse("#ao-lima", "l", times=2, note="The mammary graft feeds the heart's front."), show("#l-m", "l"),
    to("#ao-tevar2", "s", opacity=1, dur=1.4, note="A stent graft across its mouth."), to("#ao-lsc, #ao-lima, #ao-vert", "s", opacity=.35, dur=1.0, at=1.2),
    to("#ao-ant-isc", "i", opacity=.75, dur=1.2, note="No inflow: a large anterior infarct.")]),
 D("Bypass first, then cover",
   "{b}So first, a bypass from the left carotid to the subclavian artery. {f}Blood reaches the mammary graft through it, {c}and the stent graft can cover the subclavian's mouth. {o}A dominant left vertebral artery is another strong reason.",
   d2,
   [beat("#ao-heart", scale=.96, bpm=80), flow("#f-ao-lima", color=RD, r=5, count=3, dur=2.4, until="f"),
    show("#ao-csb", "b", note="First: a carotid-subclavian bypass."), show("#l-b", "b", at=.6),
    flow("#f-ao-csb", "f", color=RD, r=5, count=4, dur=2.8, note="The graft is now fed through the bypass."),
    to("#ao-tevar2", "c", opacity=1, dur=1.4, note="Now the stent graft can cover it."),
    pulse("#ao-vert", "o", times=3, note="A dominant left vertebral: also bypass.")]),
 WN("{a}The anatomy of the cerebellar artery, {b}or a vertebral artery arising from the arch, does not by itself force a bypass; {c}nor does handedness.",
    [W("a", 0, "Not an indication **by itself**."), W("b", 1, "Not mandatory **on its own**."), W("c", 2, "**Handedness** does not decide.")]),
 R("Take home. {a}Covering the left subclavian cuts whatever it feeds. {b}With a patent mammary graft, revascularise first. {answer}A patent LIMA to the LAD.",
   [("a", "Covering the subclavian **cuts what it feeds**"), ("b", "Patent LIMA graft: **bypass first**")],
   "**Patent LIMA to LAD**"),
])
