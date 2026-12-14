from sb import *
from atlas import *
from propk import *
from mouthk import *

gum = SVG(VB_TH, tooth() + lab("l-g", 660, 220, "gum", (690, 420)) + lab("l-v", 226, 640, ["vein:", "to the", "new valve"], (228, 520)))
X0, X1, YL = 70, 890, 520
tick = lambda i, x, a, b: (f'<g id="{i}"><path d="M{x} {YL - 16} L{x} {YL + 16}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>' + txt(x, YL + 62, a) + txt(x, YL + 102, b) + '</g>')
B = lambda x, y: f'<circle cx="{x}" cy="{y}" r="11" fill="#6B4FA0" stroke="#3E2C66" stroke-width="2"/>'
bugs = '<g id="bugsT" transform="translate(0 140)">' + "".join(B(470 + 20 * k, 352 - 12 * (k % 2) - 3 * k) for k in range(6)) + '</g>'
cross = lambda x, y: f'<path d="M{x - 30} {y - 22} L{x + 30} {y + 22} M{x - 30} {y + 22} L{x + 30} {y - 22}" fill="none" stroke="{BAD}" stroke-width="8" stroke-linecap="round"/>'
late = '<g id="late">' + pill("pilA", 745, 694, "cap", "gold", "neu") + pill("pilB", 855, 694, "cap", "gold", "neu") + cross(745, 694) + cross(855, 694) + '</g>'
line = (f'<path d="M{X0} {YL} L{X1} {YL}" stroke="{INK}" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M{X1 - 18} {YL - 14} L{X1} {YL} L{X1 - 18} {YL + 14}" fill="none" stroke="{INK}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>')
curve = f'<path id="curve" d="M220 {YL} C290 {YL} 380 240 520 240 C640 240 760 400 890 470" fill="none" stroke="{GOOD}" stroke-width="8" stroke-linecap="round"/>'
time = SVG("0 150 960 600", line + curve + txt(520, 206, "amoxicillin in the blood", ident="t-cv") + pill("amox", 220, 440, "cap", "gold", "neu", s=1.2)
           + tick("tkA", 220, "amoxicillin 2 g", "one dose") + tick("tkB", 520, "deep cleaning", "30 to 60 min later") + tick("tkC", 800, "afterwards", "no more doses") + bugs + late)

save(101, "Dental work after a tissue valve", "101", [
 Q("The question. A man with a bioprosthetic aortic valve needs a deep dental cleaning. He has no allergies. Which antibiotic regimen do you recommend?",
   "Bioprosthetic aortic valve, 2 years ago. The dentist plans a **deep cleaning**. No drug allergies. Antibiotic, and **which regimen**?", ask="Which regimen?"),
 A("The answer is {reveal}B. {state}Amoxicillin, two grams, thirty to sixty minutes before.",
   ["Amoxicillin 2 g before the procedure and 2 more doses every 8 hours after", "Amoxicillin 2 g, 30 to 60 minutes before the procedure",
    "Azithromycin 500 mg, 30 to 60 minutes before the procedure", "No antibiotic prophylaxis is needed"], 1,
   "**Amoxicillin 2 g**, once, 30 to 60 minutes before."),
 DIV,
 D("Why the mouth matters",
   "{s}Deep cleaning scrapes under the gum margin, {b}where streptococci live. {t}The gum tears, and bacteria enter the blood. {v}A prosthetic valve is where they settle: it carries the highest risk of endocarditis.",
   gum,
   [show("#th-tool", "s"), loop("#th-tool", "s", until="t", x=5, y=-7, dur=.3), note("Deep cleaning scrapes under the gum.", "s"),
    pulse("#th-bugs", "b", times=2, note="Streptococci live at the gum margin."),
    show("#th-cut", "t"), flow("#f-th", "t", color="#6B4FA0", r=7, count=6, dur=1.6, note="The gum tears: bacteria enter the blood."),
    show("#l-v", "v", note="A prosthetic valve: the highest risk.")]),
 D("One dose, timed",
   "{p}So one dose of amoxicillin, two grams by mouth, is given thirty to sixty minutes before: {l}the blood level is at its peak just as the bacteria arrive. {n}Nothing is needed afterwards.",
   time,
   [show("#amox", "p"), show("#tkA", "p", note="One dose: amoxicillin 2 g by mouth."),
    drw("#curve", "p", dur=3.0, at=.8), show("#t-cv", "p", at=1.2),
    show("#tkB", "l"), show("#bugsT", "l"), to("#bugsT", "l", x=0, y=0, dur=1.0, at=.3),
    to("#bugsT", "l", opacity=.12, dur=1.2, at=1.8, note="Peak level just as the bacteria arrive."),
    show("#tkC", "n"), show("#late", "n", note="Nothing is needed afterwards.")]),
 WN("{a}Extra doses afterwards add nothing. {c}Azithromycin is for penicillin allergy. {d}And giving nothing ignores a prosthetic valve.",
    [W("a", 0, "Doses afterwards **add nothing**."), W("c", 2, "Only for **penicillin allergy**."), W("d", 3, "A prosthetic valve is **highest risk**.")]),
 R("Take home. {a}Prosthetic valve, work on the gums: prophylaxis. {b}One dose before, nothing after. {answer}Amoxicillin two grams, thirty to sixty minutes before.",
   [("a", "Prosthetic valve + gum work: **prophylaxis**"), ("b", "**One dose** before, nothing after")],
   "**Amoxicillin 2 g, 30 to 60 min before**"),
])
