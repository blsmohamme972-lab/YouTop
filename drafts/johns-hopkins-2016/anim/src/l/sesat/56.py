from sb import *
from atlas import *
from propk import *
from chestk import *
import ecgk

TW = 760
d1 = SVG("0 0 1000 760", txt(500, 110, "after revascularisation: wait 90 days") + timeline("tl", 120, 240, TW, [(0, "CABG", ""), (1, "90 days", "")]) + txt(500, 430, "ejection fraction")
         + scale("ef", 120, 560, TW, [(0, .5, "bad", "35% or less"), (.5, 1, "good", "above 35%")], [(.24, "22%"), (.36, "28%"), (.5, "35%")], start=.24))
E = dict(x=170, w=660, secs=3.6); YE, HE = 840, 170; SIN = ecgk.ecg("sinus", y=YE + .62 * HE, rate=75, **E); VF = ecgk.ecg("vf", y=YE + .62 * HE, **E)
d2 = SVG("150 130 700 900", chest(veins=False) + icd() + ecgk.strip("sinus", "e1", y=YE, h=HE, rate=75, **E))

save(56, "A low ejection fraction three months after bypass", "56", [
 Q("The question. Three months after coronary bypass, a man feels well, in class two. His ejection fraction has risen from twenty-two to twenty-eight percent. The most appropriate next step?",
   "3 months after CABG. Ejection fraction at surgery **22%**; now **28%**. He feels well: **NYHA class II**.", ask="The most appropriate next step?"),
 A("The answer is {reveal}B. {state}An implantable cardioverter-defibrillator.",
   ["Holter monitoring", "Implantable cardioverter defibrillator implantation", "Left ventricular assist device implantation", "Repeat echocardiogram in 3 months"], 1,
   "**Implant a cardioverter-defibrillator**."),
 DIV,
 D("Three months on, still weak",
   "{w}After revascularisation, stunned and hibernating muscle is given ninety days to recover. {e}His ejection fraction rose only from twenty-two to twenty-eight percent: {r}still under thirty-five, where sudden arrhythmic death is the danger.",
   d1,
   [to("#tl-m", "w", x=TW, dur=3.5, ease="none", note="Stunned muscle gets 90 days to recover."), to("#ef-m", "e", x=.36 * TW, dur=1.6, note="22% to 28%: a small gain."),
    pulse("#ef-m", "r", times=3, note="Still 35% or less: sudden death risk.")]),
 D("A device that waits for the arrhythmia",
   "{i}An implanted defibrillator watches every beat. {v}If ventricular fibrillation starts, {s}it shocks within seconds and the rhythm returns. {g}It is advised when the ejection fraction stays at thirty-five or less, in class two or three.",
   d2,
   [beat("#ch-heart", scale=.97, bpm=75, until="v"), show("#icd", "i", note="A defibrillator watches every beat."),
    to("#e1", "v", attr={"d": VF}, dur=.4, note="Ventricular fibrillation."),
    to("#icd-flash", "s", opacity=.85, dur=.12), to("#icd-flash", "s", opacity=0, dur=.5, at=.2), to("#e1", "s", attr={"d": SIN}, dur=.4, at=.3, note="A shock within seconds; rhythm returns."),
    beat("#ch-heart", "g", scale=.97, bpm=75), note("EF 35% or less, class II or III: an ICD.", "g")]),
 WN("{a}Holter monitoring {d}or another echo only delays protection: feeling well does not lower the risk. {c}An assist device is for advanced failure, not class two.",
    [W("a", 0, "Only **delays** protection."), W("d", 3, "Feeling well does **not** lower the risk."), W("c", 2, "For **advanced** failure.")]),
 R("Take home. {a}Ninety days after revascularisation, {b}an ejection fraction of thirty-five or less calls for a defibrillator. {answer}Implant an ICD.",
   [("a", "Wait **90 days** after revascularisation"), ("b", "EF still **35% or less**: defibrillator")],
   "**ICD implantation**"),
])
