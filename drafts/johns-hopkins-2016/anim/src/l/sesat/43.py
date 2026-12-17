from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 950", heart_front() + stenosis("rca", .4, "tight") + stenosis("cx", .3, "tight") + stenosis("lad", .25, "moderate")
            + lab("l-rca", 96, 500, "90%", (315, 553)) + lab("l-cx", 836, 386, "70%", (729, 444)) + lab("l-lad", 770, 540, ["how", "tight?"], (689, 544), "hl"))
wire = SVG("0 60 1000 800", ffr("plaque", 1.0, 1.0, labels=("", "")) + txt(175, 806, "aorta") + txt(795, 806, "beyond")
           + f'<path id="thr" class="guide" d="M728 588 L862 588"/>' + txt(874, 600, "0.80", anchor="start", ident="t-thr")
           + txt(486, 640, "FFR 0.75", cls="big bad", ident="t-ffr") + txt(486, 696, "significant", cls="bad", ident="t-sig"))

save(43, "Fractional flow reserve", "43", [
 Q("The question. A woman with stable angina has a seventy percent circumflex and a ninety percent right coronary lesion. The catheter slips into the left anterior descending, whose disease is hard to quantify. What is the best next step?",
   "Circumflex **70%**, RCA **90%**. A short left main: the catheter slips into the LAD, whose disease is **hard to quantify**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Measure the fractional flow reserve of the coronary arteries.",
   ["CABG to the circumflex and right coronary arteries", "Drug-eluting stents to the circumflex and RCA", "Fractional flow reserve measurement", "Intravascular ultrasound measurement"], 2,
   "Measure the **fractional flow reserve**."),
 DIV,
 D("Is the third lesion significant?",
   "{s}Two lesions are clear. {q}The third, in the left anterior descending, cannot be judged by eye, {c}and it decides the plan: two grafts, or three.",
   heart,
   [to("#laa", opacity=.25, dur=.01), show("#st-rca, #st-cx, #l-rca, #l-cx", "s", pop=True, stagger=.15),
    cam("#st-lad", "q", pad=200), show("#st-lad, #l-lad", at=.7, pop=True), pulse("#st-lad", at=1.4, times=2), cam(cue="c", note="It decides: two grafts, or three.")]),
 D("A pressure wire answers",
   "{g}A guiding catheter reads the pressure in the aorta. {w}A pressure wire crosses the narrowing and reads the pressure beyond it, at maximal flow. {n}A ratio of zero point eight or less means the lesion limits flow, and deserves a graft.",
   wire,
   [to("#ff-sensor", x=-650, dur=.01), flow("#f-ff", "g", count=5, dur=2.4, r=7, color="#D9584A"), pulse("#ff-guide", "g", times=1),
    drw("#ff-wire path", "w", dur=1.2), show("#ff-sensor", at=.1), to("#ff-sensor", x=0, dur=1.5, at=.2), to("#pdf", attr=gset(GA_Y, GA_H, .75), dur=1.2, at=1.8, note="Distal pressure over aortic pressure."),
    show("#thr, #t-thr", "n"), show("#t-ffr, #t-sig", at=.5, pop=True)]),
 WN("{a}Grafting or {b}stenting only two vessels ignores the question. {c}Intravascular ultrasound shows the wall, not the flow.",
    [W("a", 0, "May leave a **significant LAD** ungrafted."), W("b", 1, "Decides **before** the LAD is known."), W("c", 3, "Shows the wall, **not the flow**.")]),
 R("Take home. {a}An uncertain lesion needs a number. {b}Zero point eight or less is significant. {answer}Fractional flow reserve.",
   [("a", "Uncertain on the angiogram: **measure it**"), ("b", "FFR **0.80 or less**: significant")],
   "**Fractional flow reserve** measurement"),
])
