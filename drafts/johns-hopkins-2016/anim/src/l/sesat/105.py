from sb import *
from atlas import *
from propk import *
from lax import *

heart = lambda: lax("spared", la="big") + lx_mvr(on=True, state="stiff") + lx_bioclot() + lx_names()
stiff = SVG(VB, heart())
treat = SVG("40 20 920 950", heart() + bag("hep", 56, 60, 160, 190, "#9CC3E6", .92, "heparin") + pill("wf", 120, 372, "tab", "art")
            + txt(56, 446, "warfarin,", anchor="start", ident="wf-1") + txt(56, 486, "for life", anchor="start", ident="wf-2"))

save(105, "Thrombosis of a tissue valve", "105", [
 Q("The question. Fourteen months after a tissue mitral valve replacement, a man is in heart failure. His warfarin was stopped at three months. The gradients across the valve are high. The best initial treatment?",
   "Porcine mitral valve **14 months ago**; warfarin for **3 months** only. Now heart failure. Prosthesis gradients: **peak 26, mean 18 mmHg**.", ask="The most appropriate initial treatment?"),
 A("The answer is {reveal}B. {state}Intravenous heparin, then life-long warfarin.",
   ["Intravenous (IV) heparin and a life-long dual antiplatelet therapy", "IV heparin and life-long warfarin", "Redo mitral valve replacement", "Systemic thrombolysis in absence of contraindications"], 1,
   "**Intravenous heparin**, then **life-long warfarin**."),
 DIV,
 D("Thrombus on the cusps",
   "{t}Without warfarin, thrombus has formed on the cusps of the tissue valve. {s}They stiffen and barely open, {g}so the gradient rises and the lungs congest.",
   stiff,
   [*lax_beat("spared"), *lx_mvr_beat(), flow("#f-lx-in", color="#D9584A", r=7, count=2, dur=2.0),
    pulse("#lx-bclot", "t", times=2, note="No warfarin since month 3: thrombus forms."),
    pulse("#lx-mvr-a, #lx-mvr-p", "s", times=2, note="The cusps stiffen and barely open."),
    pulse("#lx-la, #lx-pv", "g", times=2, note="Mean gradient 18 mmHg: the lungs congest.")]),
 D("Anticoagulate, and keep it",
   "{h}He is stable, so the first step is heparin. {m}Most such thrombi dissolve, {o}the cusps move again, and the gradient falls. {w}Then warfarin, for life.",
   treat,
   [*lax_beat("spared", until="o"), *lx_mvr_beat(until="m"),
    to("#hepf", "h", attr=bag_set("hep", .4), dur=3.0, note="Stable: intravenous heparin first."),
    to("#lx-bclot", "m", scale=.15, opacity=0, transformOrigin="50% 50%", dur=1.6, note="Most such thrombi dissolve."),
    *[to(s, "m", attr={"d": d}, dur=.5, at=1.1) for s, d in lx_mvr_d("open").items()],
    *lax_beat("spared", cue="o"), *lx_mvr_beat("o"), flow("#f-lx-in", "o", color="#D9584A", r=7, count=4, dur=1.4), note("The cusps move again: the gradient falls.", "o"),
    show("#wf", "w"), show("#wf-1", "w", at=.2), show("#wf-2", "w", at=.4, note="Then warfarin, for life.")]),
 WN("{a}Antiplatelet drugs do not treat a valve thrombus. {c}Redo surgery {d}and thrombolysis are for instability, or when anticoagulation fails.",
    [W("a", 0, "Antiplatelets do **not treat** thrombus."), W("c", 2, "Only if unstable, or heparin **fails**."), W("d", 3, "Only if unstable, or heparin **fails**.")]),
 R("Take home. {a}A tissue valve with new high gradients: think thrombosis. {b}Stable patient: anticoagulate. {answer}Heparin, then life-long warfarin.",
   [("a", "Tissue valve, new high gradients: **thrombosis**"), ("b", "Stable: **anticoagulate first**")],
   "**IV heparin**, then **life-long warfarin**"),
])
