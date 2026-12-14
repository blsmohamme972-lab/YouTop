from sb import *
from atlas import *
from propk import *
from aok import *

RES = ("ao-g-asc", "ao-g-hemi", "ao-fl-arch", "ao-fl-isth", "ao-fl-desc", "ao-fl-abd", "ao-fl-ill"); FL = ", ".join("#" + i for i in RES[2:])
base = lambda: on(aorta(gut=True, kidneys=True), *RES); RD, LI = "#D9584A", "#C9B1DE"
d1 = SVG("190 0 760 1030", base() + lab("l-f", 736, 430, ["false", "channel"], C(1.95, 30)))
tp = lambda i, y, t: txt(870, y, t, cls="big", anchor="start", ident=f"tp{i}")
d2 = SVG("190 0 1000 1030", base() + txt(870, 250, "CT angiogram at", anchor="start", ident="tph") + tp(0, 340, "1 month") + tp(1, 440, "3 to 6 months") + tp(2, 540, "12 months") + tp(3, 640, "then yearly"))
run = [beat("#ao-heart", scale=.96, bpm=76), flow("#f-ao-true", color=RD, r=7, count=4, dur=2.6), flow("#f-ao-fl-b", color=LI, r=6, count=4, dur=2.8)]

save(60, "A residual false channel after hemi-arch repair", "60", [
 Q("The question. After hemi-arch repair of a type A dissection, CT shows a residual false channel from the arch to the left iliac, with normal diameters. The next step?",
   "After hemi-arch replacement for type A dissection. CTA: **residual dissection**, false lumen perfused from the arch to the left iliac; SMA and right renal from the false lumen; **normal diameters**.", ask="The most appropriate next step?"),
 A("The answer is {reveal}D. {state}Repeat the CT angiogram in one month.",
   ["Branched thoracoabdominal endograft to the aortic bifurcation", "Covered endograft from the subclavian artery to the celiac axis", "Endovascular fenestration of the visceral plate",
    "Repeat CTA of the thoracoabdominal aorta in 1 month"], 3,
   "**Repeat the CT angiogram** in one month."),
 DIV,
 D("What the repair leaves behind",
   "{g}The ascending aorta and the under-side of the arch have been replaced. {f}Beyond the graft, a false channel still runs to the left iliac artery. {b}Two branches arise from it, yet they are well perfused, and nothing is enlarged.",
   d1,
   [*run, pulse("#ao-g-asc, #ao-g-hemi", "g", times=2, note="Ascending aorta and hemi-arch: replaced."),
    show("#l-f", "f"), pulse(FL, "f", times=2, note="A false channel remains, to the left iliac."),
    pulse("#ao-sma, #ao-renr", "b", times=3, note="Two branches from it: still well perfused."), flow("#f-ao-sma", "b", color=RD, r=5, count=2, dur=1.6)]),
 D("Watch it for growth",
   "{w}The danger of a perfused false channel is slow enlargement. {t}So imaging is repeated at one month, three to six months, twelve months, then yearly. {i}Intervention is kept for malperfusion or growth.",
   d2,
   [*run, loop("#ao-an-desc", "w", until="i", opacity=.6, dur=1.3), note("The danger: slow enlargement.", "w"),
    show("#tph", "t"), show("#tp0", "t", at=.4), show("#tp1", "t", at=1.6), show("#tp2", "t", at=3.0), show("#tp3", "t", at=4.2), note("Imaging: 1, 3 to 6, 12 months, then yearly.", "t"),
    note("Intervene for malperfusion or growth.", "i")]),
 WN("{a}A branched endograft is a major operation for an aorta of normal size. {b}A covered endograft is kept for growth. {c}Fenestration treats malperfusion, and there is none.",
    [W("a", 0, "A **major operation** for a normal-sized aorta."), W("b", 1, "Kept for **growth**."), W("c", 2, "Treats **malperfusion**: there is none.")]),
 R("Take home. {a}Residual false channel, normal diameters, no malperfusion: {b}watch for growth. {answer}Repeat the CT angiogram in one month.",
   [("a", "Normal diameters, **no malperfusion**"), ("b", "**Watch for growth**: 1, 3 to 6, 12 months, yearly")],
   "**Repeat CTA in 1 month**"),
])
