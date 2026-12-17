from sb import *
from atlas import *
from cabgk import *
from propk import *

RED = "#D9584A"
rt = SVG("40 0 920 800", roots("alca") + txt(ROOT_PT["ao"][0], ROOT_PT["ao"][1], "aorta") + txt(ROOT_PT["pt"][0], ROOT_PT["pt"][1] - 30, "pulmonary") + txt(ROOT_PT["pt"][0], ROOT_PT["pt"][1] + 8, "artery")
         + lab("l-lca", 560, 716, "left coronary", (690, 536), frm=(680, 686)))

save(251, "A left coronary artery from the wrong sinus", "251", [
 Q("The question. A fifteen-year-old has exertional chest pain. His left coronary artery arises from the right sinus of Valsalva. The recommended treatment?",
   "Age 15, **exertional chest pain**. Anomalous aortic origin of a coronary artery: the **left coronary arises from the right sinus** of Valsalva.", ask="The recommended treatment?"),
 A("The answer is {reveal}D. {state}Unroofing of the anomalous coronary artery.",
   ["Activity restriction with close follow-up", "Coronary artery bypass grafting", "Medical treatment with a beta-blocker", "Unroofing of the anomalous coronary artery"], 3,
   "**Unroofing** of the anomalous coronary."),
 DIV,
 D("Why this artery is dangerous",
   "{o}The left coronary arises from the right sinus, through a slit-like mouth. {w}Its first part runs inside the aortic wall, between the two great arteries. {s}On exercise they swell and squeeze it: {d}the left ventricle loses its supply, and sudden death can follow.",
   rt,
   [flow("#f-lm", "o", until="s", color=RED, r=6), flow("#f-lad", "o", until="s", color=RED, r=5), flow("#f-cx", "o", until="s", color=RED, r=5),
    cam("#o-slit", "o", pad=210), pulse("#o-slit", "o", at=.9, times=2, note="A slit-like mouth, in the wrong sinus."),
    pulse("#im", "w", times=2, note="The first part runs inside the aortic wall."),
    cam(cue="s"), flow("#f-sq1", "s", count=3, dur=.9, color="#25282D", r=7), flow("#f-sq2", "s", count=3, dur=.9, color="#25282D", r=7, note="On exercise the great arteries squeeze it."),
    to("#lm, #lad, #cx", "d", opacity=.3, dur=1.0, note="The left ventricle loses its supply.")]),
 D("Unroofing",
   "{u}The surgeon opens the wall between that segment and the aortic lumen. {n}The new mouth is wide, and sits in the correct sinus. {f}Flow is normal again, with no graft.",
   rt,
   [cam("#im", "u", pad=230), to("#im", "u", attr={"d": ROOT_IM["alca"]["open"]}, dur=1.4, at=.7), hide("#o-slit", "u", at=.8, note="The segment is laid open into the aorta."),
    show("#neo", "n", note="A wide new mouth in the correct sinus."), cam(cue="f"),
    flow("#f-lm", "f", color=RED, r=7, count=4), flow("#f-lad", "f", color=RED, r=6, count=3), flow("#f-cx", "f", color=RED, r=6, count=3, note="Normal flow, and no graft.")]),
 WN("{a}Restricting activity, {c}or a beta-blocker, leaves the dangerous anatomy in place. {b}A bypass graft fails, because the native artery's flow at rest competes with it.",
    [W("a", 0, "The dangerous anatomy **stays**."), W("c", 2, "Does not open the **squeezed** segment."), W("b", 1, "**Competes** with native flow and fails.")]),
 R("Take home. {a}A left coronary from the right sinus, with symptoms, needs surgery. {b}Open its course in the wall. {answer}Unroofing.",
   [("a", "Left coronary from the right sinus: **surgery**"), ("b", "Open its course **in the wall**")],
   "**Unroofing** of the anomalous coronary"),
])
