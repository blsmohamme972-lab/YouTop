from sb import *
from atlas import *
from propk import *
import cabgk, cpbk
from aok import on

COLD = "#2F7FB8"; GY, GH = 650, 240
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
lsvc = tube("M905 40 C930 200 910 400 880 500", 26, "ven", "lsvc")
big = '<g id="bigsinus" opacity="0">' + cabgk.ghost(cpbk.CV["cs"], 40, "", "ven") + cabgk.ghost("M884 480 C878 505 870 530 862 548", 24, "", "ven") + '</g>'
esc = fp("f-esc", "M500 822 C600 818 700 792 748 764 C826 712 866 620 862 548 L880 500 C910 400 930 200 905 40")
snare = '<g id="snare"><ellipse cx="916" cy="250" rx="25" ry="9" fill="none" stroke="#2B2E34" stroke-width="6"/><path d="M941 250 L1000 232" fill="none" stroke="#2B2E34" stroke-width="6" stroke-linecap="round"/></g>'
labs = txt(67, 930, "pressure", "big") + lab("l-ls", 950, 150, ["left", "SVC"], (920, 196), frm=(944, 172), size="big")
def pic(frac, *ids):
    b = lsvc + cabgk.heart_front() + cpbk.veins_front(True) + big + esc + gauge("lp", 40, GY, 54, GH, "#5B6EBA", "", frac) + labs + snare
    return SVG("0 0 1090 950", on(b, *ids) if ids else b)
d1, d2 = pic(.55), pic(.12, "bigsinus")

save(96, "Retrograde cardioplegia that does not work", "96", [
 Q("The question. During aortic valve replacement for severe regurgitation, retrograde cardioplegia is given. The line pressure is low, and the heart does not arrest. The most likely reason?",
   "Aortic valve replacement for severe regurgitation. Clamp on, **retrograde cardioplegia**: **low line pressure**, and the heart **does not arrest**.", ask="The most likely reason?"),
 A("The answer is {reveal}B. {state}A persistent left superior vena cava.",
   ["Aortic cross-clamp is not fully occlusive", "Presence of a persistent left superior vena cava", "Presence of unrecognized coronary artery disease", "Retrograde cardioplegia cannula is too far into the coronary sinus"], 1,
   "**A persistent left superior vena cava**."),
 DIV,
 D("Where the cardioplegia goes",
   "{g}Retrograde cardioplegia is pumped into the coronary sinus, behind a balloon. {v}A persistent left superior vena cava drains into that sinus, and widens it. {e}So the solution runs away up the vein: {p}low pressure, and no arrest.",
   d1,
   [flow("#f-cv-cs", color=COLD, r=6, count=3, dur=1.8, until="e"),
    pulse("#cv-cath", "g", times=2, note="Retrograde: into the coronary sinus."),
    show("#lsvc", "v"), show("#l-ls", "v"), to("#bigsinus", "v", opacity=1, dur=.8, note="A left SVC drains into the sinus: wide."),
    flow("#f-esc", "e", color=COLD, r=6, count=5, dur=2.6), to("#lpf", "e", attr=gset(GY, GH, .12), dur=1.6, note="The solution escapes up the vein."),
    note("Low pressure, and no arrest.", "p")],
   hidden=["#snare"]),
 D("Two ways out",
   "If a bridging vein is present, {s}the left cava can be snared during delivery. {f}The solution then fills the cardiac veins, {c}and the heart stops. {a}Otherwise, give it antegrade, into the coronary ostia.",
   d2,
   [flow("#f-esc", color=COLD, r=6, count=5, dur=2.6, until="s"),
    show("#snare", "s", note="A bridging vein? Snare the left SVC."),
    flow("#f-cv-cs", "f", color=COLD, r=6, count=3, dur=1.8, until="a"), flow("#f-cv-gcv", "f", color=COLD, r=5, count=3, dur=2.4, until="a"), flow("#f-cv-mar", "f", color=COLD, r=5, count=2, dur=2.0, until="a"),
    to("#lpf", "f", attr=gset(GY, GH, .6), dur=1.4, note="The solution fills the cardiac veins,"),
    to("#cv-cool", "c", opacity=1, dur=1.6, note="and the heart stops."),
    flow("#f-an-lad", "a", color=COLD, r=5, count=3, dur=2.2), flow("#f-an-cx", "a", color=COLD, r=5, count=2, dur=2.2), flow("#f-an-rca", "a", color=COLD, r=5, count=3, dur=2.4, note="Or antegrade, into the coronary ostia.")]),
 WN("{a}A leaking clamp {c}or coronary disease does not lower the retrograde pressure. {d}A cannula pushed too far gives a high pressure, not a low one.",
    [W("a", 0, "Does not lower the **retrograde** pressure."), W("c", 2, "Nor does **coronary disease**."), W("d", 3, "Too far in: a **high** pressure.")]),
 R("Take home. {a}Low retrograde pressure, and the heart beats on: {b}the solution is escaping. {answer}A persistent left superior vena cava.",
   [("a", "Low retrograde pressure, **no arrest**"), ("b", "The solution is **escaping**")],
   "**A persistent left superior vena cava**"),
])
