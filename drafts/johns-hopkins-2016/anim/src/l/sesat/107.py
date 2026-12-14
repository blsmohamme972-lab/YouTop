from sb import *
from atlas import *
from propk import *
from lax import *

veg = SVG(VB, lax() + lx_veg("pl", .7, 19) + lx_names() + lab("l-v", 770, 880, ["vegetation", "1.6 cm"], lx_leaf_pt("pl", .7)))
row = lambda i, y, t: f'<g id="r{i}"><circle cx="126" cy="{y - 12}" r="12" fill="{BAD}"/>' + txt(154, y, t, anchor="start") + '</g>'
plan = SVG("0 0 1000 900", txt(110, 110, "Intravenous antibiotics", anchor="start") + span("ab", 122, 878, 190, "good", "", sw=30) + timeline("tl", 110, 280, 780, [(0, "start", ""), (.667, "4 weeks", ""), (1, "6 weeks", "")])
           + txt(110, 440, "Surgery only for:", anchor="start", ident="t-s") + row(0, 510, "Heart failure") + row(1, 580, "Uncontrolled infection, abscess") + row(2, 650, "Emboli despite treatment")
           + txt(110, 780, "He has none of these.", anchor="start", cls="big", ident="t-n"))

save(107, "Culture-negative endocarditis", "107", [
 Q("The question. Fever and night sweats. Echo: a competent mitral valve with a mobile mass on its posterior leaflet. On antibiotics, blood cultures stay negative. The most appropriate treatment?",
   "Fever, malaise, night sweats. Echo: **competent mitral valve**, a **1.6 cm mobile mass** on the posterior leaflet. Antibiotics started; **cultures negative** at 4 days.", ask="The most appropriate treatment?"),
 A("The answer is {reveal}B. {state}Continue antibiotics for four to six weeks.",
   ["Anticoagulation and repeat echocardiogram in 2 weeks", "Contine antibiotics for 4-6 weeks", "Operative resection of the valvular mass", "PET-CT scan evaluating for metastasic disease"], 1,
   "**Continue antibiotics for 4 to 6 weeks**."),
 DIV,
 D("Endocarditis until proved otherwise",
   "{v}Fever with a mobile mass on a valve is endocarditis until proved otherwise. {n}Cultures can stay negative once antibiotics have begun. {c}His valve still closes well.",
   veg,
   [*lax_beat("closed"), lx_ride("#lx-veg", "pl", .7, "closed"), flow("#f-lx-in", color="#D9584A", r=7, count=3, dur=1.6),
    pulse("#lx-veg", "v", times=2, note="Fever and a mobile mass: endocarditis."),
    note("Antibiotics can keep the cultures negative.", "n"),
    pulse("#lx-al, #lx-pl", "c", times=2, note="The valve still closes well: no leak.")]),
 D("Medical treatment; when to operate",
   "{w}So the treatment is medical: four to six weeks. {s}Surgery is kept for heart failure, {u}uncontrolled infection, {e}or emboli despite treatment. {x}He has none of these.",
   plan,
   [drw("#ab", "w", dur=2.2), to("#tl-m", "w", x=780, dur=2.4, note="Medical treatment: four to six weeks."),
    show("#t-s", "s"), show("#r0", "s", at=.3), show("#r1", "u"), show("#r2", "e"), show("#t-n", "x", note="No complication: no operation.")]),
 WN("{a}Anticoagulation does not treat a vegetation, and adds bleeding. {c}Resection is for complications. {d}A scan for a tumour is not the first step.",
    [W("a", 0, "Does **not treat** a vegetation; bleeding."), W("c", 2, "Surgery is for **complications**."), W("d", 3, "**Not the first** step.")]),
 R("Take home. {a}A vegetation on a competent valve, without complications: {b}treat medically. {answer}Antibiotics for four to six weeks.",
   [("a", "Vegetation, competent valve, **no complication**"), ("b", "Cultures may stay **negative** on antibiotics")],
   "**Antibiotics for 4 to 6 weeks**"),
])
