from sb import *
from atlas import *
from propk import *
from aok import *

GR, RD, LI = "#8F8A80", "#D9584A", "#C9B1DE"; GY, GH = 400, 300
d1 = SVG("0 0 1000 720", txt(500, 90, "found in patients with acute dissection") + bars("b", 110, 210, 560, [("hypertension", 75, "bad", "about 3 in 4"), ("bicuspid valve", 7, GR, "few"), ("Marfan syndrome", 7, GR, "few"), ("familial disease", 7, GR, "few")]))
d2 = SVG("190 0 760 1030", aorta() + gauge("bp", 790, GY, 60, GH, "#D63C20", "", .45) + txt(820, 330, "blood") + txt(820, 368, "pressure"))

save(63, "The commonest comorbidity in acute dissection", "63", [
 Q("The question. In the international registry of acute aortic dissection, which comorbidity is the most common among patients with type A or type B dissection?",
   "His father had a type A dissection; he has a **bicuspid valve** and **hypertension**, no Marfan features. In the international registry (IRAD), the **most common comorbidity** of acute dissection is:", ask="The most common comorbidity?"),
 A("The answer is {reveal}C. {state}Hypertension.",
   ["Bicuspid aortic valve", "Familial thoracic aortic disease", "Hypertension", "Marfan syndrome"], 2,
   "**Hypertension**, by far the most common."),
 DIV,
 D("What the registry found",
   "{h}In the registry, about three in four patients with an acute dissection had hypertension. {o}A bicuspid valve, Marfan syndrome and familial disease each account for only a small share.",
   d1,
   [*grow("b", 0, "h", dur=1.6), note("About 3 in 4 had hypertension.", "h"),
    *grow("b", 1, "o"), *grow("b", 2, "o", at=.5), *grow("b", 3, "o", at=1.0), note("The other three: a small share each.", "o")]),
 D("Pressure against the wall",
   "{p}Year after year, a high pressure strains the aortic wall, {t}until the inner layer tears and blood splits the wall. {r}The other three multiply one person's risk, but they are rare. {m}For him, both matter: control the pressure and image the aorta.",
   d2,
   [beat("#ao-heart", scale=.95, bpm=84), flow("#f-ao-true", color=RD, r=7, count=4, dur=2.2),
    to("#bpf", "p", attr=gset(GY, GH, .92), dur=2.0, note="Years of high pressure strain the wall."),
    *flon("A", "t", note="The inner layer tears: dissection."), flow("#f-ao-fl-a", "t", color=LI, r=6, count=4, dur=2.4, at=1.0),
    note("The other three: high risk, but rare.", "r"),
    to("#bpf", "m", attr=gset(GY, GH, .5), dur=1.6, note="For him: control pressure, image the aorta.")]),
 WN("{a}A bicuspid valve, {b}familial aortic disease {d}and Marfan syndrome each raise one person's risk greatly, but are found in few of all dissections.",
    [W("a", 0, "High risk for one person, but **uncommon**."), W("b", 1, "High risk, but **uncommon**."), W("d", 3, "High risk, but **rare**.")]),
 R("Take home. {a}Rare conditions carry a high individual risk. {b}The common one causes most dissections. {answer}Hypertension.",
   [("a", "Rare conditions: **high individual risk**"), ("b", "The common one: **most dissections**")],
   "**Hypertension**"),
])
