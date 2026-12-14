from sb import *
from atlas import *
from propk import *
from rootk import *

INK, RED, GOLD = "#25282D", "#D9584A", "#C9951C"
sq = lambda x, y, f="#FBF9F4", i="": f'<rect {("id=" + chr(34) + i + chr(34)) if i else ""} x="{x - 48}" y="{y - 48}" width="96" height="96" fill="{f}" stroke="{INK}" stroke-width="5"/>'
ci = lambda x, y, f="#FBF9F4", i="": f'<circle {("id=" + chr(34) + i + chr(34)) if i else ""} cx="{x}" cy="{y}" r="50" fill="{f}" stroke="{INK}" stroke-width="5"/>'
ring = lambda x, y: f'<circle cx="{x}" cy="{y}" r="72" fill="none" stroke="{GOLD}" stroke-width="7" stroke-dasharray="14 9"/>'
lines = f'<path d="M200 200 L200 150 L640 150 L640 200 M420 150 L420 200 M640 300 L640 450 M440 500 L440 450 L840 450 L840 500 M640 450 L640 500" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
ped = (lines + sq(200, 250) + f'<rect id="aff" x="152" y="202" width="96" height="96" fill="{RED}" stroke="{INK}" stroke-width="5" opacity="0"/>' + ci(420, 250) + f'<g id="pt">{ci(640, 250, RED)}</g>'
       + sq(440, 550) + ci(640, 550) + sq(840, 550) + '<g id="fd" opacity="0">' + "".join(ring(x, y) for x, y in ((200, 250), (420, 250), (440, 550), (640, 550), (840, 550))) + '</g>'
       + txt(716, 262, "patient", anchor="start") + txt(310, 112, "siblings") + txt(640, 668, "children") + txt(500, 760, "1 in 5: a close relative has one too", ident="t15"))
d1 = SVG("0 0 1000 800", ped)
AX, AY = 126, 470
echo = (f'<g id="echo" opacity="0"><path d="M{AX} {AY} L800 190 A730 730 0 0 1 800 750 Z" fill="#5563B8" opacity=".13"/><path d="M{AX} {AY} L800 190 M{AX} {AY} L800 750" stroke="#5563B8" stroke-width="3" fill="none" opacity=".7"/></g>'
        f'<path id="ray" d="M{AX} {AY} L800 190" stroke="#5563B8" stroke-width="5" stroke-linecap="round" opacity="0"/>'
        f'<g id="probe" opacity="0"><rect x="62" y="428" width="60" height="84" rx="14" fill="#4E545B"/><rect x="112" y="446" width="14" height="48" rx="5" fill="#C8CCD2"/></g>')
cal = lambda i, x0, x1, y: f'<g id="{i}" opacity="0"><path d="M{x0} {y} L{x1} {y} M{x0} {y - 20} L{x0} {y + 20} M{x1} {y - 20} L{x1} {y + 20}" stroke="#FBF9F4" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M{x0} {y} L{x1} {y} M{x0} {y - 20} L{x0} {y + 20} M{x1} {y - 20} L{x1} {y + 20}" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/></g>'
d2 = SVG(VB_RK, aroot("normal") + echo + cal("cal1", 330, 570, 520) + cal("cal2", 372, 528, 270) + txt(700, 170, "no radiation", ident="t-nr"))

save(62, "Screening the family of an aneurysm patient", "62", [
 Q("The question. A woman of seventy-two has a new six-centimetre ascending aortic aneurysm with a trileaflet valve. Her family asks about screening. What do you recommend?",
   "72 years old: a new **6 cm ascending aortic aneurysm**, **trileaflet** aortic valve. Her family asks about screening for aneurysms.", ask="What do you recommend?"),
 A("The answer is {reveal}B. {state}Every first-degree relative should have an echocardiogram.",
   ["All first-degree relatives should undergo CT scanning of the chest and abdomen", "All first-degree relatives should undergo echocardiogram",
    "Screening is unnecessary for families of patients with sporadic aneurysm", "The patient's children should undergo genetic testing for Marfan syndrome"], 1,
   "**An echocardiogram** for every first-degree relative."),
 DIV,
 D("An aneurysm that runs in families",
   "{p}Her aneurysm looks sporadic: no syndrome, a normal three-leaflet valve. {o}Yet about one in five such patients has a first-degree relative with an aneurysm too. {f}So her siblings and her children should all be screened.",
   d1,
   [pulse("#pt", "p", times=2, note="No syndrome, a three-leaflet valve."), to("#aff", "o", opacity=1, dur=.8), show("#t15", "o", note="About 1 in 5 has an affected relative."),
    to("#fd", "f", opacity=1, dur=.6, note="Screen her siblings and her children.")]),
 D("Why an echocardiogram",
   "{e}An echocardiogram shows the root and the ascending aorta, where these aneurysms usually lie, {m}measures them, {r}and uses no radiation.",
   d2,
   [*rk_beat("normal"), show("#probe", "e"), show("#echo", "e", at=.3), to("#ray", "e", opacity=.9, dur=.3, at=.3),
    to("#ray", "e", rotation=44.6, svgOrigin=f"{AX} {AY}", repeat=13, yoyo=True, dur=1.1, ease="sine.inOut", at=.4, note="Echo shows the root and ascending aorta."),
    show("#cal1", "m"), show("#cal2", "m", at=.6, note="It measures them."), show("#t-nr", "r", note="No radiation.")]),
 WN("{a}CT for every relative adds radiation and cost. {c}An aneurysm cannot be called sporadic before the family is checked. {d}A Marfan test alone would miss most familial genes.",
    [W("a", 0, "Adds **radiation** and cost."), W("c", 2, "Not sporadic until the **family is checked**."), W("d", 3, "Misses most **familial genes**.")]),
 R("Take home. {a}One in five patients with a thoracic aneurysm has an affected first-degree relative. {b}Screen them all. {answer}An echocardiogram for every first-degree relative.",
   [("a", "**1 in 5** has an affected first-degree relative"), ("b", "**Screen** siblings and children")],
   "**Echocardiogram for all first-degree relatives**"),
])
