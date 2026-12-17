from sb import *
from atlas import *
from cabgk import *
from propk import *

rt = SVG("40 0 920 800", roots("arca") + txt(ROOT_PT["ao"][0], ROOT_PT["ao"][1], "aorta") + txt(ROOT_PT["pt"][0], ROOT_PT["pt"][1] - 30, "pulmonary") + txt(ROOT_PT["pt"][0], ROOT_PT["pt"][1] + 8, "artery"))

save(35, "Anomalous right coronary", "35", [
 Q("The question. A man of forty-three has exertional chest tightness and proven posterior ischaemia. His right coronary arises from the left sinus and runs between the great arteries. The best treatment?",
   "Age 43: exertional symptoms and **reversible posterior ischaemia**. The RCA arises from the **left sinus** and runs **between the great arteries**.", ask="The best treatment?"),
 A("The answer is {reveal}D. {state}Surgical unroofing of the proximal right coronary artery and its orifice.",
   ["Percutaneous stenting of the proximal RCA", "Right internal thoracic artery graft to the mid RCA", "Vein graft to the mid RCA and ligation of the proximal RCA", "Surgical unroofing of the proximal RCA and orifice"], 3,
   "**Surgical unroofing** of the proximal RCA and its orifice."),
 DIV,
 D("Why this artery is dangerous",
   "{o}The right coronary arises from the left sinus through a slit-like mouth. {w}Its first part runs inside the aortic wall, between the two great arteries. {s}On exercise they swell, and the slit and that segment are squeezed shut.",
   rt,
   [flow("#f-rca", "o", until="s", color="#D9584A", r=6), cam("#o-slit", "o", pad=210), pulse("#o-slit", at=.9, times=2, note="A slit-like mouth, in the wrong sinus."),
    pulse("#im", "w", times=2, note="The first part runs inside the aortic wall."),
    cam(cue="s"), flow("#f-sq1", at=.7, count=3, dur=.9, color="#25282D", r=7), flow("#f-sq2", at=.7, count=3, dur=.9, color="#25282D", r=7, note="On exercise the great arteries squeeze it shut.")]),
 D("Unroofing",
   "{u}The surgeon opens the wall between that segment and the aortic lumen. {n}The new mouth is wide and sits in the right sinus. {f}Flow is normal again, with no graft.",
   rt,
   [cam("#im", "u", pad=230), to("#im", attr={"d": ROOT_IM["arca"]["open"]}, dur=1.4, at=.7), hide("#o-slit", at=.8, note="The wall segment is laid open into the aorta."),
    show("#neo", "n", note="A wide new mouth in the correct sinus."), cam(cue="f"), flow("#f-rca", "f", color="#D9584A", r=7, count=6, note="Normal flow, and no graft.")]),
 WN("{a}A stent does not hold a squeezed segment open. {b}A graft competes with the artery's own flow and fails, {c}with or without ligation.",
    [W("a", 0, "Does not hold a **squeezed** segment open."), W("b", 1, "**Competes** with native flow and fails."), W("c", 2, "A graft that fails, and a **ligated** artery.")]),
 R("Take home. {a}The slit and the course inside the wall are the danger. {b}Unroofing removes both. {answer}Surgical unroofing of the proximal right coronary artery.",
   [("a", "Danger: the **slit** and the **course in the wall**"), ("b", "Unroofing removes both, **without a graft**")],
   "**Surgical unroofing** of the proximal RCA and orifice"),
])
