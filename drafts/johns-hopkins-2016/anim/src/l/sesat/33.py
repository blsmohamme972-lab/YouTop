from sb import *
from atlas import *
from propk import *
from cpbk import *

curve = SVG(VB_OC, o2curve() + txt(510, 742, "oxygen tension (mmHg)") + txt(150, 112, "saturation", anchor="start")
            + txt(780, 252, "37 °C", cls="big", ident="t-w") + txt(430, 132, "cold", cls="big", ident="t-c")
            + lab("l-r", 436, 320, ["given up", "to the tissue"], (370, 268)) + lab("l-n", 436, 250, "almost none", (372, 169)))
dot = lambda x, y, r=8, f="#BFE0FF": f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="#2D6CB0" stroke-width="3"/>'
more = '<g id="dis2" opacity="0">' + "".join(dot(x, y) for x, y in ((230, 226), (450, 400), (690, 224), (880, 300), (560, 232), (120, 300), (330, 300), (780, 396))) + '</g>'
legend = ('<g id="lg-h">' + dot(104, 78, 10, "#FFFFFF") + txt(128, 90, "on haemoglobin: held", anchor="start") + '</g>'
          + '<g id="lg-d">' + dot(586, 78) + txt(608, 90, "dissolved: free", anchor="start") + '</g>')
cap = SVG(VB_CAP, capillary() + more + legend)

save(33, "Cold blood cardioplegia: dissolved oxygen", "33", [
 Q("The question. During aerobic arrest with cold blood cardioplegia, what most determines the delivery of oxygen to the heart muscle?",
   "**Blood cardioplegia**, aerobic arrest, a **cold** heart.", ask="Oxygen delivery is most determined by:"),
 A("The answer is {reveal}B. {state}The dissolved oxygen content of the blood cardioplegia.",
   ["A rightward shift in the oxygen dissociation curve", "The dissolved oxygen content in blood cardioplegia", "The hematocrit of the blood cardioplegia", "The pressure of blood cardioplegia delivery"], 1,
   "**The dissolved oxygen** in the cardioplegia."),
 DIV,
 D("Cold haemoglobin holds on",
   "{w}At body temperature, haemoglobin gives up much of its oxygen at the tension of the tissue. {c}Cold shifts the curve to the left: {h}haemoglobin now holds its oxygen tightly, and releases almost none.",
   curve,
   [pulse("#oc-rel", "w", times=2, note="At 37 °C haemoglobin gives up oxygen."), show("#l-r", "w"),
    hide("#l-r", "c"), hide("#t-w", "c"), to("#oc-curve", "c", attr={"d": oc_d(9)}, dur=2.0, note="Cold shifts the curve to the left."),
    to("#oc-dot", "c", attr={"cy": round(oc_pt(30, 9)[1])}, dur=2.0), to("#oc-rel", "c", attr={"d": oc_rel(9)}, dur=2.0), show("#t-c", "c", at=1.6),
    show("#l-n", "h"), pulse("#oc-dot", "h", times=2, note="Haemoglobin now holds its oxygen.")]),
 D("What is dissolved goes in",
   "{d}But oxygen also travels dissolved in the fluid. {s}Cold makes it more soluble, and a high oxygen tension loads more. {m}Free of haemoglobin, it diffuses straight into the arrested muscle.",
   cap,
   [to("#cap-cells", x=220, dur=4.0, ease="none", repeat=2),
    show("#lg-h", "d"), show("#lg-d", "d", at=.4), pulse("#cap-dis", "d", at=.6, times=2, note="Oxygen also travels dissolved in the fluid."),
    to("#dis2", "s", opacity=1, dur=1.2, note="Cold and a high oxygen tension: more of it."),
    flow("#f-cap-1", "m", color="#7FB6F0", r=8, count=3, dur=2.2, note="It diffuses straight into the muscle."), flow("#f-cap-2", "m", at=.3, color="#7FB6F0", r=8, count=3, dur=2.4),
    flow("#f-cap-3", "m", at=.6, color="#7FB6F0", r=8, count=3, dur=2.1), flow("#f-cap-4", "m", at=.2, color="#7FB6F0", r=8, count=3, dur=2.5)]),
 WN("{a}A rightward shift would help, but cold shifts the curve to the left. {c}The haematocrit {d}and the delivery pressure matter less than the dissolved fraction.",
    [W("a", 0, "Cold shifts it to the **left**."), W("c", 2, "Matters **less**."), W("d", 3, "Matters **less**.")]),
 R("Take home. {a}In the cold, haemoglobin keeps its oxygen. {b}The arrested heart lives on what is dissolved. {answer}The dissolved oxygen content.",
   [("a", "Cold: the curve shifts **left**, haemoglobin holds on"), ("b", "Dissolved oxygen **diffuses** into the muscle")],
   "**Dissolved oxygen content**"),
])
