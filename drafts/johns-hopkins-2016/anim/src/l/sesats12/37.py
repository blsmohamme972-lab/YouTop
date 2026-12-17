from sb import *
from atlas import *
from cabgk import *
from propk import *

SCAR = f'<g id="scar">{soft(piece(COR["lad"], .84, 1), 110, "#DAD3C2", .9)}</g>'
def H(g):
    return SVG("0 0 1000 950", heart_front() + ischemia("lad", .2) + ischemia("cx", .35, w=100) + ischemia("rca", .35, w=100) + SCAR
               + stenosis("lad", .12, "occluded") + stenosis("rca", .3, "tight") + stenosis("cx", .3, "tight") + flowp("f-coll", "M400 800 C500 868 620 900 700 880 C716 840 712 760 704 690")
               + (graft("lima") + graft("ao-om") + graft("ao-rca") if g else "") + lab("l-s", 846, 800, ["apex:", "scar"], (716, 872)))

save(37, "Viable muscle, small scar", "37", [
 Q("The question. A man is in cardiogenic shock after an anterior infarction. His left anterior descending is occluded but fills by collaterals; the right and circumflex are tightly narrowed. Only the apex is dead. The best management?",
   "Cardiogenic shock after an anterior MI, on a balloon pump. **LAD occluded**, its distal part filled by collaterals; tight RCA and circumflex. PET: **only the apex is nonviable**.", ask="The best management?"),
 A("The answer is {reveal}D. {state}Coronary artery bypass grafting, alone.",
   ["CABG and surgical ventricular reconstruction", "Heart failure medical management", "Percutaneous catheter intervention", "Coronary artery bypass grafting (CABG)"], 3,
   "**Coronary artery bypass grafting**, alone."),
 DIV,
 D("Mostly alive",
   "{o}The left anterior descending is blocked, {c}yet collaterals keep its far end open: a good target. {v}Most of the threatened muscle is alive and starved. {s}Only the apex is scar.",
   H(0),
   [to("#laa", opacity=.25, dur=.01), pulse("#st-lad", "o", times=2, note="The LAD is blocked at its start."),
    flow("#f-coll", "c", color="#D9584A", r=6, count=5, dur=2.2, note="Collaterals keep the distal LAD open."),
    show("#isc-lad, #isc-cx, #isc-rca", "v", stagger=.25, dur=.8, note="Alive but starved: it will recover."),
    show("#scar, #l-s", "s", note="Only the apex is scar.")]),
 D("Graft it; leave the scar",
   "{g}Bypass grafts bring blood to all three territories, {r}and the living muscle recovers. {n}Ventricular reconstruction is for a large scar in a dilated ventricle; {t}in the STICH trial, adding it to grafting gave no benefit.",
   H(1),
   [to("#laa", opacity=.25, dur=.01), *sew("lima", "g"), *sew("ao-om", at=.8), *sew("ao-rca", at=.8),
    hide("#isc-lad, #isc-cx, #isc-rca", "r", dur=1.3, note="The living muscle recovers."),
    pulse("#scar", "n", times=2, note="A small scar: leave it."), note("STICH: adding reconstruction gave no benefit.", "t")]),
 WN("{a}Reconstruction adds nothing for a small apical scar. {b}Medicines leave the ischaemia untreated. {c}A catheter deals less completely with a chronic occlusion.",
    [W("a", 0, "**No benefit** for a small apical scar."), W("b", 1, "Leaves the **ischaemia** untreated."), W("c", 2, "Less **complete** than grafting here.")]),
 R("Take home. {a}Living, starved muscle recovers when it is revascularised. {b}A small scar needs no reconstruction. {answer}Bypass grafting alone.",
   [("a", "Viable, ischaemic muscle: **revascularise**"), ("b", "Small apical scar: **no reconstruction**")],
   "**CABG** alone"),
])
