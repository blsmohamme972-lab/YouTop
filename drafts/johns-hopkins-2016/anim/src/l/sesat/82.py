from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

X = lambda wk: 110 + 780 * wk / 40
risk = SVG("0 0 1000 1040", lx_fit(lax("spared") + lx_mvr("mech", on=True) + lx_names()) + txt(150, 800, "Valve thrombosis in pregnancy", anchor="start")
           + bars("b", 150, 866, 520, [("On warfarin", 14, "good", "lowest"), ("On heparin alone", 62, "bad", "more frequent")], gap=104, vmax=100))
weeks = SVG("0 0 1000 900", txt(110, 120, "Pregnancy, in weeks", anchor="start") + span("emb", X(6), X(12), 300, "amb", "embryo at risk", sw=30)
            + span("war", X(13), X(36), 470, "good", "warfarin, INR in range", sw=30) + span("hep", X(36), X(40), 640, "sky", "heparin", sw=30)
            + timeline("tl", 110, 780, 780, [(0, "0", ""), (13 / 40, "13", ""), (27 / 40, "27", ""), (36 / 40, "36", ""), (1, "40", "delivery")]))

save(82, "Mechanical valve in pregnancy", "82", [
 Q("The question. A woman with a mechanical mitral valve is pregnant, in her second trimester. Her usual warfarin dose is five milligrams a day. The best anticoagulation for the rest of her pregnancy?",
   "**Mechanical mitral valve**. Pregnant, **second trimester**. Baseline warfarin **5 mg a day**.", ask="The best anticoagulation for the rest of the pregnancy?"),
 A("The answer is {reveal}D. {state}Warfarin, to a therapeutic INR.",
   ["Aspirin and clopidogrel", "Novel oral anticoagulant", "Unfractionated heparin", "Warfarin to achieve a therapeutic INR"], 3,
   "**Warfarin to a therapeutic INR**."),
 DIV,
 D("The valve needs warfarin",
   "{m}A mechanical mitral valve clots easily, and pregnancy thickens the blood. {w}Warfarin protects the mother best. {h}On heparin alone, valve thrombosis is more frequent.",
   risk,
   [*lax_beat("spared"), *lx_mvr_beat(kind="mech"), flow("#f-lx-in", color="#D9584A", r=7, count=4, dur=1.5),
    pulse("#lx-mvr", "m", times=2, note="A mechanical mitral valve clots easily."), *grow("b", 0, "w"), *grow("b", 1, "h")]),
 D("Her weeks",
   "{e}Warfarin endangers the embryo in the first trimester, and little at five milligrams or less. {s}She is past that window. {c}So warfarin continues, {d}until about thirty-six weeks, when heparin takes over before delivery.",
   weeks,
   [drw("#emb", "e", dur=1.2), show("#emb-x", "e", note="Risk to the embryo: first trimester, low at 5 mg."),
    to("#tl-m", "s", x=780 * 16 / 40, dur=1.2, note="She is past that window."),
    drw("#war", "c", dur=1.6), show("#war-x", "c", note="Warfarin continues."),
    to("#tl-m", "d", x=780 * 36 / 40, dur=1.6), drw("#hep", "d", at=1.4, dur=.8), show("#hep-x", "d", at=1.4, note="Heparin from about 36 weeks, before delivery.")]),
 WN("{a}Antiplatelet drugs do not protect a mechanical valve. {b}The new oral anticoagulants are contraindicated with one. {c}Heparin alone protects her valve less well.",
    [W("a", 0, "Do **not protect** a mechanical valve."), W("b", 1, "**Contraindicated** with mechanical valves."), W("c", 2, "Protects the valve **less well**.")]),
 R("Take home. {a}Mechanical valve in pregnancy: warfarin, if five milligrams or less. {b}Heparin from thirty-six weeks. {answer}Warfarin, to a therapeutic INR.",
   [("a", "Mechanical valve, pregnancy: **warfarin if 5 mg or less**"), ("b", "**Heparin** from 36 weeks")],
   "**Warfarin to a therapeutic INR**"),
])
