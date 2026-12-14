from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

heart = lax(lv="dilated", la="big", sysmv="tethered")
why = SVG(VB, heart + lx_names())
P = [("beta-blocker", "tab", "gold", 150), ("ARNI or ACEi", "cap", "art", 390), ("MRA", "tab", "ven", 610), ("SGLT2i", "cap", "gold", 800)]
rx = "".join(f'<g id="p{i}">' + pill(f"q{i}", cx, 800, kind, col) + txt(cx, 872, name) + '</g>' for i, (name, kind, col, cx) in enumerate(P))
treat = SVG("0 0 1000 1040", lx_fit(heart + lx_names()) + rx + timeline("tl", 150, 990, 700, [(0, "today", ""), (1, "3 months", "")]))

save(57, "New cardiomyopathy with functional MR", "57", [
 Q("The question. In her first episode of heart failure, a woman has severe mitral regurgitation with bileaflet tethering, a globally weak ventricle, and normal coronary arteries. The most appropriate treatment?",
   "First heart failure episode. **Severe mitral regurgitation, bileaflet tethering**. LV 5.8 cm, **EF 35%**, global hypokinesis. Moderate tricuspid regurgitation. **Normal coronaries**.", ask="The most appropriate treatment?"),
 A("The answer is {reveal}D. {state}Optimisation of medical therapy.",
   ["Implantable cardioveter defibrillator implantation", "Left ventricular assist device implantation", "Mitral and tricuspid valves repair", "Optimization of medical therapy"], 3,
   "**Optimization of medical therapy** comes first."),
 DIV,
 D("A stretched ventricle, normal leaflets",
   "{d}This is a dilated cardiomyopathy: the whole ventricle is stretched and weak. {t}It pulls both leaflets down, {j}so a normal valve leaks.",
   why,
   [*lax_beat("tethered", lv="dilated", jet="mr", note="Dilated cardiomyopathy: stretched and weak."),
    pulse("#lx-al, #lx-pl", "t", times=2, note="Both leaflets are pulled down."), flow("#f-lx-mr", "j", color="#C7392B", r=8, count=4, dur=.9),
    note("Normal leaflets: the leak is functional.", "j")]),
 D("Four medicines, three months",
   "{f}Four medicines remodel the ventricle: {a}a beta-blocker, {b}an angiotensin blocker, {c}a mineralocorticoid antagonist {e}and an SGLT2 inhibitor. {m}Over three months it often shrinks, and the leak with it. {i}Only then are a defibrillator or valve surgery considered.",
   treat,
   [*lax_beat("tethered", lv="dilated", jet="mr", until="m"), show("#p0", "a"), show("#p1", "b"), show("#p2", "c"), show("#p3", "e"),
    to("#tl-m", "m", x=700, dur=3.0), *lax_to("m", lv="normal", la="normal", dur=3.0, note="Over 3 months the ventricle often shrinks."),
    *lax_beat("closed", cue="i", note="Only then: a defibrillator, or valve surgery.")]),
 WN("{a}A defibrillator waits for three months of full therapy. {b}An assist device is for advanced, refractory failure. {c}Valve repair does not treat a stretched ventricle.",
    [W("a", 0, "Only after **3 months** of full therapy."), W("b", 1, "For **refractory** failure."), W("c", 2, "Does not treat the **ventricle**.")]),
 R("Take home. {a}New cardiomyopathy with functional regurgitation: medicines first. {b}Reassess the ventricle and the valve after three months. {answer}Optimisation of medical therapy.",
   [("a", "New cardiomyopathy, functional MR: **medicines first**"), ("b", "Reassess after **3 months**")],
   "**Optimization of medical therapy**"),
])
