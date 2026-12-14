from sb import *
from atlas import *
from propk import *
from lvk import *
import ecgk

STA = {"inf": "scar", "infsep": "scar"}
E = dict(x=170, w=660, secs=3.6); YE, HE = 840, 130
SIN, VFB = ecgk.ecg("sinus", y=YE + .62 * HE, rate=75, **E), ecgk.ecg("vf", y=YE + .62 * HE, **E)
d1 = SVG("0 40 1000 950", short_axis(STA) + txt(500, 112, "3 months after bypass: ejection fraction 30%") + lab("l-sc", 700, 790, "old inferior scar", (560, 742))
         + '<circle id="flash" cx="500" cy="470" r="312" fill="#FFE27A" opacity="0"/>' + ecgk.strip("sinus", "e1", y=YE, h=HE, rate=75, **E))
QW = 760; EE = dict(x=60, w=560, secs=2.4)
BIV = ecgk.ecg("bivpace", y=250 + .62 * 150, **EE)
d2 = SVG("0 30 1000 680", ecgk.strip("sinus", "e1", y=60, h=150, rate=75, **EE) + txt(650, 122, "his QRS:", anchor="start") + txt(650, 176, "115 ms", "big", anchor="start")
         + ecgk.strip("lbbb", "e2", y=250, h=150, **EE) + txt(650, 318, "left bundle", anchor="start", ident="t-la") + txt(650, 360, "branch block", anchor="start", ident="t-lb")
         + txt(650, 318, "paced from", anchor="start", ident="t-pa") + txt(650, 360, "both ventricles", anchor="start", ident="t-pb")
         + txt(500, 496, "QRS duration, ms")
         + scale("q", 120, 590, QW, [(0, .4, "#B9BEC6", "no CRT"), (.4, 1, "good", "wide, with LBBB: CRT")], [(0, "80"), (.4, "120"), (.7, "150"), (1, "180")]))

save(86, "A weak ventricle with a narrow QRS", "86", [
 Q("The question. Three months after coronary bypass: mild dyspnoea, ejection fraction thirty percent, moderate mitral regurgitation, QRS one fifteen. The best next step?",
   "3 months after CABG: mild dyspnoea. **EF 30%**, moderate MR and TR. Sinus rhythm, inferior Q waves, **QRS 115 ms**.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}An implantable cardioverter-defibrillator.",
   ["Biventricular pacing", "Implantable cardiac defibrillator implantation", "Transcatheter mitral valve clip repair", "Ventricular assist device implantation"], 1,
   "**Implant a cardioverter-defibrillator**."),
 DIV,
 D("A scar that can fibrillate",
   "{e}Ninety days after revascularisation, his ejection fraction is still thirty percent. {s}Around the old inferior scar, the ventricle can fibrillate. {v}When it does, {i}a defibrillator shocks it back.",
   d1,
   [*sa_beat(STA, until="v"), note("90 days after bypass: EF still 30%.", "e"),
    show("#l-sc", "s", note="Around the scar, it can fibrillate."),
    to("#e1", "v", attr={"d": VFB}, dur=.4, note="Ventricular fibrillation."),
    to("#flash", "i", opacity=.8, dur=.12), to("#flash", "i", opacity=0, dur=.5, at=.2), to("#e1", "i", attr={"d": SIN}, dur=.4, at=.3, note="The defibrillator shocks it back."), *sa_beat(STA, cue="i", at=.6)]),
 D("Nothing to resynchronise",
   "{q}Resynchronisation is for a ventricle that contracts out of step: {w}a wide QRS, above all with left bundle branch block. {c}Pacing both ventricles then narrows it. {n}His QRS is narrow: nothing to resynchronise.",
   d2,
   [note("CRT is for a ventricle out of step.", "q"),
    pulse("#e2", "w", times=2, note="A wide QRS, above all with LBBB."),
    to("#e2", "c", attr={"d": BIV}, dur=.8), hide("#t-la, #t-lb", "c"), show("#t-pa, #t-pb", "c", note="Pacing both ventricles narrows it."),
    to("#q-m", "n", x=.35 * QW, dur=1.4), pulse("#e1", "n", times=2, at=.4, note="His QRS: 115 ms. Nothing to resynchronise.")]),
 WN("{a}So biventricular pacing has nothing to correct. {c}Moderate mitral regurgitation does not call for a clip. {d}An assist device is for advanced failure.",
    [W("a", 0, "A narrow QRS: **nothing to correct**."), W("c", 2, "Moderate MR does **not need** a clip."), W("d", 3, "For **advanced** heart failure.")]),
 R("Take home. {a}Ejection fraction thirty-five or less, ninety days after bypass: {b}a defibrillator. Resynchronise only a wide QRS. {answer}Implant an ICD.",
   [("a", "EF **35% or less**, 90 days after bypass"), ("b", "ICD; CRT only if the QRS is **wide**")],
   "**ICD implantation**"),
])
