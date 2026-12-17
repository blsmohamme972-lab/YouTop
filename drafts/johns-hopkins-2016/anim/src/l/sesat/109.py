from sb import *
from atlas import *
from propk import *
import cpbk

BLUE = "#5B6EBA"; RED = "#D9584A"; RY, RH = 640, 240
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
cann = lambda d, w=18: (f'<path d="{d}" fill="none" stroke="#5F6670" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
                        f'<path d="{d}" fill="none" stroke="#F4F1EA" stroke-width="{w - 7}" stroke-linecap="round" stroke-linejoin="round"/>')
hole = lambda x, y: f'<ellipse cx="{x}" cy="{y}" rx="6" ry="3.5" fill="#3B3F46"/>'
CI = "M200 560 C320 560 420 524 484 522 C536 520 542 590 542 650 C542 668 542 684 542 700"
def pic(level, flowf, mapf):
    o = tube("M540 130 L540 334", 46, "ven", "svc") + cut(540, 130, 46, 90, "ven") + tube("M540 610 L540 900", 50, "ven", "ivc") + cut(540, 900, 50, 90, "ven")
    o += vol(cpbk.BC["la"], "atr", "la", sw=3.5) + vol(cpbk.BC["ra"], "ven", "ra", sw=3.5)
    o += '<g id="line">' + cann("M200 560 L160 560 L160 644", 20) + '</g><g id="can">' + cann(CI) + hole(505, 527) + hole(521, 540) + hole(535, 572) + hole(542, 662) + hole(542, 690) + '</g>'
    o += '<g id="res">' + gauge("res", 40, RY, 140, RH, BLUE, "", level) + '</g>' + txt(110, RY + RH + 52, "reservoir", "big")
    o += '<g id="bag">' + gauge("bag", 30, 290, 110, 190, "#9CC3E8", "", .9) + '<path d="M85 480 L85 644" fill="none" stroke="#8F8A80" stroke-width="7" stroke-linecap="round"/>' + txt(95, 266, "volume", "big") + '</g>'
    o += gauge("pf", 680, RY, 54, RH, RED, "", flowf) + txt(707, RY + RH + 52, "flow", "big") + gauge("ap", 850, RY, 54, RH, RED, "", mapf) + txt(877, RY + RH + 52, "pressure", "big")
    o += lab("l-ra", 640, 226, ["collapsed", "right atrium"], (578, 420), size="big")
    o += fp("f-iv", "M540 900 L542 720 C542 690 542 668 542 650 C542 590 536 520 484 522 C420 524 320 560 200 560 L160 560 L160 660")
    o += fp("f-sv", "M540 130 L541 330 C542 420 528 500 484 522 C420 524 320 560 200 560 L160 560 L160 660") + fp("f-add", "M85 480 L85 664")
    return SVG("0 100 960 860", o)
d1, d2 = pic(.1, .45, .4), pic(.1, .22, .25)
COL = dict(scaleX=.5, svgOrigin="564 470", dur=.01)

save(109, "Low venous return on bypass", "109", [
 Q("The question. Just after going on bypass, the reservoir level is low and flow cannot exceed one point five litres. Arterial line pressure is normal, and the right atrium is collapsed. The next step?",
   "Start of bypass: **low reservoir volume**, flow stuck at 1.5 L/min/m², radial mean 42 mmHg. Arterial line pressure normal. Two-stage venous cannula; **right atrium collapsed**.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Add volume to the venous reservoir.",
   ["Add volume to the venous reservoir", "Initiate pressors", "Obtain epiaortic ultrasound", "Place a second venous cannula"], 0,
   "**Add volume** to the venous reservoir."),
 DIV,
 D("Nothing left to drain",
   "{r}The reservoir is nearly empty, {f}so the pump cannot give more flow. {a}Yet the right atrium is collapsed: the cannula is draining it completely. {v}The venous blood is simply not there: patient and circuit are short of volume.",
   d1,
   [to("#ra", **COL), flow("#f-iv", color=BLUE, r=5, count=1, dur=3.6),
    pulse("#res", "r", times=2, note="The reservoir is nearly empty,"),
    to("#pff", "f", attr=gset(RY, RH, .22), dur=1.0), to("#apf", "f", attr=gset(RY, RH, .25), dur=1.0, note="so the pump cannot give more flow."),
    show("#l-ra", "a", note="The atrium is collapsed: fully drained."),
    note("Patient and circuit are short of volume.", "v")],
   hidden=["#bag"]),
 D("Fill the circuit",
   "{b}So volume is added to the reservoir. {l}Its level rises, {p}the pump flow can go up, {m}and the arterial pressure follows.",
   d2,
   [to("#ra", **COL), flow("#f-iv", color=BLUE, r=5, count=1, dur=3.6, until="l"),
    show("#bag", "b"), to("#bagf", "b", attr=gset(290, 190, .15), dur=3.4, at=.4), flow("#f-add", "b", color="#6FA3DA", r=5, count=3, dur=1.0, until="p", note="Volume is added to the reservoir."),
    to("#resf", "l", attr=gset(RY, RH, .66), dur=2.2), flow("#f-iv", "l", color=BLUE, r=5, count=3, dur=2.4), flow("#f-sv", "l", color=BLUE, r=5, count=3, dur=2.4, note="Its level rises,"),
    to("#pff", "p", attr=gset(RY, RH, .72), dur=1.4, note="the pump flow can go up,"),
    to("#apf", "m", attr=gset(RY, RH, .64), dur=1.4, note="and the arterial pressure follows.")],
   hidden=["#l-ra"]),
 WN("{d}A second cannula cannot drain an atrium that is already empty. {b}Pressors do not create flow. {c}An epiaortic scan looks for an arterial problem, and the line pressure is normal.",
    [W("d", 3, "The atrium is **already empty**."), W("b", 1, "Pressors do **not create flow**."), W("c", 2, "The arterial line pressure is **normal**.")]),
 R("Take home. {a}Empty reservoir with a collapsed atrium: {b}not a drainage problem, a volume problem. {answer}Add volume to the reservoir.",
   [("a", "Empty reservoir, **collapsed atrium**"), ("b", "Not drainage: **volume**")],
   "**Add volume to the venous reservoir**"),
])
