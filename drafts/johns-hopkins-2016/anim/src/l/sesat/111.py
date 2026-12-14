from sb import *
from atlas import *
from propk import *
import parts

RED = "#D9584A"; BLU = "#5B6EBA"; GY, GH = 150, 400
F = lambda T: (T - 10) / 30
ty = lambda T: GY + 6 + (GH - 12) * (1 - F(T))
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
def thermo(g, i, x, T, col, side):
    o = f'<g id="{g}">' + gauge(i, x, GY, 60, GH, col, "", F(T)) + f'<path d="M{x + 30} {GY + GH} L{x + 30} 643" stroke="#8F8A80" stroke-width="8"/>'
    for t in (18, 28, 37):
        if side == "r": o += f'<path d="M{x + 64} {ty(t):.0f} L{x + 80} {ty(t):.0f}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x + 90, ty(t) + 12, f"{t}°", anchor="start")
        else: o += f'<path d="M{x - 4} {ty(t):.0f} L{x - 20} {ty(t):.0f}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(x - 30, ty(t) + 12, f"{t}°", anchor="end")
    return o + '</g>'
yv, ya = ty(18), ty(28)
gap = (f'<g id="gap"><path d="M214 {yv:.0f} L470 {yv:.0f} M420 {ya:.0f} L746 {ya:.0f}" fill="none" stroke="{GREY}" stroke-width="4" stroke-dasharray="10 9"/>'
       f'<path d="M444 {ya + 8:.0f} L444 {yv - 8:.0f} M432 {ya + 22:.0f} L444 {ya + 8:.0f} L456 {ya + 22:.0f} M432 {yv - 22:.0f} L444 {yv - 8:.0f} L456 {yv - 22:.0f}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>'
       + txt(468, (yv + ya) / 2 + 15, "10° at most", "big", anchor="start") + '</g>')
box = (f'<rect x="390" y="600" width="180" height="120" rx="16" fill="{PAPER}" stroke="{LINE}" stroke-width="4"/>'
       f'<path d="M410 692 L430 628 L450 692 L470 628 L490 692 L510 628 L530 692 L550 628" fill="none" stroke="{BAD}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
d1 = SVG("0 60 960 740", tube("M40 660 L390 660", 34, "ven") + tube("M570 660 L920 660", 34, "art") + box + thermo("thV", "gv", 150, 18, BLU, "l") + thermo("thA", "ga", 750, 28, RED, "r")
         + txt(180, 118, "venous return", "big") + txt(180, 728, "from the body") + txt(770, 118, "arterial inflow", "big") + txt(780, 728, "to the body") + txt(480, 772, "heat exchanger")
         + gap + fp("f-v", "M40 660 L390 660") + fp("f-a", "M570 660 L920 660"))
GYo, GHo = 90, 300
tyo = lambda T: GYo + 6 + (GHo - 12) * (1 - F(T))
tick = lambda T: f'<path d="M326 {tyo(T):.0f} L310 {tyo(T):.0f}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(300, tyo(T) + 12, f"{T}°", anchor="end")
ART = "M330 520 L560 520 C660 520 700 480 700 420 L700 372"
GYR = "".join(f'<path d="{d}" fill="none" stroke="#B5645A" stroke-width="7" stroke-linecap="round" opacity=".6"/>' for d in (
    "M320 330 C360 290 400 330 440 290 C470 260 520 300 560 260", "M300 420 C350 390 380 440 430 400 C480 360 520 420 580 370 C620 340 680 380 720 340", "M380 500 C420 470 470 520 520 480 C570 440 620 500 680 450"))
brain = '<g transform="translate(344 -76) scale(.7)">' + vol(parts.BRAIN, "atr", "brn", lx=.35, ly=.25) + GYR + f'<path id="hot" d="{parts.BRAIN}" fill="#E8472A" opacity="0"/></g>'
box2 = (f'<rect x="170" y="460" width="160" height="120" rx="16" fill="{PAPER}" stroke="{LINE}" stroke-width="4"/>'
        f'<path d="M190 552 L208 488 L226 552 L244 488 L262 552 L280 488 L298 552 L312 500" fill="none" stroke="{BAD}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
outlet = ('<g id="thO">' + gauge("go", 330, GYo, 60, GHo, RED, "", F(33)) + f'<path d="M360 {GYo + GHo} L360 490" stroke="#8F8A80" stroke-width="8"/>' + tick(18) + tick(28) + '</g>'
          + f'<g id="lim"><path d="M402 {tyo(37):.0f} L310 {tyo(37):.0f}" stroke="{BAD}" stroke-width="6" stroke-linecap="round"/>' + txt(300, tyo(37) + 12, "37° limit", anchor="end", style=f"fill:{BAD}") + '</g>'
          + txt(360, 62, "arterial outlet"))
bub = lambda x, y, r: f'<circle cx="{x}" cy="{y}" r="{r}" fill="#FFFFFF" stroke="#3B4A6B" stroke-width="2.5"/>'
d2 = SVG("0 20 960 630", tube("M40 520 L170 520", 60, "ven", "vn") + tube(ART, 60, "art", "ves") + box2 + brain + outlet
         + '<g id="bub">' + bub(438, 512, 9) + bub(458, 531, 8) + bub(476, 509, 10) + bub(488, 529, 8) + bub(452, 521, 7) + bub(470, 535, 7) + '</g>'
         + txt(40, 628, "venous blood: 18°", anchor="start") + txt(480, 628, "arterial inflow", anchor="start")
         + fp("f-vn", "M40 520 L170 520") + fp("f-ves", ART + " L700 330"))

save(111, "Rewarming on bypass", "111", [
 Q("The question. After circulatory arrest at eighteen degrees, rewarming begins. The arterial inflow should be no more than ten degrees warmer than which temperature?",
   "Arch aneurysm, cooled to 18 °C for circulatory arrest. Rewarming begins. The arterial inflow is kept **no more than 10 °C above** the...", ask="10 °C above which temperature?"),
 A("The answer is {reveal}D. {state}The venous return temperature.",
   ["Bladder temperature", "Nasopharyngeal temperature", "Pulmonary artery catheter temperature", "Venous return temperature"], 3,
   "The **venous return** temperature."),
 DIV,
 D("Ten degrees, no more",
   "{v}The venous return carries the temperature of blood coming back from the body. {a}The heat exchanger warms it into arterial inflow. {g}The gap between the two is kept at ten degrees or less, {c}so both climb together, step by step.",
   d1,
   [flow("#f-v", color=BLU, r=6, count=3, dur=2.2), flow("#f-a", color=RED, r=6, count=3, dur=2.2),
    pulse("#thV", "v", times=2, note="Venous return: the body's own temperature."),
    pulse("#thA", "a", times=2, note="The heat exchanger warms the inflow."),
    show("#gap", "g", note="The gap is kept at 10 °C or less,"),
    to("#gvf", "c", attr=gset(GY, GH, F(23)), dur=1.6), to("#gaf", "c", attr=gset(GY, GH, F(33)), dur=1.6), to("#gap", "c", y=round(ty(23) - ty(18)), dur=1.6),
    to("#gvf", "c", attr=gset(GY, GH, F(27)), dur=1.6, at=2.2), to("#gaf", "c", attr=gset(GY, GH, F(37)), dur=1.6, at=2.2),
    to("#gap", "c", y=round(ty(27) - ty(18)), dur=1.6, at=2.2, note="so both climb together, step by step.")]),
 D("What a steep gradient does",
   "{w}Cold blood carries more dissolved gas than warm blood. {b}Warm it too fast, with too wide a gap, and the gas comes out as bubbles, {e}which travel to the brain. {h}Hot inflow also overheats the brain: {m}the arterial outlet stays under thirty-seven degrees.",
   d2,
   [flow("#f-vn", color=BLU, r=6, count=2, dur=1.6), flow("#f-ves", color=RED, r=6, count=4, dur=3.0),
    pulse("#vn", "w", times=2, note="Cold blood carries more dissolved gas."),
    show("#bub", "b", note="Warmed too fast: the gas comes out,"),
    to("#bub", "e", x=130, y=0, dur=.5, ease="none", note="and the bubbles travel to the brain."), to("#bub", "e", x=205, y=-28, dur=.45, ease="none", at=.5),
    to("#bub", "e", x=238, y=-100, dur=.45, ease="none", at=.95), to("#bub", "e", x=238, y=-220, dur=.6, ease="none", at=1.4),
    to("#gof", "h", attr=gset(GYo, GHo, F(39.5)), dur=1.0), to("#hot", "h", opacity=.5, dur=1.2, note="And hot inflow overheats the brain."),
    show("#lim", "m"), to("#gof", "m", attr=gset(GYo, GHo, F(36.5)), dur=1.0, at=.3), to("#hot", "m", opacity=0, dur=1.2, at=.5, note="Arterial outlet: never above 37 °C.")]),
 WN("{a}Bladder, {b}nasopharyngeal {c}and pulmonary artery temperatures follow the core: they tell you when to stop rewarming, not how steep the gradient may be.",
    [W("a", 0, "Follows the **core**, slowly."), W("b", 1, "Tells when to **stop** rewarming."), W("c", 2, "A **core** temperature too.")]),
 R("Take home. {a}Rewarm slowly: {b}inflow no more than ten degrees above the venous return. {answer}The venous return temperature.",
   [("a", "Rewarm **slowly**"), ("b", "Inflow at most **10 °C above** venous return")],
   "**Venous return temperature**"),
])
