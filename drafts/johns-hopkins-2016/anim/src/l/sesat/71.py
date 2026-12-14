from sb import *
from atlas import *
from propk import *
from mazek import *
import ecgk

V = "0 0 1000 1090"; E = dict(x=60, w=880, secs=4.0); YE, HE = 920, 150
SIN, JUN, PACE = (ecgk.ecg(kd, y=YE + .62 * HE, **E) for kd in ("sinus", "junctional", "apace"))
names = (txt(400, 262, "left atrium, from behind") + txt(400, 456, "pulmonary veins") + txt(400, 812, "mitral annulus") + lab("l-sn", 590, 130, ["sinus", "node"], MZP["sn"])
         + lab("l-ra", 600, 850, "right atrium", (700, 640)))
ring = lambda u=None: loop("#mz-sn-ring", opacity=.9, scale=1.5, svgOrigin="838 268", dur=.45, **({"until": u} if u else {}))
d1 = SVG(V, maze(ra=False) + names + ecgk.strip("sinus", "e1", y=YE, h=HE, **E))
d2 = SVG(V, maze() + names + ecgk.strip("sinus", "e1", y=YE, h=HE, **E))

save(71, "The Maze and the pacemaker", "71", [
 Q("The question. A man is to have coronary bypass with a Cox-Maze four procedure. What will most strongly affect his need for a permanent pacemaker?",
   "CABG with a **Cox-Maze IV** for chronic atrial fibrillation. He asks about the need for a **permanent pacemaker**: what affects it most?", ask="The strongest influence on the need for a pacemaker?"),
 A("The answer is {reveal}B. {state}A biatrial rather than a left atrial lesion set.",
   ["Left atrial size", "Performing a biatrial CMIV compared to a left atrial CMIV", "The need for associated CABG", "The pre-operative duration of his atrial fibrillation"], 1,
   "**A biatrial lesion set**, rather than a left atrial one."),
 DIV,
 D("The left atrial lesions",
   "{l}The left atrial lesions box in the pulmonary veins and run to the mitral annulus and the appendage. {s}All of them lie far from the sinus node.",
   d1,
   [ring(), drw("#mz-box", "l", dur=2.4, note="A box isolates the pulmonary veins."), drw("#mz-mi", "l", dur=.8, at=2.4), drw("#mz-laal", "l", dur=.6, at=3.2),
    pulse("#mz-sn", "s", times=2, note="All of it far from the sinus node.")]),
 D("The right atrial lesions",
   "{r}The biatrial set adds lesions across the right atrium, from one vena cava to the other. {n}These pass close to the sinus node and its artery, {p}so sinus node dysfunction, and with it a permanent pacemaker, is more frequent.",
   d2,
   [ring("n"), drw("#mz-cava", "r", dur=1.6, note="Right atrial lesions, cava to cava."), drw("#mz-tv", "r", dur=.9, at=1.6), drw("#mz-raal", "r", dur=.7, at=2.5),
    pulse("#mz-sn", "n", times=3, note="They pass close to the sinus node."), to("#e1", "n", attr={"d": JUN}, dur=.5, at=1.6),
    to("#e1", "p", attr={"d": PACE}, dur=.5, at=1.2), note("More sinus node dysfunction: a pacemaker.", "p")]),
 WN("{a}Left atrial size {d}and the duration of fibrillation predict whether sinus rhythm returns, rather than pacing. {c}Adding bypass grafts changes little.",
    [W("a", 0, "Predicts **rhythm**, not pacing."), W("d", 3, "Predicts **rhythm**, not pacing."), W("c", 2, "Changes **little**.")]),
 R("Take home. {a}Right atrial lesions lie near the sinus node. {b}The biatrial set gains a little rhythm control, and costs more pacemakers. {answer}Biatrial rather than left atrial Maze.",
   [("a", "Right atrial lesions: near the **sinus node**"), ("b", "Biatrial: a little more rhythm, **more pacemakers**")],
   "**Biatrial versus left atrial lesion set**"),
])
