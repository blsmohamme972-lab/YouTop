from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 1130", heart_front() + ischemia("lad", .3) + graft("ao-om") + graft("ao-rca") + graft("lima") + lab("l-k", 826, 880, ["failed", "graft"], (752, 520), "bad")
            + bars("tn", 110, 1040, 560, [("Troponin", 23, "bad", "23 × normal")]))
clock = SVG("0 40 1000 780", txt(110, 150, "Muscle that can still be saved", anchor="start") + f'<rect x="110" y="180" width="780" height="60" rx="30" fill="{TRACK}"/><rect id="mus" x="110" y="180" width="780" height="60" rx="30" fill="{GOOD}"/>'
            + span("an", 367, 520, 470, "sky", "angiography now", sw=30) + timeline("tl", 110, 640, 780, [(0, "surgery", ""), (.33, "2 hours", ""), (1, "6 hours", "")]))

save(35, "Troponin after CABG", "35", [
 Q("The question. Two hours after bypass surgery, troponin is twenty-three times the upper limit, and echo shows new anterior wall motion abnormalities. The best next step?",
   "Two hours after 4-vessel CABG: hs-troponin **23 times** the upper limit. Echo: **new** anterior and apical wall motion abnormalities; normal in theatre.", ask="The best next step?"),
 A("The answer is {reveal}C. {state}Emergency coronary angiography.",
   ["Serial troponin and serial echocardiography", "Start a nonsteroidal anti-inflammatory drug", "Emergency coronary angiography", "Keep monitoring: troponin often rises after CABG"], 2,
   "**Emergency coronary angiography**."),
 DIV,
 D("Troponin plus a silent wall",
   "{t}Some troponin rise is expected after surgery. {w}But a very high value, with a wall that moved in theatre and now does not, means infarction. {g}The usual cause is early graft failure: a kink, a faulty anastomosis, clot or spasm.",
   heart,
   [flow("#f-g-lima", until="g", color="#D9584A", r=7), flow("#f-g-ao-om", color="#D9584A", r=6), flow("#f-g-ao-rca", color="#D9584A", r=6),
    note("Some rise in troponin is expected.", "t"),
    *grow("tn", 0, "w", dur=1.4), show("#isc-lad", "w", at=.6, dur=1.0, note="Very high, and a wall that has stopped moving."),
    to("#g-lima", "g", opacity=.4, dur=.8), show("#l-k", at=.4, note="The usual cause: an early graft failure.")]),
 D("Hours, not days",
   "{h}The muscle can be saved only for a few hours. {a}Angiography now shows the failed graft, {f}and allows a stent at once or a return to theatre. {l}Serial tests only spend that time.",
   clock,
   [to("#tl-m", "h", x=257, dur=1.0), to("#mus", attr={"width": 560}, dur=1.0), drw("#an", "a", dur=.9), show("#an-x"),
    note("A stent at once, or back to theatre.", "f"),
    to("#tl-m", "l", x=780, dur=2.2), to("#mus", attr={"width": 110}, dur=2.2, note="Serial tests only spend the time.")]),
 WN("{a}Serial tests lose precious hours. {b}An anti-inflammatory drug is for pericarditis. {c}Calling it a common rise ignores the silent wall.",
    [W("a", 0, "**Loses the hours** that matter."), W("b", 1, "For **pericarditis**, not a blocked graft."), W("c", 3, "Ignores the **wall that stopped moving**.")]),
 R("Take home. {a}High troponin with a new wall motion abnormality means graft failure until proved otherwise. {b}The muscle has only hours. {answer}Emergency coronary angiography.",
   [("a", "Troponin + **new wall motion loss**: graft failure"), ("b", "Only **hours** to save the muscle")],
   "**Emergency coronary angiography**"),
])
