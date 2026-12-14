from sb import *
from atlas import *
from propk import *
import clink

RED = "#D9584A"; BLU = "#5B6EBA"; GY, GH = 520, 280; AX, AY = 100, 250
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
GR = "M668 880 C790 866 836 700 832 500 C830 380 826 250 818 130"
pump = ('<g id="pump">' + tube("M596 800 L618 852", 26, "steel") + '<circle cx="632" cy="888" r="40" fill="#D9DDE2" stroke="#4E545B" stroke-width="6"/>'
        '<g id="rotor"><path d="M632 888 L632 858 M632 888 L658 903 M632 888 L606 903" stroke="#4E545B" stroke-width="7" stroke-linecap="round" fill="none"/></g>'
        '<circle cx="632" cy="888" r="8" fill="#4E545B"/></g>')
def pic(state, cvp, pf, r):
    return SVG("0 90 970 860", clink.heart4(state) + tube(GR, 30, "graft", "ogr") + pump + '<g id="artl">' + arteriole(AX, AY, 62, r) + '</g>'
               + txt(AX, 376, "lung") + txt(AX, 412, "arteriole") + txt(AX, 132, "milrinone", "big", ident="t-mil")
               + gauge("cvp", 73, GY, 54, GH, BLU, "", cvp) + txt(100, GY + GH + 52, "CVP", "big") + gauge("pf", 880, GY, 54, GH, RED, "", pf) + txt(907, GY + GH + 52, "flow", "big")
               + lab("l-ao", 852, 150, ["to the", "aorta"]) + fp("f-tv", "M331 334 C350 420 380 470 406 597")
               + fp("f-mv", "M537 287 C545 380 552 430 600 580 C600 680 596 760 596 800 L618 852 L632 888") + fp("f-gr", GR))
d1, d2 = pic("normal", .35, .7, 10), pic("septL", .85, .25, 10)
SPIN = dict(rotation=360, svgOrigin="632 888", repeat=90, dur=.7, ease="none")

save(112, "Low output on a new assist device", "112", [
 Q("The question. After a left ventricular assist device, a man with pulmonary hypertension has low output and a high venous pressure, despite epinephrine and an optimised pump speed. Which agent is added?",
   "New durable LVAD; **pulmonary hypertension**. Pump speed optimised, MAP 90 on epinephrine. **Low output**, **high central venous pressure**.", ask="The best agent to add?"),
 A("The answer is {reveal}B. {state}Milrinone is added.",
   ["Dopamine", "Milrinone", "Norepinephrine", "Phenylephrine"], 1,
   "**Milrinone** is added."),
 DIV,
 D("The pump depends on the right ventricle",
   "{p}The device empties the left ventricle, {r}but it can only pump what the right ventricle sends through the lungs. {h}Here pulmonary hypertension loads the right ventricle: {s}it dilates, the septum bows to the left, {c}venous pressure rises, and the pump runs short of blood.",
   d1,
   [to("#rotor", **SPIN), flow("#f-mv", color=RED, r=6, count=3, dur=2.2, until="s"), flow("#f-gr", color=RED, r=6, count=3, dur=2.2, until="s"), flow("#f-tv", color=BLU, r=6, count=2, dur=2.0),
    pulse("#pump", "p", times=2, note="The device empties the left ventricle,"),
    pulse("#rv", "r", times=2, note="but pumps only what the right side sends."),
    pulse("#artl", "h", times=2, note="Pulmonary hypertension loads it:"),
    *[to(sel, "s", attr={"d": d}, dur=1.6) for sel, d in clink.h4_to("septL").items()], note("it dilates; the septum bows to the left.", "s"),
    flow("#f-mv", "s", color=RED, r=6, count=1, dur=3.4, at=.2), flow("#f-gr", "s", color=RED, r=6, count=1, dur=3.4, at=.2),
    to("#cvpf", "c", attr=gset(GY, GH, .85), dur=1.4), to("#pff", "c", attr=gset(GY, GH, .25), dur=1.4, note="Venous pressure up, pump flow down.")],
   hidden=["#t-mil"]),
 D("Milrinone helps twice",
   "{m}Milrinone strengthens the right ventricle, {d}and it dilates the pulmonary vessels, lowering the load against it. {f}More blood crosses the lungs, the left side fills, and output rises.",
   d2,
   [to("#rotor", **SPIN), flow("#f-tv", color=BLU, r=6, count=2, dur=2.0), flow("#f-mv", color=RED, r=6, count=1, dur=3.4, until="f"), flow("#f-gr", color=RED, r=6, count=1, dur=3.4, until="f"),
    show("#t-mil", "m"), *[to(sel, "m", attr={"d": d}, dur=2.0, at=.6) for sel, d in clink.h4_to("normal").items()], note("Milrinone: a stronger right ventricle,", "m"),
    to("#lumen", "d", attr={"d": ring(AX, AY, 28)}, dur=1.4), to("#endo", "d", attr={"d": ring(AX, AY, 40)}, dur=1.4, note="and wider lung vessels: less load."),
    flow("#f-mv", "f", color=RED, r=6, count=3, dur=2.2, at=.2), flow("#f-gr", "f", color=RED, r=6, count=3, dur=2.2, at=.2),
    to("#cvpf", "f", attr=gset(GY, GH, .4), dur=1.4), to("#pff", "f", attr=gset(GY, GH, .7), dur=1.4, note="The left side fills, and output rises.")]),
 WN("{c}Norepinephrine {d}and phenylephrine raise a pressure that is already adequate, and add afterload. {a}Dopamine adds little to epinephrine, and brings arrhythmias.",
    [W("c", 2, "Pressure is **already adequate**."), W("d", 3, "Only adds **afterload**."), W("a", 0, "Adds little; brings **arrhythmias**.")]),
 R("Take home. {a}Low output and high venous pressure on a new device: right ventricular failure. {b}Strengthen it and unload it. {answer}Milrinone.",
   [("a", "Low output, high CVP: **right ventricular failure**"), ("b", "Strengthen it, **unload it**")],
   "**Milrinone**"),
])
