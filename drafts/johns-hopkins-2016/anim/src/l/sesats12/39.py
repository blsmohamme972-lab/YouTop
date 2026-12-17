from sb import *
from atlas import *
from cabgk import *
from propk import *

wall = SVG("0 -70 1000 680", artery_long("normal") + lab("l-h", 60, -10, "blood in the wall", (470, 240)) + lab("l-t", 700, 580, "true lumen", (640, 380)))
x, y, _ = at(COR["lad"], .14)
heart = SVG("0 0 1000 950", heart_front() + ischemia("lad", .16, w=150) + f'<g id="dx"><circle cx="{x:.0f}" cy="{y:.0f}" r="22" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="7 5"/></g>'
            + stent("lad", .14) + lab("l-d", 806, 300, "dissection", (round(x), round(y))))

save(39, "Coronary dissection", "39", [
 Q("The question. Just after childbirth, a young woman has an ST elevation infarction. Angiography shows a dissection with a tight proximal left anterior descending stenosis; the anterior wall does not move. The best management?",
   "Age 35, **postpartum**, ST elevation MI. A **coronary dissection**: tight proximal LAD stenosis, no other disease. Anterior, apical and septal akinesis.", ask="The best next management?"),
 A("The answer is {reveal}B. {state}Percutaneous catheter intervention.",
   ["Coronary artery bypass grafting", "Percutaneous catheter intervention", "Medical management with beta blockers", "IV anticoagulation"], 1,
   "**Percutaneous catheter intervention**."),
 DIV,
 D("A dissection without atheroma",
   "{n}A healthy artery. {t}Blood enters the wall and collects there, {s}squeezing the true lumen from outside. {h}Many heal by themselves, so a stable patient with good flow is only watched.",
   wall,
   [flow("#f-al", until="t", count=6, dur=2.2, r=8, color="#D9584A"), *along_go("normal", "scad", "t", dur=1.6), flow("#f-al-hem", "t", count=3, dur=1.4, r=6, color="#B03D31"), show("#l-h", "t", at=.9),
    show("#l-t", "s"), flow("#f-al", "s", count=3, dur=3.2, r=5, color="#D9584A", note="The true lumen is squeezed from outside."),
    note("Stable, with good flow: it often heals by itself.", "h")]),
 D("Ongoing ischaemia: open it now",
   "{i}Here the stenosis is tight and proximal, and a large territory has stopped moving: ongoing ischaemia. {p}For one proximal lesion the fastest way is a stent, placed at once. {f}Flow returns.",
   heart,
   [show("#isc-lad", "i", dur=1.0, note="A large territory at risk."), pulse("#dx", "i", at=.8, times=2),
    cam("#dx", "p", pad=170), show("#stent-lad", "p", at=.8, pop=True, note="A stent presses the wall back."),
    cam(cue="f"), hide("#isc-lad, #dx, #l-d", "f", dur=1.2), flow("#f-lad", "f", color="#D9584A", r=7, count=6, note="Flow returns to the front wall.")]),
 WN("{a}Bypass surgery is kept for left main or multivessel dissection. {b}Beta blockers alone suit the stable patient. {c}Anticoagulation may extend the bleed in the wall.",
    [W("a", 0, "For **left main or multivessel** dissection."), W("b", 2, "Only for the **stable** patient."), W("c", 3, "May **extend** the haematoma.")]),
 R("Take home. {a}A stable spontaneous dissection is treated conservatively. {b}With ongoing ischaemia from one proximal lesion, stent it. {answer}Percutaneous catheter intervention.",
   [("a", "Stable dissection: **conservative**"), ("b", "Ongoing ischaemia, one proximal lesion: **stent**")],
   "**Percutaneous catheter intervention**"),
])
