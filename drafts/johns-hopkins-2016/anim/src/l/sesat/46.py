from sb import *
from atlas import *
from propk import *
from clink import peri, h4_valves

cell = lambda x, y: f'<circle cx="{x}" cy="{y}" r="13" fill="#FBF9F4" stroke="#6B4160" stroke-width="3"/><circle cx="{x + 2}" cy="{y + 1}" r="6" fill="#8E5C80"/>'
wc = '<g id="wc" opacity="0">' + "".join(cell(x, y) for x, y in ((742, 470), (748, 590), (700, 720), (610, 842), (226, 430), (236, 560), (300, 700), (420, 820))) + '</g>'
d1 = SVG("70 70 840 900", peri("normal", fibrin=True) + wc)
d2 = SVG("0 0 1000 800", pill("pc", 130, 120, kind="tab", a="gold") + txt(190, 134, "colchicine", cls="big", anchor="start") + pill("pi", 590, 120, kind="cap") + txt(650, 134, "ibuprofen", cls="big", anchor="start")
         + bars("b", 110, 300, 540, [("ibuprofen alone", 2, "#C7392B", "recurrences"), ("with colchicine", 1, "#2E7D66", "about half")])
         + span("sc", 110, 880, 620, col="good", text="colchicine: for months") + span("si", 110, 420, 730, col="sky", text="ibuprofen: tapered"))

save(46, "Recurrent pericarditis", "46", [
 Q("The question. A young woman has recurrent pericarditis. Her first episode settled with aspirin and glucocorticoids. Two months of ibuprofen and aspirin have now failed. The most appropriate therapy?",
   "25 years old, **recurrent pericarditis**. First episode 18 months ago: aspirin and **glucocorticoids**. Now **2 months of ibuprofen and aspirin without success**. No fever, no heart failure.", ask="The most appropriate therapy?"),
 A("The answer is {reveal}B. {state}Colchicine plus ibuprofen.",
   ["Azathioprine", "Colchicine plus ibuprofen", "Glucocorticoids plus ibuprofen", "Intrapericardial steroids"], 1,
   "**Colchicine added to ibuprofen**."),
 DIV,
 D("An inflamed sac that flares again",
   "{i}The two layers of the pericardium are inflamed and rub with every beat: sharp pain and a rub. {r}In recurrent pericarditis the inflammation is switched on again and again, driven by white cells.",
   d1,
   [*[loop(sel, attr={"d": d}, dur=.5) for sel, d in h4_valves("closed").items()],
    to("#sac .b", "i", fill="#E98A7C", dur=1.0), show("#fibrin", "i", at=.4), note("Inflamed layers rub with every beat.", "i"),
    show("#wc", "r"), pulse("#sac", "r", times=3, at=.5, note="It flares again and again.")],
   hidden=["#fibrin"]),
 D("Colchicine quiets the white cells",
   "{c}Colchicine stops white cells from moving in and firing. {h}Added to ibuprofen it halves the risk of another recurrence. {m}It is given for months, and the ibuprofen is tapered once the pain settles.",
   d2,
   [pulse("#pc", "c", times=2, note="Colchicine keeps the white cells quiet."),
    *grow("b", 0, "h"), *grow("b", 1, "h", at=.9), note("With colchicine: half the recurrences.", "h"),
    show("#sc-x", "m"), drw("#sc", "m", dur=2.2, note="Colchicine for months; taper the NSAID."), show("#si-x", "m", at=.4), drw("#si", "m", dur=1.0, at=.4)]),
 WN("{a}Azathioprine is kept for resistant cases. {c}Glucocorticoids work fast, but make further recurrences more likely. {d}Steroids into the sac are also a late option.",
    [W("a", 0, "For **resistant** cases only."), W("c", 2, "Fast, but **more recurrences**."), W("d", 3, "A **late** option.")]),
 R("Take home. {a}Recurrent pericarditis: add colchicine to the anti-inflammatory drug. {b}Avoid steroids: they invite recurrence. {answer}Colchicine plus ibuprofen.",
   [("a", "Recurrence: **add colchicine** to the NSAID"), ("b", "Steroids: fast, but **more recurrences**")],
   "**Colchicine plus ibuprofen**"),
])
