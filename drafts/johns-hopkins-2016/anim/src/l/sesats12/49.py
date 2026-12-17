from sb import *
from atlas import *
from cabgk import *
from propk import *

P = {k: at(COR[k], f) for k, f in (("lad", .25), ("d1", .35), ("rca", .2), ("cx", .4))}
def H(extra=""):
    return SVG("0 0 1000 950", heart_front() + stenosis("lad", .25, "tight") + stenosis("d1", .35, "moderate") + stenosis("rca", .2, "tight") + stenosis("cx", .4, "moderate") + extra
               + lab("l-rca", 40, 560, "80%", (round(P["rca"][0]), round(P["rca"][1])), "bad") + lab("l-lad", 906, 600, "80%", (round(P["lad"][0]), round(P["lad"][1])), "bad")
               + lab("l-cx", 906, 400, "60%", (round(P["cx"][0]), round(P["cx"][1]))) + lab("l-d1", 906, 720, "50%", (round(P["d1"][0]), round(P["d1"][1]))))

save(49, "The second arterial graft", "49", [
 Q("The question. Eighty percent stenoses of the left anterior descending and the proximal right coronary; sixty percent of the circumflex; fifty of a diagonal. Besides the left mammary graft, which graft is best?",
   "MI with inferior hypokinesis. **LAD 80%**, diagonal 50%, **proximal RCA 80%**, circumflex 60%. The left IMA goes to the LAD.", ask="The most appropriate second graft?"),
 A("The answer is {reveal}B. {state}The right internal mammary artery to the right coronary artery.",
   ["Radial artery to the obtuse marginal artery", "Right IMA to the right coronary artery", "Gastroepiploic artery to the posterior descending artery", "Saphenous vein graft to the diagonal artery"], 1,
   "**Right IMA** to the **right coronary artery**."),
 DIV,
 D("Which lesions are tight?",
   "{t}Two lesions are tight: the left anterior descending and the proximal right coronary. {m}Two are only moderate: the circumflex and the diagonal. {l}The left mammary takes the first.",
   H(graft("lima")),
   [to("#laa", opacity=.25, dur=.01), show("#l-rca, #l-lad", "t", stagger=.3), pulse("#st-lad, #st-rca", "t", times=2, note="Tight: 80%."),
    show("#l-cx, #l-d1", "m", stagger=.3, note="Only moderate: 60% and 50%."), *sew("lima", "l")]),
 D("An arterial graft needs a tight lesion",
   "{c}Behind a moderate lesion the native artery still carries the flow; it competes with an arterial graft, which narrows and fails. {r}The right coronary is tight, and feeds the weak inferior wall: {g}the right mammary goes there.",
   H(graft("lima") + graft("ao-om", "art") + graft("rima-rca")),
   [to("#laa", opacity=.25, dur=.01), flow("#f-g-lima", color="#D9584A", r=7), *sew("ao-om", "c", blood=False), flow("#f-cx", "c", at=.6, color="#D9584A", r=7, count=6, dur=1.6),
    to("#g-ao-om, #g-ao-om-a, #g-ao-om-p", "c", at=2.4, opacity=.25, dur=1.2, note="Competitive flow: the graft narrows and fails."),
    pulse("#st-rca", "r", times=2, note="Tight, and it feeds the weak inferior wall."), *sew("rima-rca", "g")]),
 WN("{a}A radial artery would compete with a sixty percent lesion. {b}The gastroepiploic has lower patency. {c}A vein to the diagonal treats a fifty percent lesion.",
    [W("a", 0, "**Competes** with a 60% lesion."), W("b", 2, "**Lower patency**."), W("c", 3, "Treats a **50%** lesion.")]),
 R("Take home. {a}A second arterial graft improves survival. {b}Put it behind a tight stenosis on an important vessel. {answer}Right mammary to the right coronary artery.",
   [("a", "A second arterial graft: **better survival**"), ("b", "Use it behind a **tight** stenosis")],
   "**Right IMA** to the right coronary artery"),
])
