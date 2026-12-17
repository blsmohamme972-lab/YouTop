from sb import *
from atlas import *
from propk import *
from cabgk import flowp
from aok import *

cal = lambda i, x, y, w=44: f'<path id="m{i}" d="M{x - w} {y} L{x + w} {y} M{x - w} {y - 12} v24 M{x + w} {y - 12} v24" fill="none" stroke="#25282D" stroke-width="5" stroke-linecap="round" opacity="0"/>'
weak = SVG(VB_AO, aorta() + flowp("f-ar", "M400 472 C394 520 382 566 372 612") + lab("l-r", 316, 420, "root", AOP["root"], anchor="end"))
scan = SVG(VB_AO, on(aorta(), "ao-an-root")
           + '<path id="fan" d="M236 700 L312 396 A300 300 0 0 1 526 566 Z" fill="#E3A33B" stroke="#B97F1E" stroke-width="4" opacity="0"/>'
           + '<rect id="scan" x="200" y="150" width="620" height="16" fill="#5563B8" opacity="0"/>'
           + cal(1, 399, 462, 54) + cal(2, 413, 351) + cal(3, 640, 510) + cal(4, 640, 717))

save(24, "A new Marfan diagnosis: the whole aorta", "24", [
 Q("The question. A tall, thin woman of twenty-one with long fingers and a pectus has moderate aortic regurgitation, and a mutation at fifteen q twenty-one. The best next step?",
   "21-year-old woman: **tall and thin, long fingers, pectus excavatum**. Echo: **moderate aortic regurgitation**. Genetic test: **mutation at 15q21**.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}A CT scan of the aorta.",
   ["Carotid duplex", "CT scan", "Chest X-ray", "Pulmonary function testing"], 1,
   "**A CT scan**: image the whole aorta."),
 DIV,
 D("A weak wall, from end to end",
   "{g}The gene at fifteen q twenty-one makes fibrillin: this is Marfan syndrome. {w}The weak wall runs the whole length of the aorta. {r}The root dilates first, and her valve already leaks.",
   weak,
   [beat("#ao-heart", scale=.96, bpm=76), flow("#f-ao-out", color="#D9584A", r=7, count=4, dur=2.6),
    note("15q21: the fibrillin gene. Marfan syndrome.", "g"),
    pulse("#ao-body", "w", times=2, note="A weak wall along the whole aorta."),
    to("#ao-an-root", "r", opacity=1, dur=1.2, note="The root dilates first; her valve leaks."), show("#l-r", "r"),
    flow("#f-ar", "r", at=1.0, color="#C7392B", r=7, count=4, dur=1.1)]),
 D("Echo sees the root; CT sees it all",
   "{e}Echo sees the root and the valve, but little beyond. {c}A CT of the chest and abdomen measures every segment, {s}and finds a silent aneurysm or dissection. It is her baseline.",
   scan,
   [beat("#ao-heart", scale=.96, bpm=76),
    to("#fan", "e", opacity=.42, dur=.6, note="Echo: the root and the valve only."),
    to("#fan", "c", opacity=0, dur=.4), to("#scan", "c", opacity=.75, dur=.3, note="CT: every segment is measured."), to("#scan", "c", y=830, dur=3.2, at=.3, ease="none"),
    to("#m2", "c", opacity=1, dur=.2, at=1.1), to("#m1", "c", opacity=1, dur=.2, at=1.5), to("#m3", "c", opacity=1, dur=.2, at=1.7), to("#m4", "c", opacity=1, dur=.2, at=2.5),
    to("#scan", "s", opacity=0, dur=.4), pulse("#m1, #m2, #m3, #m4", "s", times=2, note="A baseline for the years to come.")]),
 WN("{a}A carotid duplex looks at the wrong arteries. {c}A chest film is too crude to measure the aorta. {d}Lung function tests answer nothing about it.",
    [W("a", 0, "The **wrong arteries**."), W("c", 2, "Too **crude** to measure."), W("d", 3, "**Not** an aortic test.")]),
 R("Take home. {a}A new diagnosis of Marfan syndrome: image the whole aorta, {b}then follow it. {answer}A CT scan.",
   [("a", "New Marfan: **image the whole aorta**"), ("b", "Echo sees **only the root and the valve**")],
   "**CT scan**"),
])
