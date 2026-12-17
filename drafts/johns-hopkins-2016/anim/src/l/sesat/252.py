from sb import *
from atlas import *
from cabgk import *
from propk import *

RED = "#D9584A"; BLU = "#5B6EBA"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
rt = SVG("40 0 920 800", roots("alcapa") + txt(ROOT_PT["ao"][0], ROOT_PT["ao"][1], "aorta") + txt(ROOT_PT["pt"][0], ROOT_PT["pt"][1] - 30, "pulmonary") + txt(ROOT_PT["pt"][0], ROOT_PT["pt"][1] + 8, "artery")
         + fp("f-lmn", ROOT["lm"]))

save(252, "A left coronary artery from the pulmonary artery", "252", [
 Q("The question. A three-month-old infant feeds poorly and breathes fast. Echo shows the left coronary artery arising from the pulmonary artery. The most appropriate management?",
   "Age 3 months: poor feeding, tachypnoea. Echo: the **left coronary artery arises from the pulmonary artery** (ALCAPA).", ask="The most appropriate management?"),
 A("The answer is {reveal}C. {state}Re-implant the anomalous coronary into the ascending aorta.",
   ["Ligate the anomalous coronary artery with mitral valvuloplasty", "List for cardiac transplantation", "Re-implant the anomalous coronary artery into the ascending aorta",
    "Use inotropic support and monitor left ventricular function"], 2,
   "**Re-implant** it into the aorta."),
 DIV,
 D("A coronary fed by the wrong artery",
   "{o}The left coronary arises from the pulmonary artery. {f}After birth the pulmonary pressure falls, {s}and blood from the right coronary crosses through collaterals and drains backwards into the pulmonary artery: a steal. {v}The left ventricle starves, dilates, and its mitral valve leaks.",
   rt,
   [flow("#f-lm", color=BLU, r=6, count=2, until="s"), flow("#f-lad", color=BLU, r=5, count=2, until="s"), flow("#f-cx", color=BLU, r=5, count=2, until="s"),
    cam("#o-pa", "o", pad=345), pulse("#lm-btn", "o", times=2, at=.9, note="A left coronary from the pulmonary artery."),
    cam(cue="f"), note("After birth, pulmonary pressure falls.", "f"),
    show("#coll", "s"), flow("#f-steal-a", "s", color=RED, r=6, count=3, dur=3.0), flow("#f-steal-p", "s", color=RED, r=6, count=3, dur=3.4, note="Blood drains backwards into it: a steal."),
    to("#lad, #cx", "v", opacity=.4, dur=1.0, note="The left ventricle starves and dilates.")]),
 D("Two coronaries from the aorta",
   "{b}The surgeon cuts the artery out with a button of pulmonary wall, {m}and moves it into the aorta. {r}Both coronaries now carry aortic blood, and the ventricle usually recovers.",
   rt,
   [cam("#lm-btn", "b", pad=345), pulse("#lm-btn", "b", times=2, at=.8, note="Cut out with a button of pulmonary wall,"),
    to("#lm path", "m", attr={"d": ROOT["lm"]}, dur=1.6), to("#lm-btn", "m", x=BTN_SHIFT[0], y=BTN_SHIFT[1], dur=1.6), hide("#o-pa", "m"), show("#pt-patch", "m", at=1.2),
    to("#coll", "m", opacity=0, dur=1.2, at=1.0, note="and moved into the aorta."),
    cam(cue="r"), flow("#f-rca", "r", color=RED, r=6, count=3), flow("#f-lmn", "r", color=RED, r=7, count=3, dur=1.2), flow("#f-lad", "r", color=RED, r=6, count=3),
    flow("#f-cx", "r", color=RED, r=6, count=3, note="Both coronaries now carry aortic blood.")]),
 WN("{a}Ligation leaves a single coronary system. {d}Inotropes raise demand without removing the cause. {b}Transplantation is not needed: the heart recovers.",
    [W("a", 0, "Leaves a **single coronary** system."), W("d", 3, "More demand, the **cause remains**."), W("b", 1, "Not needed: the heart **recovers**.")]),
 R("Take home. {a}A left coronary from the pulmonary artery steals blood from the heart. {b}Restore two coronaries. {answer}Re-implant it into the aorta.",
   [("a", "ALCAPA: a **steal** from the heart"), ("b", "Restore **two coronaries**")],
   "**Re-implant** it into the aorta"),
])
