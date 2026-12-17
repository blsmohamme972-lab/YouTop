from sb import *
from atlas import *
from propk import *
from lax import *
import ecgk

MU, STL, RED = PAL["mus"], PAL["steel"], "#D9584A"
chip = f'<ellipse id="chip" cx="424" cy="540" rx="28" ry="50" fill="{MU[1]}" stroke="{MU[3]}" stroke-width="4" opacity="0"/>'
d1 = SVG(VB, lax(lv="hcm", sysmv="sam") + lx_names() + lab("l-ot", 170, 300, ["outflow", "tract"], LXP["lvot"]) + chip)
sq = lambda x, y, f="#FBF9F4": f'<rect x="{x - 48}" y="{y - 48}" width="96" height="96" fill="{f}" stroke="{INK}" stroke-width="5"/>'
sl = lambda i, x, y: f'<path id="{i}" d="M{x - 66} {y + 66} L{x + 66} {y - 66}" stroke="{INK}" stroke-width="7" stroke-linecap="round" fill="none"/>'
E = dict(x=200, w=640, secs=3.6); YE, HE = 610, 150
SIN, VFB = ecgk.ecg("sinus", y=YE + .62 * HE, rate=70, **E), ecgk.ecg("vf", y=YE + .62 * HE, **E)
ped = (f'<path d="M300 142 L300 110 L700 110 L700 142 M300 238 L300 372 M700 238 L700 372" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
       + sq(300, 190) + sq(700, 190) + sq(300, 420, RED) + sq(700, 420) + sl("slashF", 300, 190) + sl("slashC", 700, 420)
       + txt(232, 202, "father", anchor="end") + txt(232, 432, "patient", anchor="end") + txt(768, 432, "cousin", anchor="start")
       + txt(300, 74, "sudden death", ident="t-f") + txt(700, 530, "sudden death", ident="t-c"))
can = (f'<g id="device" opacity="0"><rect x="60" y="640" width="104" height="80" rx="30" fill="{STL[1]}" stroke="{STL[4]}" stroke-width="4"/><rect x="96" y="632" width="52" height="20" rx="8" fill="{STL[0]}" stroke="{STL[4]}" stroke-width="3"/>'
       + txt(112, 772, "ICD") + '</g>')
d2 = SVG("0 20 1000 790", ped + ecgk.strip("sinus", "e1", y=YE, h=HE, rate=70, **E) + f'<rect id="flash" x="200" y="{YE}" width="640" height="{HE}" fill="#FFE27A" opacity="0"/>' + can)

save(85, "Obstructive cardiomyopathy with sudden deaths in the family", "85", [
 Q("The question. A triathlete has obstructive hypertrophic cardiomyopathy, with a gradient of eighty on provocation. His father and a cousin died young, unexplained. Besides myectomy, the best management?",
   "Age 35, triathlete. **HCM**: septum 2.1 cm, gradient 40 at rest, **80 on provocation**. Father and a cousin **died young**, unexplained.", ask="Besides myectomy, the best management?"),
 A("The answer is {reveal}A. {state}An implantable cardioverter-defibrillator.",
   ["Implantable cardiac defibrillator placement", "Mitral valve replacement with a bioprosthetic valve", "Mitral valve replacement with a mechanical valve", "Mitral valve ring annuloplasty"], 0,
   "**An implantable defibrillator** as well."),
 DIV,
 D("Myectomy also cures the valve",
   "{s}The thick septum narrows the outflow, and in systole draws the anterior mitral leaflet into it. {m}So the valve leaks. {y}Myectomy removes the bulge: {z}obstruction, leaflet motion and leak all go. The valve itself needs nothing.",
   d1,
   [*lax_beat("sam", "open", "hcm", jet="mrp", until="y"), flow("#f-lx-out", color=RED, r=7, count=3, dur=1.6, until="y"),
    pulse("#lx-al", "s", times=2, note="Thick septum: the leaflet is drawn in."),
    note("So the valve leaks.", "m"),
    *lax_to("y", dur=1.3, at=.5, mv="open", av="closed", lv="normal"), to("#chip", "y", opacity=1, dur=.2, at=.4), to("#chip", "y", x=-14, y=-150, opacity=0, dur=1.3, at=.7, note="Myectomy removes the septal bulge."),
    *lax_beat("closed", "open", "normal", cue="z"), flow("#f-lx-out", "z", color=RED, r=7, count=3, dur=1.6, note="Obstruction, SAM and leak all go.")]),
 D("But not the arrhythmia",
   "{r}But the risk of arrhythmia remains. {f}His father and a cousin died suddenly, young: a major risk factor. {v}If the ventricle fibrillates, {i}a defibrillator shocks it back.",
   d2,
   [note("The muscle can still fibrillate.", "r"),
    drw("#slashF", "f", dur=.5), show("#t-f", "f"), drw("#slashC", "f", dur=.5, at=1.1), show("#t-c", "f", at=1.1, note="Father and cousin: a major risk factor."),
    to("#e1", "v", attr={"d": VFB}, dur=.4, note="If the ventricle fibrillates,"),
    show("#device", "i"), to("#flash", "i", opacity=.85, dur=.12, at=.5), to("#flash", "i", opacity=0, dur=.5, at=.7), to("#e1", "i", attr={"d": SIN}, dur=.4, at=.8, note="a defibrillator shocks it back.")]),
 WN("{b}Replacing the mitral valve, with a bioprosthesis {c}or a mechanical valve, {d}or adding a ring, treats a valve that is not diseased.",
    [W("b", 1, "The valve is **not diseased**."), W("c", 2, "Nor does it need a **mechanical** valve."), W("d", 3, "The annulus is **not the problem**.")]),
 R("Take home. {a}Myectomy cures the obstruction and its mitral leak. {b}Sudden death in the family calls for a defibrillator. {answer}Myectomy plus an ICD.",
   [("a", "Myectomy relieves obstruction **and the leak**"), ("b", "Family **sudden death**: a defibrillator")],
   "**Myectomy plus an ICD**"),
])
