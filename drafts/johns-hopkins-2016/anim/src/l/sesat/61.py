from sb import *
from atlas import *
from propk import *
import lax as L
from lax import *

GX, GY, CW, CH = 250, 190, 340, 250
cell = lambda i, j, col, ident="": f'<rect {("id=" + chr(34) + ident + chr(34)) if ident else ""} x="{GX + i * CW}" y="{GY + j * CH}" width="{CW}" height="{CH}" fill="{col}" opacity=".16"/>'
grid = (cell(0, 0, "#2E7D66") + cell(1, 0, "#A9690A") + cell(0, 1, "#A9690A") + cell(1, 1, "#D63C20", "cw")
        + f'<path d="M{GX} {GY} h{2 * CW} v{2 * CH} h-{2 * CW} Z M{GX + CW} {GY} v{2 * CH} M{GX} {GY + CH} h{2 * CW}" fill="none" stroke="#25282D" stroke-width="4"/>'
        + txt(GX + CW / 2, GY - 30, "dry", cls="big") + txt(GX + 1.5 * CW, GY - 30, "wet", cls="big") + txt(GX - 24, GY + CH / 2 + 14, "warm", cls="big", anchor="end") + txt(GX - 24, GY + 1.5 * CH + 14, "cold", cls="big", anchor="end")
        + f'<g id="mk"><circle cx="{GX + CW / 2}" cy="{GY + CH / 2}" r="34" fill="#FBF9F4" stroke="#25282D" stroke-width="9"/></g>')
d1 = SVG("0 0 1000 880", grid + txt(GX + CW, 770, "wedge pressure 32: wet", ident="t-w") + txt(GX + CW, 830, "cardiac index 1.9: cold", ident="t-c"))
L.LVS["inotrope"] = dict(L.LVS["dilated"], k=.82); OY, OH = 560, 260
d2 = SVG("150 20 1080 950", lax("open", "closed", "dilated") + bag("ino", 1030, 130, 130, 170, "#E9C46A", .9) + txt(1095, 76, "inotrope", cls="big", ident="t-in")
         + gauge("go", 975, OY, 56, OH, "#D9584A", "", .3) + txt(1003, 530, "output", cls="big") + gauge("gw", 1125, OY, 56, OH, "#5B6EBA", "", .9) + txt(1153, 530, "wedge", cls="big"))

save(61, "Cold and wet", "61", [
 Q("The question. A man with chronic heart failure is congested, with a systolic pressure of eighty-five. His cardiac index is one point nine and his wedge pressure thirty-two. The next step?",
   "Chronic heart failure, **10 kg overloaded**, systolic pressure **85 mmHg**, creatinine rising. Right heart catheter: **cardiac index 1.9**, **wedge pressure 32 mmHg**.", ask="The most appropriate next step?"),
 A("The answer is {reveal}C. {state}Start inotropic support.",
   ["Emergent durable left ventricular assist device", "Initiate hemofiltration", "Initiate inotropic support", "Perform coronary arteriography"], 2,
   "**Start inotropic support**."),
 DIV,
 D("Where is he on the map?",
   "{w}A wedge pressure of thirty-two, with rales and oedema: he is wet. {c}A cardiac index of one point nine, with a low pressure: he is cold. {x}Cold and wet: low-output failure.",
   d1,
   [to("#mk", "w", x=CW, dur=1.2), show("#t-w", "w", note="Wedge 32, rales, oedema: wet."), to("#mk", "c", y=CH, dur=1.2), show("#t-c", "c", note="Index 1.9, low pressure: cold."),
    to("#cw", "x", opacity=.5, dur=.6), pulse("#mk", "x", times=2, note="Cold and wet: low-output failure.")]),
 D("Raise the output first",
   "{i}An inotrope, such as dobutamine or milrinone, makes the ventricle contract more strongly. {o}The output rises, the kidneys are perfused again, and diuretics begin to work. {s}Once his organs recover, a durable device can be considered.",
   d2,
   [*lax_beat("closed", "open", "dilated", dur=.6, until="i"),
    show("#ino", "i"), show("#t-in", "i", note="An inotrope: a stronger contraction."), *lax_beat("closed", "open", "inotrope", "i", dur=.5),
    to("#gof", "o", attr=gset(OY, OH, .7), dur=1.6), to("#gwf", "o", attr=gset(OY, OH, .45), dur=1.6, at=.6, note="Output rises; kidneys are perfused again."),
    note("Organs recover: then consider a device.", "s")]),
 WN("{a}An emergent durable device with failing organs carries high risk. {b}Haemofiltration does not raise the output. {d}Coronary angiography does not change the immediate need.",
    [W("a", 0, "**High risk** with failing organs."), W("b", 1, "Does not raise the **output**."), W("d", 3, "Does not change the **immediate need**.")]),
 R("Take home. {a}Low index, high wedge, low pressure: cold and wet. {b}Raise the output first. {answer}Start inotropic support.",
   [("a", "Low index, high wedge: **cold and wet**"), ("b", "**Raise the output** first")],
   "**Inotropic support**"),
])
