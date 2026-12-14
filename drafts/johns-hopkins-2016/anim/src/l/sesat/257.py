from sb import *
from atlas import *
from propk import *
from h4 import h4, LV, LA

RED = "#D9584A"; GOLD = "#E6B94F"
HID = ["#h-sv", "#h-sec", "#h-pri", "#h-vsd"]
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
VSD, VSDB = "M468 640 L530 640 L530 664 L468 664 Z", "M466 556 L534 556 L534 744 L466 744 Z"
LVB = "M536 496 L808 496 C800 664 680 826 528 866 C518 724 524 600 536 496 Z"
LAB = "M510 240 L600 226 C716 216 812 234 822 300 C828 352 822 404 810 448 L510 448 Z"
svg = SVG("100 30 860 900", '<g id="hw">' + h4() + f'<path id="vsd" d="{VSD}" fill="#C9B6DA"/><path id="jet" d="M470 652 L326 612 L326 692 Z" fill="#F6E27A" opacity="0"/></g>'
          + fp("f-jet", "M600 652 L470 652 L326 652") + fp("f-big", "M660 700 C600 690 540 670 470 650 C420 630 384 590 372 540")
          + txt(348, 362, "right atrium") + txt(655, 362, "left atrium") + txt(352, 530, "RV") + txt(660, 606, "LV")
          + '<g id="p-rv">' + txt(352, 580, "20", "big") + '</g><g id="p-rvb" opacity="0">' + txt(352, 580, "70", "big") + '</g><g id="p-lv">' + txt(660, 656, "120", "big") + '</g>'
          + '<g id="bern">' + txt(850, 100, "4 × 5² =") + txt(850, 150, "100 mmHg", "big") + '</g>'
          + '<g id="cap-l">' + txt(850, 100, "a large") + txt(850, 140, "defect") + '</g>')

save(257, "A small ventricular septal defect with a fast jet", "257", [
 Q("The question. A twenty-two-year-old has an incidental murmur. Echo shows a mid-muscular ventricular septal defect with a jet of five metres per second, no chamber enlargement and a normal right ventricular pressure. Best management?",
   "Age 22, incidental holosystolic murmur. Echo: **mid-muscular VSD**, peak velocity **5 m/s**, **no chamber enlargement**, normal right ventricular systolic pressure.", ask="The best management?"),
 A("The answer is {reveal}C. {state}Observation with echocardiographic follow-up.",
   ["Cardiac catheterization to obtain a Qp:Qs", "Device closure of the VSD", "Observation and echocardiographic follow-up", "Surgical closure of the VSD"], 2,
   "**Observe**, with echo follow-up."),
 DIV,
 D("A fast jet means a small hole",
   "{j}The jet is fast because the hole is small. {f}Four times the velocity squared gives a gradient of one hundred millimetres of mercury: {p}the left ventricle stays far above the right. {t}The defect is restrictive, and the shunt is tiny.",
   svg,
   [beat("#hw", bpm=72, scale=.985), loop("#jet", "j", opacity=.85, dur=.4), flow("#f-jet", "j", color=GOLD, r=5, count=3, dur=.5, note="A fast jet: the hole is small."),
    show("#bern", "f", note="4 × velocity² = the pressure gradient."),
    show("#p-lv", "p"), show("#p-rv", "p", at=.5, note="Left ventricle far above the right."),
    pulse("#vsd", "t", times=2, note="Restrictive: the shunt is tiny.")],
   hidden=HID + ["#cap-l"]),
 D("When would it need closing?",
   "{g}A large defect lets a flood through the lungs: {d}the left atrium and ventricle dilate, and the pulmonary pressure rises. {n}Closure is for that, or after endocarditis. {o}None of it is here.",
   svg,
   [beat("#hw", bpm=72, scale=.985), loop("#jet", opacity=.85, dur=.4, until="g"), flow("#f-jet", color=GOLD, r=5, count=3, dur=.5, until="g"),
    to("#jet", "g", opacity=0, dur=.2), hide("#bern", "g"), show("#cap-l", "g"), to("#vsd", "g", attr={"d": VSDB}, dur=1.0),
    flow("#f-big", "g", color=RED, r=8, count=5, dur=1.6, until="n", note="A large defect floods the lungs."),
    to("#lv", "d", attr={"d": LVB}, dur=1.4), to("#la", "d", attr={"d": LAB}, dur=1.4), to("#p-rv", "d", opacity=0, dur=.4),
    to("#p-rvb", "d", opacity=1, dur=.4, at=.4, note="Left heart dilates; lung pressure rises."),
    note("Closure is for that, or after endocarditis.", "n"),
    to("#vsd", "o", attr={"d": VSD}, dur=1.0), to("#lv", "o", attr={"d": LV}, dur=1.0), to("#la", "o", attr={"d": LA}, dur=1.0), to("#p-rvb", "o", opacity=0, dur=.4),
    to("#p-rv", "o", opacity=1, dur=.4, at=.4), hide("#cap-l", "o"), loop("#jet", "o", opacity=.85, dur=.4, at=1.0, note="None of it here: observe.")],
   hidden=HID + ["#bern"]),
 WN("{a}Catheterization to measure the shunt adds nothing. {b}A device and {d}surgery carry risk without benefit.",
    [W("a", 0, "The shunt is plainly **small**: adds nothing."), W("b", 1, "**Risk** without benefit."), W("d", 3, "**Risk** without benefit.")]),
 R("Take home. {a}A fast jet marks a restrictive defect. {b}No enlargement, normal pressures: no closure. {answer}Observe, with echo follow-up.",
   [("a", "A fast jet = a **restrictive** defect"), ("b", "No enlargement, normal pressures: **no closure**")],
   "**Observe**, with echo follow-up"),
])
