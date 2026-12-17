from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *
from lvk import *
import ecgk

ISC = {"antlat": "ischemic", "inflat": "ischemic"}; LAT = ("antlat", "inflat"); EY = 880; E = dict(x=60, w=880, secs=3.2, rate=75)
groove = SVG(VB, lax() + lx_groove(mac=True) + lx_names(la=None) + lab("l-cx", 770, 330, ["circumflex", "artery"], LXP["cx"], anchor="end") + lab("l-mac", 700, 560, "calcium", LXP["mac"], anchor="end"))
wall = SVG("20 110 960 990", short_axis(ISC) + sa_art("antlat", True) + txt(500, 484, "LV", cls="big") + lab("l-lat", 846, 620, ["lateral", "wall"], sa_pt("inflat"))
           + txt(64, EY - 18, "lateral leads", anchor="start", ident="t-v") + ecgk.strip("sinus", "ecg", y=EY, h=200, **E))

save(52, "Circumflex injury at mitral surgery", "52", [
 Q("The question. A mitral valve is replaced after extensive debridement of annular calcium, with repair stitches in the posterior annulus. The ventricle, normal on bypass, fails during weaning. The most likely diagnosis?",
   "Mitral valve replacement; **extensive debridement of annular calcium**, repair sutures in the posterior annulus. Normal function on bypass, then **progressive instability**. ECG and echo clips shown.", ask="The most likely diagnosis?"),
 A("The answer is {reveal}B. {state}Injury to the circumflex artery.",
   ["Failure of the annular repair", "Injury to the circumflex artery", "Injury to the posterior descending artery", "Poor intraoperative myocardial protection"], 1,
   "**Injury to the circumflex artery** by a deep annular stitch."),
 DIV,
 D("Millimetres behind the annulus",
   "{g}The circumflex artery runs in the groove just behind the posterior annulus, {l}closest in a left-dominant heart. {d}Debridement leaves a thin wall, {s}and a deep stitch can catch or kink the artery.",
   groove,
   [cam(None, "g", view="540 230 420 493", dur=1.4), pulse("#lx-cx", "g", times=2, note="The circumflex artery: just behind the annulus."),
    note("Closest of all in a left-dominant heart.", "l"),
    hide("#lx-mac, #l-mac", "d", dur=.8, note="Calcium debrided: a thin, fragile wall."),
    drw("#lx-st", "s", dur=1.5, note="A deep stitch catches or kinks the artery."), to("#lx-cx-l", "s", at=1.5, attr={"r": 1.5}, dur=.5)]),
 D("One wall stops",
   "{w}The lateral wall stops moving, {e}and ST segments rise in the lateral or inferior leads. {f}The stitch is removed, or the marginal branch is grafted, {k}and the wall recovers.",
   wall,
   [*sa_beat(ISC, until="f"), pulse("#l-lat", "w", times=2, note="One wall stops: the circumflex territory."),
    to("#ecg", "e", attr={"d": ecgk.ecg("stemi", y=EY + .62 * 200, st=4.5, **E)}, dur=1.0, note="ST elevation: lateral or inferior leads."),
    show("#sa-graft-antlat", "f", note="Remove the stitch, or graft the marginal branch."), *sa_fix(LAT, "f", dur=1.2),
    *sa_beat({}, "k"), flow("#f-sa-antlat", "k", color="#D9584A", r=7, count=5, dur=1.8),
    to("#ecg", "k", attr={"d": ecgk.ecg("sinus", y=EY + .62 * 200, **E)}, dur=1.2, note="The wall moves again.")]),
 WN("{a}A failed annular repair bleeds behind the heart. {c}The posterior descending artery is far from mitral stitches. {d}Poor protection would depress the whole ventricle, not one wall.",
    [W("a", 0, "Would **bleed**: a haematoma behind the heart."), W("c", 2, "**Not near** mitral stitches."), W("d", 3, "The **whole** ventricle, not one wall.")]),
 R("Take home. {a}The circumflex artery lies millimetres behind the posterior annulus. {b}New lateral wall failure after mitral surgery: suspect a stitch. {answer}Injury to the circumflex artery.",
   [("a", "Circumflex: **millimetres** behind the posterior annulus"), ("b", "New lateral wall failure after mitral surgery: **a stitch**")],
   "**Injury to the circumflex artery**"),
])
