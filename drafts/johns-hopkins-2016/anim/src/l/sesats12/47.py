from sb import *
from atlas import *
from cabgk import *
import cabgk
from propk import *

_keep = COR["rca"]; COR["rca"] = cabgk.RCA_SMALL
les = ischemia("rca", .84, w=56) + stenosis("rca", .8, "tight"); px, py, _ = at(COR["rca"], .8); mx, my, _ = at(COR["rca"], .45)
COR["rca"] = _keep
heart = SVG("0 0 1000 950", heart_front("left") + les + lab("l-r", 30, 890, ["small right", "coronary"], (round(mx), round(my))))
weigh = SVG("0 40 1000 780", bars("b", 110, 170, 560, [("Muscle at stake", 8, "good", "very little"), ("Risk of an operation", 55, "bad", "real")], gap=150, vmax=100)
            + pill("p1", 220, 600, "tab", "neu") + txt(220, 700, "aspirin", ident="t1") + pill("p2", 500, 600, "tab", "gold") + txt(500, 700, "statin", ident="t2")
            + pill("p3", 780, 600, "cap", "ven", "neu") + txt(780, 700, "blood pressure", ident="t3"))

save(47, "A lesion that needs no operation", "47", [
 Q("The question. A man of seventy-five has an eighty percent lesion in the distal part of a nondominant right coronary artery. He has no chest pain and no breathlessness, and his ejection fraction is normal. The best management?",
   "Age 75. An **80% distal lesion** in a **nondominant** RCA. **No symptoms**. Normal ejection fraction, normal valves.", ask="The best management?"),
 A("The answer is {reveal}D. {state}Optimized medical therapy.",
   ["Off-pump bypass with internal mammary artery graft", "On-pump bypass with radial artery graft", "On-pump bypass with saphenous vein graft", "Optimized medical therapy"], 3,
   "**Optimized medical therapy**."),
 DIV,
 D("How much muscle is at stake?",
   "{d}In a left-dominant heart the right coronary is small. {l}A lesion in its distal part threatens very little muscle. {s}Surgery prolongs life in left main disease, three-vessel disease and proximal left anterior descending disease, not here.",
   heart,
   [show("#l-r", "d"), pulse("#rca", "d", times=2), cam("#st-rca", "l", pad=190), show("#isc-rca", "l", at=.7, dur=.9, note="A small territory beyond the lesion."),
    cam(cue="s"), pulse("#lad", "s", times=2, note="Survival benefit: left main, 3-vessel, proximal LAD.")]),
 D("Treat the disease, not the picture",
   "{n}He has no symptoms to relieve, {r}and every bypass operation carries a real risk. {m}So treat the disease itself: aspirin, a statin, and control of blood pressure and the other risk factors.",
   weigh,
   [*grow("b", 0, "n"), *grow("b", 1, "r"), show("#p1, #t1, #p2, #t2, #p3, #t3", "m", pop=True, stagger=.15, note="Treat the disease itself.")]),
 WN("{a}Off-pump with a mammary artery, {b}on-pump with a radial artery, {c}or with a vein: each adds operative risk and no benefit.",
    [W("a", 0, "No symptoms to **relieve**."), W("b", 1, "No **survival** gain here."), W("c", 2, "Operative risk, **no benefit**.")]),
 R("Take home. {a}Revascularise to relieve symptoms or to prolong life. {b}A small territory without symptoms offers neither. {answer}Optimized medical therapy.",
   [("a", "Revascularise for **symptoms** or **survival**"), ("b", "Small territory, no symptoms: **neither**")],
   "**Optimized medical therapy**"),
])
