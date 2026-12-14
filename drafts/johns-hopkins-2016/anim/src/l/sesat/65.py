from sb import *
from atlas import *
from propk import *

BLD, KC, CLR = "#D9584A", "#7A4E9E", "#6F8FD6"; KY, KH = 300, 300
IN, OUT, EFF, REP = "M70 150 C240 150 470 120 470 250", "M470 650 C470 790 250 800 70 800", "M532 560 C620 560 690 590 716 646", "M213 554 C222 650 262 730 316 772"
filt = ('<rect x="408" y="250" width="124" height="400" rx="26" fill="#F4F1EA" stroke="#25282D" stroke-width="4"/>'
        + "".join(f'<path d="M{x} 272 L{x} 628" stroke="#D9584A" stroke-width="7" opacity=".75"/>' for x in (432, 452, 472, 492, 512))
        + '<rect x="400" y="236" width="140" height="34" rx="10" fill="#4E545B"/><rect x="400" y="630" width="140" height="34" rx="10" fill="#4E545B"/>')
def rig(waste, rep):
    o = tube(IN, 22, "art") + tube(OUT, 22, "art") + f'<path d="{EFF}" fill="none" stroke="#B08A2E" stroke-width="12" stroke-linecap="round"/><path d="{EFF}" fill="none" stroke="#F2D97E" stroke-width="7" stroke-linecap="round"/>'
    o += f'<path d="{REP}" fill="none" stroke="#8F8A80" stroke-width="7" stroke-linecap="round"/>' + filt + bag("wb", 650, 660, 140, 190, "#E9C46A", waste) + bag("rb", 130, 290, 130, 180, "#9DB7E8", rep)
    o += f'<path id="f-bl" d="{IN} L470 650 {OUT[OUT.index('C'):]}" fill="none" stroke="none"/><path id="f-eff" d="{EFF}" fill="none" stroke="none"/><path id="f-rep" d="{REP}" fill="none" stroke="none"/>'
    o += txt(70, 110, "from the pump", anchor="start") + txt(70, 860, "back to the patient", anchor="start") + lab("l-f", 590, 330, "filter", (534, 330))
    o += txt(720, 904, "water and potassium out", ident="t-out") + txt(40, 244, "potassium-free fluid", anchor="start", ident="t-rep") + txt(740, 110, "out = in: balance zero", ident="t-z")
    return o + gauge("kg", 880, KY, 60, KH, KC, "", .85) + txt(910, 232, "potassium") + txt(910, 650, "5.6", cls="big", ident="kval")
d1 = SVG("0 0 1000 940", rig(.12, .92)); d2 = SVG("0 0 1000 940", rig(.7, .92))

save(65, "High potassium on bypass", "65", [
 Q("The question. A man with chronic kidney disease and a potassium of five point six is having coronary bypass on the pump. The best way to manage his electrolytes during the operation?",
   "On-pump CABG. **Chronic kidney disease**, creatinine 3.2, **potassium 5.6 mmol/L** before surgery.", ask="The best intra-operative strategy for his electrolytes?"),
 A("The answer is {reveal}D. {state}Zero-balanced ultrafiltration.",
   ["Continuous venous-venous hemofiltration", "Histidine-tryptophan-ketogluterate cardioplegia", "Intravenous glucose and insulin", "Zero-balanced ultrafiltration"], 3,
   "**Zero-balanced ultrafiltration** on the bypass circuit."),
 DIV,
 D("A filter on the circuit",
   "{k}His kidneys cannot clear potassium, and cardioplegia will add more. {f}A filter on the bypass circuit squeezes plasma water out of the blood, and potassium leaves with it.",
   d1,
   [flow("#f-bl", color=BLD, r=7, count=6, dur=4.0), pulse("#kval", "k", times=2, note="Kidneys cannot clear it: potassium 5.6."),
    flow("#f-eff", "f", color=KC, r=5, count=4, dur=1.6), to("#wbf", "f", attr=bag_set("wb", .7), dur=5.0), show("#t-out", "f", note="The filter removes water and potassium.")],
   hidden=["#t-rep", "#t-z"]),
 D("Give the volume back",
   "{r}An equal volume of potassium-free solution is given back, {z}so the fluid balance stays at zero while the potassium falls. {d}The blood is cleaned, and the patient is not dried out.",
   d2,
   [flow("#f-bl", color=BLD, r=7, count=6, dur=4.0), flow("#f-eff", color=KC, r=5, count=4, dur=1.6),
    show("#t-rep", "r"), flow("#f-rep", "r", color=CLR, r=5, count=4, dur=1.6), to("#rbf", "r", attr=bag_set("rb", .35), dur=5.0, note="The same volume back, without potassium."),
    show("#t-z", "z"), to("#kgf", "z", attr=gset(KY, KH, .5), dur=2.4), hide("#kval", "z", at=.6, note="Balance zero, and the potassium falls."),
    note("Cleaned, not dried out.", "d")]),
 WN("{a}Continuous haemofiltration is an intensive care therapy, not for the operating room. {b}That cardioplegia adds volume and removes no potassium. {c}Glucose and insulin only shift potassium into the cells for a while.",
    [W("a", 0, "An **intensive care** therapy."), W("b", 1, "Adds volume, removes **no potassium**."), W("c", 2, "Only a **short-lived shift** into cells.")]),
 R("Take home. {a}High potassium on bypass with failing kidneys: {b}filter it out and replace the volume. {answer}Zero-balanced ultrafiltration.",
   [("a", "High potassium, **failing kidneys**, on bypass"), ("b", "**Filter out**, replace the volume")],
   "**Zero-balanced ultrafiltration**"),
])
