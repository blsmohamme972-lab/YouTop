from sb import *
from atlas import *
from propk import *
import aok
from aok import on, aorta

RED = "#D9584A"; VBH = "200 0 620 540"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
sx, sy = aok.C(1.05, -(31 + 56 * .8)); gx, gy = aok.C(.42, 27); ax, ay = aok.C(.45, 8)
TR = f"M{gx:.0f} {gy:.0f} C330 322 330 250 380 215"
LIA, LIB = "C400 200 430 196 455 196", "C420 150 480 138 534 158"
gt = lambda d, w=20: tube(d, w, "graft", cap="round")
debr = '<g id="debr" opacity="0">' + gt(TR, 24) + gt("M380 215 " + LIA) + gt("M380 215 " + LIB) + gt(aok.LSA["csb"], 16) + '</g>'
ties = '<g id="ties">' + "".join(f'<path d="{d}" fill="none" stroke="#2B2E34" stroke-width="7" stroke-linecap="round"/>' for d in ("M446 224 L480 219", "M518 196 L550 196", "M597 205 L623 219")) + '</g>'
flows = (fp("f-gA", TR + " " + LIA + " L458 181 C465 141 462 118 462 66") + fp("f-gB", TR + " " + LIB + " L535 66")
         + fp("f-sac", f"M{sx:.0f} {sy - 38:.0f} C{sx - 46:.0f} {sy - 30:.0f} {sx - 46:.0f} {sy + 30:.0f} {sx:.0f} {sy + 38:.0f} C{sx + 46:.0f} {sy + 30:.0f} {sx + 46:.0f} {sy - 30:.0f} {sx:.0f} {sy - 38:.0f}"))
base = aorta(heart=False) + aok._sac("sacan", 1.05, r=56, on=True)
d1 = SVG(VBH, base + flows + lab("l-sac", round(sx - 54), round(sy + 104), ["saccular", "aneurysm", "6 cm"], (round(sx), round(sy + 42)), frm=(round(sx), round(sy + 78)), size="s")
         + lab("l-asc", 204, 296, ["ascending", "aorta:", "3.4 cm"], (round(ax), round(ay)), frm=(314, 322)))
d2 = SVG(VBH, base + debr + aok._stent("endo", .6, 1.95, w=56) + ties + flows)
SACV = f"{sx - 215:.0f} {sy - 160:.0f} 430 374.5"; ARCV = "290 50 500 435.5"

save(98, "A saccular arch aneurysm in a frail man", "98", [
 Q("The question. A frail man of eighty has a six centimetre saccular aneurysm of the transverse arch. His ascending aorta is normal. The best treatment?",
   "Age 80, COPD, kidney disease, chest pain. **6 cm saccular aneurysm** limited to the transverse arch. Ascending aorta **3.4 cm**.", ask="The best treatment?"),
 A("The answer is {reveal}C. {state}A type one hybrid arch repair: debranching, then an arch endograft.",
   ["Medical management with blood pressure control and activity restrictions", "Total aortic arch replacement using deep hypothermia and circulatory arrest",
    "Type I hybrid aortic arch replacement (debranching plus arch endograft)", "Type II hybrid arch replacement (ascending replacement, debranching and arch endograft)"], 2,
   "**Type I hybrid arch repair**: debranch, then stent."),
 DIV,
 D("A sac that cannot be watched",
   "A six centimetre sac {s}on the arch will rupture: it cannot be watched. {o}Open replacement needs circulatory arrest, a heavy price at eighty. {a}But his ascending aorta is healthy.",
   d1,
   [flow("#f-ao-out", color=RED, r=7, count=4, dur=3.4), flow("#f-sac", color="#7A2B33", r=5, count=3, dur=2.4),
    cam(None, "s", view=SACV), pulse("#sacan", "s", times=2, at=1.0), show("#l-sac", "s", note="A 6 cm sac: high risk of rupture."),
    cam(cue="o"), note("Open repair needs circulatory arrest.", "o"),
    show("#l-asc", "a", note="His ascending aorta is healthy: 3.4 cm.")]),
 D("Debranch, then cover",
   "{g}A graft is sewn to the ascending aorta, without arrest, {l}and carries blood to the head vessels; their origins are tied. {e}An endograft then lines the arch {x}and shuts the sac off.",
   d2,
   [flow("#f-ao-out", color=RED, r=7, count=4, dur=3.4), flow("#f-sac", color="#7A2B33", r=5, count=3, dur=2.4, until="x"),
    cam(None, "g", view=ARCV), to("#debr", "g", opacity=1, dur=1.0, at=.5, note="A graft from the ascending aorta: no arrest."),
    flow("#f-gA", "l", color=RED, r=5, count=3, dur=2.4), flow("#f-gB", "l", color=RED, r=5, count=3, dur=2.6), show("#ties", "l", note="It feeds the head vessels; origins tied."),
    cam(cue="e"), to("#endo", "e", opacity=1, dur=1.2, at=.4, note="An endograft then lines the arch,"),
    to("#sacan", "x", opacity=.3, dur=1.2, note="and shuts the sac off.")]),
 WN("{a}Medical treatment leaves a sac that will rupture. {b}Open replacement with arrest is too much for him. {d}A type two hybrid also replaces an ascending aorta that is normal.",
    [W("a", 0, "A 6 cm sac **will rupture**."), W("b", 1, "Circulatory arrest: **too heavy** at 80."), W("d", 3, "His ascending aorta is **normal**.")]),
 R("Take home. {a}Arch aneurysm, frail patient, healthy ascending aorta: {b}debranch, then cover the arch. {answer}A type one hybrid arch repair.",
   [("a", "Arch aneurysm, frail, **healthy ascending aorta**"), ("b", "**Debranch**, then cover the arch")],
   "**Type I hybrid arch repair**"),
])
