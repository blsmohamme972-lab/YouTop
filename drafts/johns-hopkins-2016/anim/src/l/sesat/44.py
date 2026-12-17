from sb import *
from atlas import *
from propk import *
from clink import peri, peri_to, h4_to, h4_valves, BLOODY, PERI

beatv = lambda: [loop(sel, attr={"d": d}, dur=.5) for sel, d in h4_valves("closed").items()]
d1 = SVG("70 70 1040 900", peri("small") + lab("l-f", 936, 430, ["bloody", "fluid"], PERI["space_l"]))
syr = ('<g id="needle" opacity="0"><path d="M372 1052 L446 958" stroke="#767D86" stroke-width="6" stroke-linecap="round"/><path d="M346 1086 L392 1026" stroke="#4E545B" stroke-width="26" stroke-linecap="round"/>'
       '<path d="M346 1086 L392 1026" stroke="#F08A7B" stroke-width="17" stroke-linecap="round"/></g>')
d2 = SVG("70 60 1100 1040", peri("large", heart="tamponade", fluid=BLOODY, mets=True) + syr + '<path id="f-win" d="M446 950 C440 990 436 1030 432 1090" fill="none" stroke="none"/>'
         + txt(945, 300, "lung", cls="big", anchor="start", ident="s1") + txt(945, 372, "breast", cls="big", anchor="start", ident="s2") + txt(945, 444, "lymphoma", cls="big", anchor="start", ident="s3")
         + txt(480, 1066, "cytology", cls="big", anchor="start", ident="t-cy") + txt(480, 1066, "window and biopsy", cls="big", anchor="start", ident="t-win"))

save(44, "A slowly growing bloody pericardial effusion", "44", [
 Q("The question. A woman has three months of worsening breathlessness and no fever. Echo shows a pericardial effusion with early tamponade; three hundred millilitres of bloody fluid are drained. The most likely cause?",
   "**Three months** of progressive dyspnoea; no fever, no chest pain. Distant heart sounds, jugular distension. Echo: effusion with **early tamponade**. Pericardiocentesis: **300 cc of bloody fluid**.", ask="The most likely cause?"),
 A("The answer is {reveal}C. {state}Malignancy.",
   ["Bacterial", "Idiopathic", "Malignancy", "Myocardial infarction"], 2,
   "**Malignancy** is the most likely cause."),
 DIV,
 D("Slow, bloody, and pressing on the heart",
   "{s}Over weeks the sac fills and stretches, so it holds a great deal before the pressure rises. {b}The fluid is bloody. {t}At last the right atrium and ventricle are pushed in: early tamponade.",
   d1,
   [*beatv(), *[to(sel, "s", attr=a, dur=3.2) for sel, a in peri_to("large").items()], note("Weeks: the sac stretches as it fills.", "s"),
    to("#fluid", "b", fill=BLOODY, dur=1.0, note="The fluid is bloody."), show("#l-f", "b", at=.5),
    *[to(sel, "t", attr={"d": d}, dur=1.4) for sel, d in h4_to("tamponade").items()], note("Right atrium and ventricle are pushed in.", "t")]),
 D("Cancer on the pericardium",
   "{m}Tumour deposits seed the pericardium and bleed into the sac. {l}Lung cancer, breast cancer and lymphoma are the usual sources. {c}The fluid goes for cytology; {w}a window with biopsy proves the cause and prevents recurrence.",
   d2,
   [*beatv(), show("#mets", "m"), pulse("#mets", "m", times=2, at=.6, note="Tumour deposits bleed into the sac."),
    show("#s1", "l"), show("#s2", "l", at=.9), show("#s3", "l", at=1.8, note="Usual sources: lung, breast, lymphoma."),
    show("#needle", "c"), show("#t-cy", "c", at=.3, note="The fluid goes for cytology."),
    hide("#needle", "w"), hide("#t-cy", "w"), show("#t-win", "w", at=.3), flow("#f-win", "w", color="#D9584A", r=8, count=5, dur=1.2, at=.3),
    *[to(sel, "w", attr={"d": d}, dur=1.8, at=.6) for sel, d in h4_to("normal").items()], note("A window with biopsy: cause and cure.", "w")],
   hidden=["#mets"]),
 WN("{a}Bacterial pericarditis is acute and febrile, with pus. {b}Idiopathic effusions are usually small and clear. {d}An effusion after infarction follows a known, recent infarct.",
    [W("a", 0, "Acute, febrile, **purulent**."), W("b", 1, "Usually **small and clear**."), W("d", 3, "Follows a **known recent infarct**.")]),
 R("Take home. {a}A slow, bloody effusion in an adult is cancer until proved otherwise. {b}Send cytology; make a window with biopsy. {answer}Malignancy.",
   [("a", "Slow, **bloody** effusion: think cancer"), ("b", "**Cytology**; a window with **biopsy**")],
   "**Malignancy**"),
])
