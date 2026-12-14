from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

PH = LVS["dilated"]["ph"]; V1 = "50 20 910 950"
base = lax(lv="dilated", la="big", sysmv="tethered") + lx_names() + gauge("lap", 130, 40, 60, 210, "#C7392B", "", .85) + txt(160, 296, "LA", cls="big") + txt(160, 344, "pressure", cls="big")
row = lambda i, y, col, t: f'<g id="r{i}"><circle cx="190" cy="{y - 12}" r="13" fill="{col}"/>' + txt(220, y, t, anchor="start") + '</g>'
leak = SVG(V1, base)
valve = SVG("0 0 1000 1030", lx_fit(base + lx_mvr(ph=PH), 130) + row(0, 820, GOOD, "Heart failure at 2 years: less") + row(1, 878, GREY, "Survival at 2 years: the same")
            + row(2, 936, GREY, "Remodelling at 1 year: the same") + row(3, 994, GREY, "Early mortality: not lower"))

save(39, "CABG with or without mitral replacement", "39", [
 Q("The question. A woman has multivessel coronary disease, an ejection fraction of forty-five percent, and severe ischaemic mitral regurgitation. Compared with bypass grafting alone, bypass grafting with mitral valve replacement is associated with what?",
   "Stable angina, dyspnoea. EF 45%, **severe ischaemic mitral regurgitation**, multivessel disease. **CABG plus mitral valve replacement** against CABG alone.", ask="Compared with CABG alone, it is associated with?"),
 A("The answer is {reveal}A. {state}Superior freedom from heart failure at two years.",
   ["Superior freedom from heart failure at 2 years", "Superior left ventricular remodeling at 1 year", "Superior peri-operative mortality rate", "Superior survival rate at 2 years"], 0,
   "**Superior freedom from heart failure** at 2 years."),
 DIV,
 D("Grafts alone leave the leak",
   "{g}Grafts restore flow to living muscle. {s}But scar still holds the leaflets down. {j}With every beat, part of the blood goes backwards, {l}and the lungs stay congested.",
   leak,
   [*lax_beat("tethered", lv="dilated", jet="mr", note="Grafts: flow restored to living muscle."),
    pulse("#lx-c1, #lx-c2, #lx-c3, #lx-c4", "s", times=2, note="Scar still tethers the leaflets."),
    flow("#f-lx-mr", "j", color="#C7392B", r=8, count=4, dur=.9), note("Part of each beat goes backwards.", "j"),
    pulse("#lx-pv", "l", times=2, note="The lungs stay congested.")]),
 D("Add a valve",
   "{v}With a new valve, {w}all the blood goes forward, {f}so heart failure is less frequent at two years. {x}Survival and remodelling are no better, {m}and the longer operation does not lower early risk.",
   valve,
   [*lax_to("v", mv="spared", lv="dilated", la="big", dur=.6), show("#lx-mvr", "v", note="A new valve."),
    *lax_beat("spared", lv="dilated", cue="w"), *lx_mvr_beat("w", ph=PH), flow("#f-lx-out", "w", color="#D9584A", r=8, count=4, dur=1.2),
    to("#lapf", "w", attr=gset(40, 210, .35), dur=2.0, note="All the blood goes forward."),
    show("#r0", "f"), show("#r1", "x"), show("#r2", "x", at=.9), show("#r3", "m")]),
 WN("{b}Remodelling at one year was no better. {c}Early mortality is not lower after a longer operation. {d}Survival at two years was the same.",
    [W("b", 1, "Remodelling at 1 year: **no better**."), W("c", 2, "A longer operation: **not lower**."), W("d", 3, "Survival at 2 years: **the same**.")]),
 R("Take home. {a}Grafts alone leave a severe ischaemic leak. {b}Adding a valve means less heart failure, not longer survival. {answer}Superior freedom from heart failure at two years.",
   [("a", "Grafts alone **leave the leak**"), ("b", "Adding a valve: **less heart failure**, same survival")],
   "**Freedom from heart failure** at 2 years"),
])
