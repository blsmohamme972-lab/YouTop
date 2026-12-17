from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 950", heart_front() + stenosis("lad", .2, "tight") + stenosis("rca", .3, "moderate") + graft("lima") + graft("rima-rca")
            + lab("l-lad", 770, 500, "90%", (685, 520)) + lab("l-rca", 96, 470, "65%", (342, 519)))
wall = SVG("110 -50 780 790", sternum_wall() + txt(372, 0, "pedicled", ident="t-ped") + txt(628, 0, "skeletonised", ident="t-sk"))

save(37, "Conduits in a diabetic", "37", [
 Q("The question. A diabetic man of forty-five with kidney failure has tight left anterior descending and right coronary lesions. He fears sternal complications and wants the best survival. Which conduits?",
   "Diabetic, creatinine **3**. LAD **90%**, RCA **65%**. He fears **sternal** complications and wants long survival.", ask="The best conduits?"),
 A("The answer is {reveal}A. {state}Both internal mammary arteries, skeletonised, to the left anterior descending and the right coronary.",
   ["Bilateral skeletonised IMAs to the LAD and RCA", "LIMA to LAD, gastroepiploic artery to RCA", "LIMA to LAD, reversed saphenous vein to RCA", "LIMA to LAD, radial artery to RCA"], 0,
   "**Both mammary arteries, skeletonised**, to the LAD and the RCA."),
 DIV,
 D("Two mammary arteries",
   "{s}Two lesions. {l}The left mammary goes to the left anterior descending, {r}the right mammary to the right coronary. {n}Two mammary arteries give better long-term survival than one, in diabetics too.",
   heart,
   [show("#st-lad, #st-rca, #l-lad, #l-rca", "s", pop=True, stagger=.15), *sew("lima", "l"), *sew("rima-rca", "r"),
    note("Two mammary arteries: better long-term survival.", "n")]),
 D("Skeletonised: the sternum keeps its blood",
   "{p}Taken as a pedicle, the artery leaves with its veins, fascia and branches, and that half of the sternum loses its supply. {k}Skeletonised, the artery alone is lifted out; the arcades stay, {f}and blood still reaches the bone.",
   wall,
   [show("#t-ped", "p"), pulse("#sw-peda", times=2), hide("#sw-peda, #sw-imaa, #sw-sba, #sw-ica", at=1.2, dur=.9), show("#sw-palea", at=1.6, note="A pedicle takes the branches with it."),
    show("#t-sk", "k"), hide("#sw-sbb, #sw-icb", dur=.01), show("#sw-loopb", dur=.01), to("#sw-imab", y=-60, opacity=0, dur=1.1), to("#sw-pedb", opacity=.3, dur=.8),
    flow("#f-swb0", "f", count=3, dur=1.6, r=5, color="#D9584A"), flow("#f-swb2", count=3, dur=1.6, r=5, color="#D9584A"), flow("#f-swb4", count=3, dur=1.6, r=5, color="#D9584A", note="Arcades stay: less deep sternal infection.")],
   hidden=["#sw-palea", "#sw-paleb", "#sw-loopa", "#sw-loopb"]),
 WN("{a}A gastroepiploic artery or {b}a vein does worse on the right coronary. {c}The radial is kept for a dialysis fistula.",
    [W("a", 1, "Poorer long-term results on the **RCA**."), W("b", 2, "A vein **fails** sooner."), W("c", 3, "Creatinine 3: spare the radial for a **fistula**.")]),
 R("Take home. {a}Two mammary arteries for survival. {b}Skeletonise them to protect the sternum. {answer}Bilateral skeletonised mammary arteries.",
   [("a", "Two mammary arteries: **better survival**"), ("b", "Skeletonised: the **sternum keeps its blood**")],
   "**Bilateral skeletonised** IMAs to the LAD and RCA"),
])
