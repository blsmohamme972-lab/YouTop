from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 950", heart_front() + beyond("lad", .72) + beyond("om1", .62) + graft("ao-pda") + graft("ao-om") + graft("lima") + lab("l-g", 826, 880, ["patent", "grafts"], (752, 520)))
trial = SVG("0 40 1000 800", txt(110, 130, "Angina relief in blinded trials", anchor="start")
            + bars("b", 110, 250, 560, [("Laser channels", 50, "sky", ""), ("Sham procedure", 50, "sky", "the same")], gap=140, vmax=100)
            + pill("p1", 150, 600, "tab", "neu") + txt(150, 690, "nitrates", ident="t1") + pill("p2", 380, 600, "cap", "ven", "neu") + txt(380, 690, "beta blocker", ident="t2")
            + pill("p3", 620, 600, "tab", "gold") + txt(620, 690, "calcium channel", ident="t3") + txt(620, 732, "blocker", ident="t3b") + pill("p4", 860, 600, "cap", "art", "neu") + txt(860, 690, "ranolazine", ident="t4"))

save(41, "Refractory angina, open grafts", "41", [
 Q("The question. After two bypass operations, a man has severe angina on minimal exertion. His grafts are all open, but the vessels beyond them are small and diffusely diseased. The best next treatment?",
   "Two previous CABG operations; severe angina. **All grafts patent**; poor runoff: **diffuse small vessel disease**. PET: viable muscle.", ask="The best next treatment?"),
 A("The answer is {reveal}A. {state}Continued medical management.",
   ["Continued medical management", "Percutaneous transmyocardial laser revascularization", "Direct surgical transmyocardial laser revascularization", "Intracoronary infusion of vascular endothelial growth factor"], 0,
   "**Continued medical management**."),
 DIV,
 D("Nothing left to bypass",
   "{g}All three grafts are open. {d}The trouble lies beyond them: the small distal vessels are diffusely narrowed, {n}so there is nothing left to bypass or to stent.",
   heart,
   [flow("#f-g-lima", color="#D9584A", r=7, dur=2.6), flow("#f-g-ao-om", color="#D9584A", r=6, dur=2.6), flow("#f-g-ao-pda", color="#D9584A", r=6, dur=2.6), show("#l-g", "g"),
    show("#by-lad, #by-om1", "d", stagger=.3, dur=.9, note="Diffuse disease in the small distal vessels."),
    note("Nothing left to bypass or to stent.", "n")]),
 D("Laser channels: no better than a sham",
   "{l}Laser channels through the muscle were once proposed. {s}In blinded trials they did no better than a sham procedure: {p}the relief was largely a placebo effect. {m}So build on medicines: nitrates, beta blockers, calcium channel blockers and ranolazine.",
   trial,
   [*grow("b", 0, "l"), *grow("b", 1, "s"), note("The relief was largely a placebo effect.", "p"),
    show("#p1, #t1, #p2, #t2, #p3, #t3, #t3b, #p4, #t4", "m", pop=True, stagger=.12, note="Build on medicines.")]),
 WN("{a}A catheter laser did no better than a sham. {b}A surgical laser needs a third sternotomy. {c}Growth factor infusions have not improved symptoms.",
    [W("a", 1, "No better than a **sham**."), W("b", 2, "A **third sternotomy**, for a placebo effect."), W("c", 3, "**No gain** in randomised trials.")]),
 R("Take home. {a}Open grafts and diffuse distal disease leave nothing to revascularise. {b}Laser and growth factors failed against a sham. {answer}Continued medical management.",
   [("a", "Patent grafts, diffuse disease: **nothing to bypass**"), ("b", "Laser, growth factor: **no better than sham**")],
   "**Continued medical management**"),
])
