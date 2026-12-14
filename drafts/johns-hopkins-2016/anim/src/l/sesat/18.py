from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *
import ecgk

EY = 880; E = dict(x=110, w=780, secs=3.2, rate=75); heart = lax(lv="dilated", la="big", sysmv="tethered")
why = SVG(VB, heart + lx_names())
rx = '<g id="rx">' + pill("p1", 180, 800, "tab", "gold") + pill("p2", 270, 800, "cap", "art", "neu") + pill("p3", 360, 800, "tab", "ven") + pill("p4", 450, 800, "cap", "gold", "neu") + txt(520, 812, "medicines", anchor="start") + '</g>'
treat = SVG("0 0 1000 1090", lx_fit(heart + lx_names()) + rx + txt(114, EY - 14, "ECG", anchor="start") + ecgk.strip("lbbb", "ecg", y=EY, h=190, **E))

save(18, "Functional MR in ischaemic cardiomyopathy", "18", [
 Q("The question. A man with ischaemic cardiomyopathy and a poor ventricle was admitted in heart failure, with severe functional mitral regurgitation and one moderate in-stent restenosis. The best initial treatment?",
   "Ischaemic cardiomyopathy, **EF 35%**, recent heart failure admission. **Severe functional mitral regurgitation** (restricted posterior leaflet). Stents patent but one 70% restenosis.", ask="The best initial treatment?"),
 A("The answer is {reveal}C. {state}Optimal medical management, with consideration for cardiac resynchronisation therapy.",
   ["Chordal-sparing mitral valve replacement with coronary artery bypass grafting (CABG)", "Mitral valve repair with an undersized annuloplasty and CABG",
    "Optimal medical management with consideration for cardiac resynchronization therapy", "Percutaneous coronary intervention followed by percutaneous edge-to-edge repair"], 2,
   "**Optimal medical management**, and consider resynchronisation."),
 DIV,
 D("The ventricle is the disease",
   "{v}The leak comes from the ventricle, not the valve. {t}The stretched wall holds the posterior leaflet back, {j}so it cannot meet its partner.",
   why,
   [*lax_beat("tethered", lv="dilated", jet="mrp", note="A stretched, weak ventricle."),
    pulse("#lx-pl", "t", times=2, note="The posterior leaflet is held back."), flow("#f-lx-mrp", "j", color="#C7392B", r=8, count=4, dur=.9),
    note("The leaflets cannot meet: functional regurgitation.", "j")]),
 D("Treat the ventricle first",
   "{m}Medicines that unload and remodel the ventricle {l}let the leaflets meet again. {c}If the ECG qualifies, resynchronisation helps the walls contract together. {s}Surgery or a clip comes only if the leak persists.",
   treat,
   [show("#rx", "m"), *lax_to("m", lv="normal", la="normal", dur=1.6, note="Medicines unload and remodel the ventricle."),
    *lax_beat("closed", cue="l", note="The leaflets meet again."),
    to("#ecg", "c", attr={"d": ecgk.ecg("sinus", y=EY + .62 * 190, **E)}, dur=1.2, note="Resynchronisation, if the QRS is wide."),
    note("Surgery or a clip: only if it persists.", "s")]),
 WN("{a}Valve replacement is not the first step. {b}Nor is a ring, and one restenosis needs no bypass. {d}A clip is for a leak that persists on full treatment.",
    [W("a", 0, "Not the **first** step."), W("b", 1, "One restenosis does **not need CABG**."), W("d", 3, "Only if it **persists** on full therapy.")]),
 R("Take home. {a}Functional regurgitation: treat the ventricle first. {b}Touch the valve only if the leak persists. {answer}Optimal medical management first.",
   [("a", "Functional MR: **medicines and CRT** first"), ("b", "The valve: only if it **persists**")],
   "**Optimal medical management**, consider CRT"),
])
