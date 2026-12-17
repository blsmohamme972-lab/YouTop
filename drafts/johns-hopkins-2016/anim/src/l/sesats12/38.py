from sb import *
from atlas import *
from cabgk import *
from propk import *

LES = (stenosis("lad", .2, "tight") + stenosis("lad", .42, "moderate", ident="st-lad2") + stenosis("d1", .3, "tight") + stenosis("cx", .35, "tight")
       + stenosis("om1", .4, "moderate") + stenosis("rca", .3, "tight") + stenosis("rca", .7, "moderate", ident="st-rca2"))
ALL = "#st-lad, #st-lad2, #st-d1, #st-cx, #st-om1, #st-rca, #st-rca2"
score = SVG("0 0 1000 1190", heart_front() + LES + txt(500, 1000, "SYNTAX score")
            + scale("sx", 120, 1090, 760, [(0, .44, "good", "low"), (.44, .64, "gold", "middle"), (.64, 1, "bad", "high")], [(0, "0"), (.44, "22"), (.64, "32"), (1, "50")]))
grafts = SVG("0 0 1000 1260", heart_front() + LES + graft("lima") + graft("ao-om") + graft("ao-rca") + txt(110, 1000, "Death, infarction or stroke at 5 years", anchor="start", ident="t-f")
             + bars("fr", 110, 1070, 520, [("Stents", 26.6, "bad", "26.6%"), ("Surgery", 18.7, "good", "18.7%")], gap=108, vmax=30))

save(38, "SYNTAX score and diabetes", "38", [
 Q("The question. A woman with diabetes has severe three-vessel coronary disease and exertional angina. Her ejection fraction is forty to fifty percent and her SYNTAX score is thirty-eight. The best management?",
   "Age 68, **diabetes**, severe **3-vessel disease**, angina on moderate exertion. EF 40 to 50%. **SYNTAX score 38**.", ask="The best management?"),
 A("The answer is {reveal}C. {state}Coronary artery bypass grafting.",
   ["Medical management with carvedilol", "Percutaneous catheter intervention (PCI)", "Coronary artery bypass grafting (CABG)", "Hybrid CABG and PCI"], 2,
   "**Coronary artery bypass grafting**."),
 DIV,
 D("How complex is the disease?",
   "{l}The SYNTAX score adds up every lesion: where it lies, how long, how calcified. {s}Thirty-eight falls in the highest third, above thirty-two. {d}And she has diabetes, with three-vessel disease.",
   score,
   [to("#laa", opacity=.25, dur=.01), show(ALL, "l", pop=True, stagger=.22, note="Every lesion adds to the score."),
    to("#sx-m", "s", x=578, dur=1.6, note="38: the highest third."), note("Diabetes, and all three vessels.", "d")]),
 D("Why surgery wins here",
   "{g}A graft lands beyond all the lesions of a vessel, and those still to come. {f}In the FREEDOM trial, diabetics with multivessel disease had fewer deaths, infarctions and strokes after surgery than after stenting. {v}Grafting also protects a weakened ventricle.",
   grafts,
   [to("#laa", opacity=.25, dur=.01), *sew("lima", "g"), *sew("ao-om", at=.8), *sew("ao-rca", at=.8),
    show("#t-f", "f"), *grow("fr", 0, at=.3), *grow("fr", 1, at=1.3), note("It also protects a weakened ventricle.", "v")]),
 WN("{a}Medicines alone leave high-risk anatomy. {b}Stenting does worse at this complexity. {c}A hybrid has shown no advantage.",
    [W("a", 0, "Leaves **high-risk anatomy**."), W("b", 1, "**Worse** at this complexity, and in diabetes."), W("c", 3, "**No advantage** shown.")]),
 R("Take home. {a}Three-vessel disease, diabetes and a high SYNTAX score each point to surgery. {b}Together they settle it. {answer}Coronary artery bypass grafting.",
   [("a", "3-vessel disease, diabetes, **SYNTAX above 32**"), ("b", "Each one favours **surgery**")],
   "**CABG**"),
])
