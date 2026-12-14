from sb import *
from atlas import *
from propk import *
from lax import *
from chestk import *
import mitralk as mk

flail = SVG(VB, lax(torn="chord", sysmv="flail") + lx_names())
lung = SVG(VB_CH, chest() + lab("l-v", 160, 166, ["right upper", "pulmonary vein"], CHP["rupv"]) + txt(310, 796, "right lung"))
fix = SVG(mk.VB_MV, mk.mitral("p2flail", "gap:p2 torn cut-tri sut-p2 ring ring-sut"))

save(103, "A flail leaflet that looks like pneumonia", "103", [
 Q("The question. Sudden breathlessness, a systolic murmur, and an opacified right lung. Echo: a flail posterior mitral leaflet with severe regurgitation. The best next step?",
   "Acute breathlessness, rales, systolic murmur. White cells 18,000. **Right lung opacified**. Coronaries: no significant lesions. Echo: **severe MR, flail posterior leaflet, ruptured chord**.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Urgent mitral valve repair, without delay.",
   ["Elective mitral valve operation after pneumonia resolves", "Reassessment of MR after pneumonia resolves", "Urgent mitral valve repair without delay", "Urgent mitral valve replacement without delay"], 2,
   "**Urgent mitral valve repair**, without delay."),
 DIV,
 D("A torn chord",
   "{c}A chord has torn, and the posterior leaflet flails. {j}Blood shoots back into a small, unprepared atrium, {p}and the lung veins flood.",
   flail,
   [*lax_beat("flail", "open", torn="chord", jet="mra"), pulse("#lx-pl", "c", times=2, note="A torn chord: the posterior leaflet flails."),
    note("Blood shoots back into a small atrium.", "j"), pulse("#lx-pv", "p", times=2, note="The pulmonary veins flood: oedema.")]),
 D("One lung first",
   "{v}The jet can be aimed at the right upper pulmonary vein. {o}One lung fills first: {n}it looks like pneumonia, but it is oedema.",
   lung,
   [flow("#f-ch-rupv", "v", color="#C7392B", r=8, count=4, dur=1.5, note="The jet is aimed at one pulmonary vein."),
    to("#ch-ed-ru", "o", opacity=.62, dur=2.0, note="One lung fills first."), note("It looks like pneumonia. It is oedema.", "n")]),
 D("Repair, now",
   "{c}The flail segment is cut out, {s}the edges are sewn together, {r}and a ring supports the repair.",
   fix,
   [show("#cut-tri", "c", note="The flail segment is cut out."),
    hide("#torn", "s"), hide("#cut-tri", "s"), to("#mv-gap", "s", attr={"d": mk.GAP["shut"]}, dur=1.0), *mk.mv_to(to, "closed", frm="p2flail", cue="s", dur=1.2),
    hide("#mv-gap", "s", at=1.0), show("#sut-p2", "s", at=1.0, note="The edges are sewn together."),
    show("#ring", "r"), show("#ring-sut", "r", at=.5, note="A ring supports the repair.")]),
 WN("{a}There is no pneumonia to wait for, {b}and waiting lets him deteriorate. {d}Replacement gives up a repairable valve.",
    [W("a", 0, "There is **no pneumonia** to wait for."), W("b", 1, "Waiting: he **deteriorates**."), W("d", 3, "Gives up a **repairable** valve.")]),
 R("Take home. {a}Acute severe regurgitation from a flail leaflet: operate now, {b}and repair. {answer}Urgent mitral valve repair.",
   [("a", "Flail leaflet, acute severe MR: **operate now**"), ("b", "One-lung oedema can **mimic pneumonia**")],
   "**Urgent mitral valve repair**"),
])
