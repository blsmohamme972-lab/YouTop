from sb import *
from atlas import *
from cabgk import *
from propk import *

chest = SVG("40 0 920 780", chest_axial(lima=True, adh=True))
heart = SVG("0 0 1000 950", heart_front() + graft("lima") + gauge("tp", 40, 560, 76, 300, "#5B8FD0", "", 1.0) + txt(78, 910, "cooling", ident="t-tp"))

save(51, "A patent mammary graft at a redo", "51", [
 Q("The question. Five years after bypass surgery, a woman needs an aortic valve replacement. All her grafts are open, including the left mammary. At the reoperation, what raises the risk most?",
   "CABG 5 years ago; now severe aortic stenosis. **All grafts patent**, including an in situ **LIMA to the LAD**.", ask="The operative risk is increased most by?"),
 A("The answer is {reveal}D. {state}Isolating the mammary graft.",
   ["Topical hypothermia", "Continuous retrograde cardioplegia", "Cold fibrillatory arrest", "Isolating the LIMA graft"], 3,
   "**Isolating the LIMA graft** is the main danger."),
 DIV,
 D("Where the graft lies",
   "{l}Five years on, the mammary graft lies in dense scar just behind the sternum, {s}and it feeds the front wall of the heart. {t}Dissecting it free to clamp it risks a tear or spasm: a lethal accident of redo surgery.",
   chest,
   [cam("#cx-lima", "l", pad=170), pulse("#cx-lima", "l", at=.8, times=2, note="The mammary graft, in scar behind the sternum."),
    cam(cue="s"), pulse("#cx-lv", "s", times=2, note="It feeds the front wall of the heart."),
    cam("#cx-lima", "t", pad=120, note="Dissecting it: a tear, or spasm.")]),
 D("Leave it open",
   "{o}The valve can be replaced with the graft untouched and open. {c}The heart is protected another way: systemic cooling with topical cold, continuous retrograde cardioplegia, {f}or cold fibrillatory arrest without a clamp.",
   heart,
   [flow("#f-g-lima", color="#D9584A", r=7), flow("#f-g-lima-on", color="#D9584A", r=6), note("The graft stays untouched, and open.", "o"),
    to("#tpf", "c", attr=gset(560, 300, .3), dur=2.4, note="Cooling, or continuous retrograde cardioplegia."), note("Or cold fibrillatory arrest, with no clamp.", "f")]),
 WN("{a}Topical hypothermia, {b}continuous retrograde cardioplegia and {c}cold fibrillatory arrest are ways to protect the heart while the graft stays open.",
    [W("a", 0, "A way to **protect** the heart."), W("b", 1, "Protects, with the graft **left open**."), W("c", 2, "**No clamp**, no dissection of the graft.")]),
 R("Take home. {a}A patent mammary graft at a redo: leave it alone. {b}Protect the heart with cold, retrograde cardioplegia or fibrillatory arrest. {answer}Isolating the mammary graft.",
   [("a", "Patent LIMA at a redo: **do not dissect it**"), ("b", "Protect with **cold**, retrograde or fibrillation")],
   "**Isolating the LIMA graft**"),
])
