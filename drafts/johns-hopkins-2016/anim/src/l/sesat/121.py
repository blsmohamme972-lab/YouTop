from sb import *
from atlas import *
from propk import *

DOT = "#34418F"; GYb, GHb = 200, 380
FW, BK = "M400 680 C420 570 440 470 468 404 C480 350 516 308 566 270", "M566 270 C516 308 480 350 468 404 C440 470 420 570 400 680"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
d1 = SVG("100 40 990 920", '<g id="hw">' + heart("repaired") + '</g>' + fp("f-fw", FW) + fp("f-bk", BK)
         + lab("l-pr", 936, 290, ["no valve:", "back-flow"], (503, 334), size="big") + lab("l-rv", 936, 530, ["larger,", "weaker"], (430, 640), size="big")
         + lab("l-say", 936, 760, ["he reports:", "“no change”"], size="big"))
tread = ('<g id="tread"><path d="M60 640 L420 596" stroke="#4E545B" stroke-width="28" stroke-linecap="round" fill="none"/><path d="M60 640 L420 596" stroke="#9AA0A8" stroke-width="17" stroke-linecap="round" fill="none"/>'
         '<path d="M420 590 L420 420 L346 420" fill="none" stroke="#4E545B" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M72 662 L72 702 M408 624 L408 702" stroke="#4E545B" stroke-width="10" stroke-linecap="round"/></g>')
mask = '<g id="mask"><ellipse cx="267" cy="318" rx="20" ry="16" fill="#BFDDEB" stroke="#3D7C99" stroke-width="3"/></g>'
TUBE = "M285 316 C360 306 410 250 440 214"
anal = (f'<g id="anal"><rect x="440" y="150" width="250" height="100" rx="16" fill="{PAPER}" stroke="{LINE}" stroke-width="5"/>' + txt(565, 212, "gas analysis") + '</g>')
bars = (gauge("vp", 710, GYb, 60, GHb, "#8F9BB8", "", 1.0) + txt(740, GYb + GHb + 44, "normal") + gauge("vm", 880, GYb, 60, GHb, "#D9584A", "", .04) + txt(910, GYb + GHb + 44, "patient")
        + txt(825, 162, "peak O2 uptake") + txt(825, 362, "62%", "big", ident="t-pc"))
d2 = SVG("0 40 960 690", tread + '<g id="runner">' + person(240, 606, "rn", "ven", 340) + mask + '</g>' + f'<path d="{TUBE}" fill="none" stroke="#3D7C99" stroke-width="6" stroke-linecap="round"/>' + anal + bars
         + '<g id="t-mri">' + txt(60, 100, "then cardiac MRI,", anchor="start") + txt(60, 140, "to time the operation", anchor="start") + '</g>'
         + fp("f-belt", "M420 596 L60 640") + fp("f-gas", TUBE))

save(121, "Repaired tetralogy: 'no symptoms' must be measured", "121", [
 Q("The question. Forty years after tetralogy repair, a man has moderate pulmonary regurgitation and a mildly enlarged right ventricle. He reports no change in his capacity. The best next test?",
   "Age 40, tetralogy repaired as a toddler. **Moderate pulmonary regurgitation**, mildly enlarged and mildly weak right ventricle, normal RV pressure. He reports **no change** in capacity.", ask="The best next test?"),
 A("The answer is {reveal}B. {state}Cardiopulmonary exercise testing comes next.",
   ["Cardiac MRI", "Cardiopulmonary exercise testing", "Pulmonic valve replacement via re-sternotomy", "Repeat echocardiogram in 12 months"], 1,
   "**Cardiopulmonary exercise testing**, next."),
 DIV,
 D("A slow leak, a slow adaptation",
   "{b}Without a pulmonary valve, blood falls back into the right ventricle with every beat. {e}Over decades the ventricle enlarges and weakens, {s}so slowly that the patient adapts: he does less, and notices nothing.",
   d1,
   [beat("#hw", bpm=70, scale=.975), flow("#f-fw", color=DOT, r=7, count=2, dur=1.5),
    pulse("#opatch", "b", times=2), show("#l-pr", "b"), flow("#f-bk", "b", color="#7A2B33", r=7, count=3, dur=1.5, note="No valve: blood falls back every beat."),
    show("#l-rv", "e", note="Over decades the ventricle enlarges."),
    show("#l-say", "s", note="He adapts, does less, notices nothing.")]),
 D("Measure, do not ask",
   "{t}An exercise test with gas analysis measures his true capacity. {m}If peak oxygen uptake has fallen, the valve is replaced, even though he feels well. {r}Cardiac MRI then times the operation.",
   d2,
   [loop("#runner", y=-7, dur=.27), flow("#f-belt", color="#D5D9DE", r=5, count=4, dur=1.4),
    flow("#f-gas", "t", color="#3D7C99", r=5, count=3, dur=1.2, note="An exercise test with gas analysis:"), pulse("#anal", "t", times=1, at=.8),
    to("#vmf", "m", attr=gset(GYb, GHb, .62), dur=2.0), show("#t-pc", "m", at=2.0, note="capacity has fallen: replace the valve."),
    show("#t-mri", "r", note="MRI then times the operation.")]),
 WN("{a}MRI comes next, to size the ventricle, but it does not measure capacity. {c}Replacing the valve now, {d}or waiting a year, would be a decision without a measurement.",
    [W("a", 0, "Sizes the ventricle; **not capacity**."), W("c", 2, "A decision **without a measurement**."), W("d", 3, "Waiting, also **unmeasured**.")]),
 R("Take home. {a}After tetralogy repair, 'no symptoms' is unreliable. {b}Measure capacity objectively. {answer}Cardiopulmonary exercise testing.",
   [("a", "'No symptoms' is **unreliable**"), ("b", "Measure capacity **objectively**")],
   "**Cardiopulmonary exercise testing**"),
])
