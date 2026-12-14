from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

heart = lambda: lax("spared", la="big") + lx_mvr("mech", on=True, stuck="a") + lx_clot() + lx_names()
stuck = SVG(VB, heart())
lysis = SVG("40 20 920 950", heart() + bag("tpa", 60, 110, 130, 180, "#9CC3E6", .92, "tPA"))

save(100, "A stuck mechanical valve", "100", [
 Q("The question. Five weeks after a mechanical mitral valve replacement, a breathless woman has a low INR. One leaflet carries a small mobile mass and does not move. The best initial treatment?",
   "5 weeks after a **mechanical mitral valve**. Breathless, saturation 88%, blood pressure 98/64. **INR 1.2**. TEE: a 5 x 6 mm mobile mass on one leaflet, **that leaflet immobile**.", ask="The best initial treatment?"),
 A("The answer is {reveal}C. {state}A continuous infusion of tissue plasminogen activator.",
   ["Bolus then continuous infusion of heparin", "Catheter-directed thrombolysis with trans-septal access", "Continuous infusion of tissue plasminogen activator", "Re-operation to replace the mitral valve with a porcine prosthesis"], 2,
   "**A slow infusion of tissue plasminogen activator** (the book's answer)."),
 DIV,
 D("A leaflet stuck by clot",
   "{i}With too little warfarin, a clot has formed. {s}One leaflet is stuck, so half the opening is lost, {c}and blood dams back into the lungs.",
   stuck,
   [*lax_beat("spared"), *lx_mvr_beat(kind="mech", only=("p",)), flow("#f-lx-in", color="#D9584A", r=7, count=3, dur=1.6),
    pulse("#lx-clot", "i", times=2, note="INR 1.2: a clot has formed on the valve."),
    pulse("#lx-mvr-a", "s", times=2, note="One leaflet is stuck: half the opening is lost."),
    pulse("#lx-la, #lx-pv", "c", times=2, note="Blood dams back into the lungs.")]),
 D("Dissolve it slowly",
   "{t}A slow, low-dose infusion melts the thrombus in most patients, {m}and the leaflet moves again, {b}with less bleeding and embolism than fast regimens. {s}Surgery is for a large clot, shock, or failed lysis.",
   lysis,
   [*lax_beat("spared", until="m"), *lx_mvr_beat(kind="mech", only=("p",), until="m"),
    to("#tpaf", "t", attr=bag_set("tpa", .35), dur=3.2, note="A slow, low-dose infusion of tPA."),
    to("#lx-clot", "t", scale=.15, opacity=0, transformOrigin="50% 50%", dur=2.6, at=.5),
    to("#lx-mvr-a path", "m", attr={"d": lx_mvr_d("open", "mech")["#lx-mvr-a path"]}, dur=.5, note="The clot melts: the leaflet moves again."),
    *lax_beat("spared", cue="b"), *lx_mvr_beat("b", kind="mech"), flow("#f-lx-in", "b", color="#D9584A", r=7, count=4, dur=1.4),
    note("Less bleeding and embolism than fast regimens.", "b"), note("Surgery: a large clot, shock, or failed lysis.", "s")]),
 WN("{a}Heparin alone does not open an obstructed valve. {b}Catheter lysis across the septum is not standard. {d}A reoperation would use a mechanical valve again.",
    [W("a", 0, "Does **not open** an obstructed valve."), W("b", 1, "**Not a standard** treatment."), W("d", 3, "At 42: another **mechanical** valve.")]),
 R("Take home. {a}A stuck mechanical leaflet with a low INR is valve thrombosis. {b}Small clot, stable patient: slow lysis. {answer}A continuous infusion of tissue plasminogen activator.",
   [("a", "Stuck leaflet, low INR: **valve thrombosis**"), ("b", "Small clot, stable: **slow, low-dose lysis**")],
   "**Slow infusion of tPA**"),
])
