from sb import *
from atlas import *
from propk import *
import ecgk, clink

RED = "#D9584A"; BLU = "#5B6EBA"; GY, GH = 420, 300
S_, SC = 4.0, 9.0; EX, EY, EW, EH = 40, 40, 920, 230
E = lambda kind, rate: ecgk.ecg(kind, EX, EY + .62 * EH, EW * (S_ + SC) / S_, S_ + SC, rate=rate)
RUN = dict(x=-SC * EW / S_, ease="none")
def pic(mf, cf):
    o = ecgk.strip("af", "ecg", EX, EY, EW, EH, secs=S_, scroll=SC, rate=138)
    o += '<g id="hw"><g transform="translate(10 246) scale(.66)">' + clink.heart4() + '</g></g>'
    o += gauge("gm", 640, GY, 60, GH, RED, "", mf) + txt(670, GY + GH + 52, "MAP", "big") + gauge("gc", 800, GY, 60, GH, BLU, "", cf) + txt(830, GY + GH + 52, "CVP", "big")
    o += txt(750, 386, "EF 25%", "big", ident="t-ef") + txt(750, 386, "amiodarone", "big", ident="t-am")
    o += txt(930, 316, "138 / min", anchor="end", ident="t-hr1") + txt(930, 316, "78 / min", anchor="end", ident="t-hr2")
    return SVG("0 20 960 870", o)
d1, d2 = pic(.5, .5), pic(.36, .85)

save(114, "Fast atrial fibrillation on a weak heart", "114", [
 Q("The question. After bypass grafting, a man with an ejection fraction of twenty-five percent develops fast atrial fibrillation. His venous pressure is high, his pressure borderline, and he feels ill. The best next treatment?",
   "After CABG, **EF 25%**: new atrial fibrillation at 125 to 145/min. CVP 25 mmHg, MAP 68 mmHg, no inotropes. He feels ill.", ask="The best next treatment?"),
 A("The answer is {reveal}A. {state}Give intravenous amiodarone.",
   ["Intravenous amiodarone", "Intravenous diltiazem", "Intravenous metoprolol", "Obtain an echocardiogram"], 0,
   "Give **intravenous amiodarone**."),
 DIV,
 D("A fast rhythm on a weak pump",
   "{f}The atria fibrillate, and the ventricles race at one hundred and forty. {w}A weak ventricle needs time to fill: at this rate it ejects little, {p}so pressure sags and blood backs up into the veins.",
   d1,
   [to("#ecg", dur=17, **RUN), beat("#hw", bpm=138, scale=.985), loop("#la", x=2, y=-2, dur=.06), loop("#ra", x=-2, y=2, dur=.07),
    note("The atria fibrillate; the ventricles race.", "f"),
    pulse("#lv", "w", times=2, note="A weak ventricle needs time to fill."),
    to("#gmf", "p", attr=gset(GY, GH, .36), dur=1.4), to("#gcf", "p", attr=gset(GY, GH, .85), dur=1.4, note="Pressure sags; blood backs up.")],
   hidden=["#t-am", "#t-hr2"]),
 D("Slow the rate, spare the squeeze",
   "{a}Amiodarone slows conduction through the node, {s}and often restores sinus rhythm. {i}It hardly weakens contraction, so the ventricle {r}fills, ejects more, and pressure recovers.",
   d2,
   [to("#ecg", dur=14, **RUN), beat("#hw", bpm=138, scale=.985, until="s"), loop("#la", until="s", x=2, y=-2, dur=.06), loop("#ra", until="s", x=-2, y=2, dur=.07),
    show("#t-am", "a"), to("#ecg", "a", attr={"d": E("afc", 98)}, dur=1.6, at=.4, note="Amiodarone slows the node,"),
    to("#ecg", "s", attr={"d": E("sinus", 78)}, dur=1.4), hide("#t-hr1", "s"), show("#t-hr2", "s", note="and often restores sinus rhythm."),
    beat("#hw", "s", bpm=78, scale=.95, at=.2),
    note("It hardly weakens contraction:", "i"),
    to("#gmf", "r", attr=gset(GY, GH, .6), dur=1.4), to("#gcf", "r", attr=gset(GY, GH, .5), dur=1.4, note="more filling, more output, better pressure.")],
   hidden=["#t-ef"]),
 WN("{b}Diltiazem {c}and metoprolol slow the rate too, but they weaken a failing ventricle and can tip it into shock. {d}An echocardiogram only delays treatment.",
    [W("b", 1, "A **negative inotrope**: risk of shock."), W("c", 2, "Also **weakens** a failing ventricle."), W("d", 3, "Only **delays** the treatment.")]),
 R("Take home. {a}Fast atrial fibrillation with a weak ventricle: {b}control it without negative inotropes. {answer}Intravenous amiodarone.",
   [("a", "Fast AF on a **weak ventricle**"), ("b", "Control it **without negative inotropes**")],
   "**Intravenous amiodarone**"),
])
