from sb import *
from atlas import *
from propk import *
from lax import *
import avk

weak = SVG("-150 20 1110 950", lax("open", "closed", "dilated", calc=True, sysmv="closed", syslv="dilated") + lx_names()
           + gauge("gr", -120, 344, 56, 140, "#C7392B", "", .3) + txt(-48, 420, "gradient", cls="big", anchor="start") + txt(-48, 472, "24 mmHg", cls="big", anchor="start"))
c1, c2, RV = (255, 440), (745, 440), 178
def vbeat(ident, c, state, cue=None, until=None, dur=.5):
    k = {"until": until} if until else {}
    return [loop(sel, cue, attr={"d": d}, dur=dur, **k) for sel, d in avk.top_d(state, "normal", "surgeon", c, RV, ident).items() if "wall" not in sel and "lumen" not in sel]
two = SVG("0 40 1000 800", txt(500, 96, "low-dose dobutamine", cls="big", ident="t-dob") + txt(255, 176, "truly severe", cls="big") + txt(745, 176, "pseudo-severe", cls="big")
          + avk.valve_top("closed", "stenosis", c=c1, R=RV, ident="a1", cor=False) + avk.valve_top("closed", "stenosis", c=c2, R=RV, ident="a2", cor=False)
          + txt(255, 730, "area still small", ident="r1a") + txt(255, 778, "gradient climbs", ident="r1b") + txt(745, 730, "the valve opens", ident="r2a") + txt(745, 778, "area above 1.0 cm²", ident="r2b"))

save(38, "Low-flow, low-gradient aortic stenosis", "38", [
 Q("The question. A man with an old infarct has an ejection fraction of twenty-five percent and a calcified aortic valve: velocity two point six, mean gradient twenty-four. The best next test?",
   "Old infarction; **ejection fraction 25%**. **Calcified aortic valve**: velocity **2.6 m/s**, mean gradient **24 mmHg**; the valve area cannot be calculated.", ask="The best next diagnostic study?"),
 A("The answer is {reveal}B. {state}Dobutamine stress echocardiography.",
   ["Dipyridamole-thallium stress testing", "Dobutamine stress echocardiography", "Exercise stress ECG testing", "Transesophageal echocardiography"], 1,
   "**Dobutamine stress echocardiography** decides it."),
 DIV,
 D("A tight valve, or a weak pump?",
   "{w}A weak ventricle pushes little blood, so the gradient is low whatever the valve. {t}The valve may be truly severe, {p}or only look severe because nothing opens it.",
   weak,
   [*lax_beat("closed", "stenosis", "dilated", jet="as", dur=.5), flow("#f-lx-out", color="#D9584A", r=6, count=2, dur=2.2),
    note("Weak ventricle: little flow, low gradient.", "w"),
    pulse("#lx-ac1, #lx-ac2", "t", times=2, note="Truly severe stenosis?"),
    note("Or a valve that nothing opens?", "p")]),
 D("Raise the flow and watch",
   "{d}Low-dose dobutamine raises the flow. {s}If the gradient climbs and the area stays small, the stenosis is truly severe. {o}If the valve opens up, it was pseudo-severe. {r}It also shows contractile reserve.",
   two,
   [*vbeat("a1", c1, "slit", until="d"), *vbeat("a2", c2, "slit", until="d"),
    show("#t-dob", "d", note="Low-dose dobutamine raises the flow."),
    *vbeat("a1", c1, "slit", "d", dur=.4), *vbeat("a2", c2, "slit", "d", until="o", dur=.4),
    show("#r1a", "s"), show("#r1b", "s", at=.5, note="Area stays small, gradient climbs: severe."),
    *vbeat("a2", c2, "half", "o", dur=.4), show("#r2a", "o"), show("#r2b", "o", at=.5, note="The valve opens up: pseudo-severe."),
    note("It also shows contractile reserve.", "r")]),
 WN("{a}Thallium imaging looks for ischaemia, not valve severity. {c}An exercise ECG is unsafe and uninformative here. {d}Transoesophageal echo shows the valve at rest, not under flow.",
    [W("a", 0, "Looks for **ischaemia**."), W("c", 2, "**Unsafe**, and tells nothing."), W("d", 3, "The valve **at rest** only.")]),
 R("Take home. {a}Low flow, low gradient, weak ventricle: raise the flow. {b}True severe stenosis keeps a small area. {answer}Dobutamine stress echocardiography.",
   [("a", "Low flow, low gradient: **raise the flow**"), ("b", "Area stays small: **truly severe**")],
   "**Dobutamine stress echocardiography**"),
])
