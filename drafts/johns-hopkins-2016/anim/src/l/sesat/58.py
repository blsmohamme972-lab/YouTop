from sb import *
from atlas import *
from propk import *
import cabgk as k

sick = lambda: k.heart_front() + "".join(k.beyond(n, f) for n, f in (("lad", .3), ("rca", .35), ("cx", .4))) + "".join(k.stenosis(n, f) for n, f in (("lad", .3), ("rca", .35), ("cx", .4)))
HID = ["#st-lad", "#st-rca", "#st-cx", "#by-lad", "#by-rca", "#by-cx"]
d1 = SVG("0 0 1000 950", sick() + txt(16, 70, "EF 18%", cls="big", anchor="start", ident="t-ef") + txt(16, 124, "6.9 cm", cls="big", anchor="start", ident="t-cm"))
T = 'transform="translate(240 16) scale(.52)"'
d2 = SVG("0 0 1000 900", f'<g {T}><g id="old">{sick()}</g></g><g {T}><g id="new" opacity="0">{k.heart_front()}</g></g>' + txt(500, 590, "alive at five years", cls="big", ident="t5")
         + bars("b", 150, 680, 500, [("heart transplant", 75, "#2E7D66", "about 3 in 4"), ("implanted LVAD", 58, "#8F8A80", "fewer")]))

save(58, "End-stage ischaemic cardiomyopathy", "58", [
 Q("The question. A man in heart failure has diffuse three-vessel disease, severe functional mitral regurgitation and an ejection fraction of eighteen percent. Which therapy gives the best five-year survival?",
   "Decompensated heart failure. **Diffuse 3-vessel disease**, severe **functional mitral regurgitation**, **EF 18%**, left ventricle **6.9 cm**.", ask="The therapy with the best 5-year survival?"),
 A("The answer is {reveal}B. {state}Orthotopic heart transplantation.",
   ["Implantable left ventricular assist device", "Orthotopic heart transplantation", "Surgical intervention with guideline-directed medical therapy", "Surgical revascularization and mitral valve repair"], 1,
   "**Orthotopic heart transplantation** gives the best survival."),
 DIV,
 D("A ventricle past repair",
   "{v}Three diseased arteries with poor distal vessels leave few good targets for grafts. {w}The ventricle is large and barely contracts, and its valve leaks. {r}Bypass with mitral repair would carry high risk for little gain.",
   d1,
   [beat("#vent", scale=.985, bpm=80), show("#st-lad", "v"), show("#st-rca", "v", at=.5), show("#st-cx", "v", at=1.0), show("#by-lad, #by-rca, #by-cx", "v", at=1.6, note="Diffuse disease: few targets for grafts."),
    show("#t-ef", "w"), show("#t-cm", "w", at=.5, note="A large ventricle that barely contracts."),
    note("Bypass and repair: high risk, little gain.", "r")],
   hidden=HID),
 D("A new heart",
   "{t}Transplantation replaces the failed pump. {s}About three in four patients are alive five years later. {l}Assist devices have improved, but their survival is still lower.",
   d2,
   [to("#old", "t", opacity=0, dur=1.2), to("#new", "t", opacity=1, dur=1.2, at=.6, note="A new heart replaces the failed pump."),
    show("#t5", "s"), *grow("b", 0, "s", at=.3), note("About 3 in 4 are alive at five years.", "s"), *grow("b", 1, "l"), note("Assist devices: still fewer survive.", "l")]),
 WN("{a}An implanted assist device gives lower long-term survival than a new heart. {c}Medical therapy, {d}or bypass with mitral repair, cannot restore a ventricle this large and weak.",
    [W("a", 0, "**Lower** long-term survival."), W("c", 2, "Cannot restore **this ventricle**."), W("d", 3, "**High risk**, limited benefit.")]),
 R("Take home. {a}End-stage ischaemic cardiomyopathy with few targets: {b}the best five-year survival follows transplantation. {answer}Orthotopic heart transplantation.",
   [("a", "End-stage, diffuse disease: **few targets**"), ("b", "Transplant: about **3 in 4** alive at 5 years")],
   "**Orthotopic heart transplantation**"),
])
