from sb import *
from atlas import *
from propk import *
from lax import *
import h4 as H4K

CLOT, CLE = "#7A2B33", "#4E1920"
def wire(i, d, attrs=""):
    x, y = d.split()[-2:]
    return (f'<g id="{i}"{attrs}><path d="{d}" fill="none" stroke="#FBF9F4" stroke-width="14" stroke-linecap="round"/><path d="{d}" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="15" fill="#2C2F34" stroke="#FBF9F4" stroke-width="3"/></g>')
def clot(i, pts):
    return f'<g id="{i}">' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{CLOT}" stroke="{CLE}" stroke-width="3" transform="rotate({a} {x} {y})"/>' for x, y, rx, ry, a in pts) + '</g>'
d1 = SVG(VB, lax() + lx_names(la=(590, 300), lv=(470, 610)) + '<ellipse cx="700" cy="250" rx="24" ry="32" fill="#4A2F52" stroke="#2E1B34" stroke-width="4"/>'
         + wire("leadL", "M700 252 C690 320 650 400 642 470 C636 580 610 700 556 800") + clot("clots", [(668, 372, 13, 24, 22), (637, 560, 15, 30, 5), (604, 704, 13, 25, 20)])
         + lab("l-s", 716, 70, ["through the", "atrial septum"], (706, 226)) + lab("l-b", 168, 70, ["to the", "brain"]))
HLL = "M330 44 L330 250 C332 320 420 356 500 356 C590 356 680 400 690 470 C698 560 650 660 610 760"
HRL = "M330 44 L330 250 C330 340 350 420 352 470 C356 560 390 660 420 740"
newl = (f'<path id="newA" d="{HRL}" fill="none" stroke="#FBF9F4" stroke-width="14" stroke-linecap="round"/><path id="newB" d="{HRL}" fill="none" stroke="#565A61" stroke-width="7" stroke-linecap="round"/>'
        '<circle id="newtip" cx="420" cy="740" r="15" fill="#2C2F34" stroke="#FBF9F4" stroke-width="3"/>')
nm = txt(262, 392, "RA", "big") + txt(706, 322, "LA", "big") + txt(284, 610, "RV", "big") + txt(734, 600, "LV", "big")
d2 = SVG("100 30 860 900", H4K.h4() + H4K.hole("pfo", 334, 378) + nm + newl + wire("leadL", HLL)
         + clot("clots", [(585, 362, 26, 12, 8), (692, 488, 14, 28, 0)]) + clot("frag", [(662, 640, 13, 26, 20)]))

save(80, "A pacing lead in the left ventricle", "80", [
 Q("The question. A woman of twenty-five, paced since sixteen for heart block, needs a new generator. Echo finds her ventricular lead in the left ventricle. The best strategy?",
   "Age 25, paced since 16 for heart block. Due a generator change. Echo: the ventricular lead lies in the **left ventricle**.", ask="The best strategy?"),
 A("The answer is {reveal}C. {state}Remove the lead surgically, under direct vision, and place a right ventricular lead.",
   ["Leave LV lead and place a new right ventricle (RV) lead", "Leave LV lead and start warfarin and aspirin 81 mg",
    "Surgically remove the LV lead under direct vision and place an RV lead", "Transvenously extract the LV lead and place a new RV lead"], 2,
   "**Surgical removal under direct vision**, then an RV lead."),
 DIV,
 D("A lead on the systemic side",
   "{l}A lead in the left ventricle lies in the systemic circulation. {c}Clot forms on it, {e}and every fragment leaves through the aorta: a stroke waiting to happen.",
   d1,
   [*lax_beat("closed", "open"), pulse("#leadL", "l", times=2, note="A lead in the systemic side of the heart."),
    show("#clots", "c", note="Clot forms on it."),
    flow("#f-lx-out", "e", color=CLOT, r=10, count=2, dur=2.4), show("#l-b", "e", note="Fragments leave by the aorta: stroke.")]),
 D("Out under direct vision",
   "{w}Her lead crossed the atrial septum and the mitral valve. {n}After nine years, scar and clot encase it. {p}Pulled through the veins, it would tear tissue and shed emboli. {o}So it comes out under direct vision; {g}a new lead goes to the right ventricle.",
   d2,
   [pulse("#pfo", "w", times=2, note="Across the atrial septum, into the LV."),
    pulse("#clots", "n", times=2, note="9 years on: encased in scar and clot."),
    to("#leadL", "p", y=-12, dur=.16), to("#leadL", "p", y=0, dur=.16, at=.18), to("#frag", "p", x=64, y=-96, dur=1.1, at=.3, note="Pulled through the veins: tears, emboli."),
    to("#leadL, #clots, #frag", "o", opacity=0, dur=1.0), hide("#pfo", "o", at=.8, note="Out under direct vision, clot and all."),
    drw("#newA, #newB", "g", dur=1.6), show("#newtip", "g", at=1.5, note="A new lead, in the right ventricle.")],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd"]),
 WN("{a}An abandoned lead still throws clot. {b}Lifelong warfarin and aspirin leave that risk in place. {d}Transvenous extraction is the dangerous way out.",
    [W("a", 0, "An abandoned lead **still throws clot**."), W("b", 1, "The risk **stays for life**."), W("d", 3, "Tears tissue; **strips clot** to the brain.")]),
 R("Take home. {a}A left-sided lead means systemic emboli. {b}Remove it open, clot and all. {answer}Surgical removal, then a right ventricular lead.",
   [("a", "A lead in the left heart: **systemic emboli**"), ("b", "Remove it **open**, with its clot")],
   "**Surgical removal**, then an **RV lead**"),
])
