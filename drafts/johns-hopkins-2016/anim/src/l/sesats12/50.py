from sb import *
from atlas import *
from cabgk import *
from propk import *

heart = SVG("0 0 1000 1250", heart_front() + stenosis("lad", .25, "tight") + stenosis("rca", .3, "tight") + stenosis("cx", .35, "tight")
            + bars("b", 110, 1040, 520, [("Operation within hours", 80, "bad", "higher mortality"), ("Operation after some days", 40, "good", "lower")], gap=108, vmax=100))
wait = SVG("0 40 1000 830", pill("cl", 140, 140, "tab", "gold") + txt(200, 152, "clopidogrel, loading dose", anchor="start") + txt(110, 260, "Her platelets", anchor="start") + platelets("pl", 136, 320)
           + txt(110, 440, "Bleeding at surgery", anchor="start") + f'<rect x="110" y="462" width="780" height="50" rx="25" fill="{TRACK}"/><rect id="risk" x="110" y="462" width="780" height="50" rx="25" fill="{BAD}"/>'
           + span("hp", 122, 878, 610, "sky", "heparin and aspirin meanwhile", sw=24) + timeline("tl", 110, 740, 780, [(0, "today", ""), (.2, "1 day", ""), (1, "5 days", "")]))

save(50, "Clopidogrel before CABG", "50", [
 Q("The question. A woman is pain-free and stable after an ST elevation infarction. She was loaded with clopidogrel, and has severe three-vessel disease that cannot be stented. The best next step?",
   "STEMI, now **pain-free and stable** on heparin. A **loading dose of clopidogrel**. Severe 3-vessel disease, not suitable for PCI. EF 40%.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Wait five days, then proceed with surgery.",
   ["Wait 5 days and proceed with surgery", "Proceed with emergent surgery", "Wait 24 hours and proceed with surgery", "Continue medical management alone"], 0,
   "**Wait 5 days**, then proceed with surgery."),
 DIV,
 D("No emergency",
   "{s}Her infarction is complete: no pain, a stable circulation. {e}Operating in the first hours carries a higher mortality; it is kept for ongoing ischaemia or shock. {t}She still needs bypass surgery, only not today.",
   heart,
   [to("#laa", opacity=.25, dur=.01), beat("#vent", scale=.972, bpm=70), note("No pain, stable circulation.", "s"),
    *grow("b", 0, "e"), *grow("b", 1, "e", at=1.2), note("Three-vessel disease still needs surgery: not today.", "t")]),
 D("Five days for the platelets",
   "{c}Clopidogrel blocks her platelets for their whole life. {d}New ones arrive day by day, {f}and after five days bleeding and re-exploration are far less likely. {h}Heparin and aspirin cover the wait.",
   wait,
   [pulse("#cl", "c", times=2, note="Blocked for the platelet's whole life."),
    to("#tl-m", "d", x=780, dur=3.0), *renew("pl", [0, 1, 2, 3, 4], "d", gap=.6), to("#risk", "d", attr={"width": 210}, dur=3.0),
    note("After 5 days: far less bleeding.", "f"), drw("#hp", "h", dur=1.2), show("#hp-x", "h")]),
 WN("{a}Emergency surgery is for ongoing ischaemia or shock. {b}Twenty-four hours changes nothing in the platelets. {c}Medicines alone deny her the operation.",
    [W("a", 1, "For ongoing **ischaemia or shock**."), W("b", 2, "Platelets still **blocked**."), W("c", 3, "Denies a **life-prolonging** operation.")]),
 R("Take home. {a}Stable after an infarction: no emergency operation. {b}After clopidogrel, wait five days if surgery can wait. {answer}Wait five days, then operate.",
   [("a", "Stable after MI: **no emergency** surgery"), ("b", "Clopidogrel: **5 days** before elective CABG")],
   "**Wait 5 days**, then CABG"),
])
