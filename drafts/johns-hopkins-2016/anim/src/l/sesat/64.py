from sb import *
from atlas import *
from propk import *
from h4 import *
from parts import blob

HID = ["#h-sv", "#h-sec", "#h-pri", "#h-vsd"]; TUM = "#6A3F70"
mass = (f'<g id="mass"><path d="{blob(568, 356, 54)}" fill="#9A6A9E" stroke="#5E3A62" stroke-width="4"/><circle cx="552" cy="336" r="10" fill="#C59AC8" opacity=".7"/><circle cx="590" cy="374" r="13" fill="#5E3A62" opacity=".35"/>'
        '<circle cx="560" cy="384" r="7" fill="#5E3A62" opacity=".3"/></g>')
dots = "".join(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{TUM}"/>' for x, y in ((497, 326), (503, 340), (497, 354), (503, 368), (497, 382), (503, 394)))
names = txt(350, 356, "right atrium") + txt(700, 290, "left atrium") + lab("l-s", 410, 130, ["atrial", "septum"], (500, 258))
d1 = SVG("100 30 860 900", h4() + '<path id="shave" d="M512 310 L512 402" stroke="#FBF9F4" stroke-width="6" stroke-linecap="round"/>' + f'<g id="resid">{dots}</g>' + mass + names
         + txt(740, 120, "frozen section: sarcoma", ident="t-fs"))
spec = f'<g id="spec"><rect x="483" y="302" width="34" height="108" rx="4" fill="#E7A092" stroke="#A9574A" stroke-width="2.5"/>{dots}</g>'
patch = '<g id="patch"><rect x="485" y="298" width="30" height="116" rx="7" fill="#FBF9F4" stroke="#6F6A60" stroke-width="3"/><path d="M490 307 L510 307 M490 405 L510 405" stroke="#25282D" stroke-width="3" stroke-dasharray="3 5"/></g>'
d2 = SVG("100 30 860 900", h4() + hole("hx", 306, 406) + patch + spec + names + lab("l-p", 560, 340, ["pericardial", "patch"], (518, 356)) + txt(706, 150, "clear margins", anchor="start", ident="t-cm")
         + '<g id="t-ch">' + txt(110, 800, "then:", anchor="start") + txt(110, 840, "chemotherapy,", anchor="start") + txt(110, 880, "radiation", anchor="start") + '</g>')

save(64, "A sarcoma on the atrial septum", "64", [
 Q("The question. A left atrial mass is excised from the septum with only the endocardium beneath it. Frozen section shows a sarcoma. The best next step?",
   "A left atrial mass arising from the **atrial septum** is resected with the endocardium where it was attached. **Frozen section: sarcoma**.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Full-thickness resection of the septum, with a pericardial patch.",
   ["Closure and referral for cardiac transplantation", "Closure and referral for chemotherapy and radiation therapy", "Closure with subsequent serial echocardiograms",
    "Full-thickness resection of the atrial septum with pericardial patch closure"], 3,
   "**Full-thickness resection of the septum**, closed with pericardium."),
 DIV,
 D("A shave is not enough",
   "{m}The mass was shaved off the septum with only the endocardium beneath it. {s}The frozen section says sarcoma, {r}so tumour still lies within the septum: closing now means certain recurrence.",
   d1,
   [to("#mass", "m", x=170, y=-200, opacity=0, dur=1.6, at=1.4), show("#shave", "m", at=2.4, note="Shaved off with the endocardium only."),
    show("#t-fs", "s", note="Frozen section: sarcoma."), show("#resid", "r"), pulse("#resid", "r", times=3, at=.4, note="Tumour is left inside the septum.")],
   hidden=HID),
 D("Take the whole thickness",
   "{c}The whole thickness of the septum is cut out around the tumour bed, with clear margins, {p}and the defect is closed with a patch of pericardium. {k}Complete resection decides survival; chemotherapy and radiation follow.",
   d2,
   [show("#hx", "c", at=1.0), to("#spec", "c", x=170, y=-215, dur=1.6, at=1.0, note="The full thickness, with clear margins."), show("#t-cm", "c", at=2.4),
    show("#patch", "p", note="Closed with a patch of pericardium."), show("#l-p", "p", at=.5),
    show("#t-ch", "k", note="Complete resection decides survival.")],
   hidden=HID),
 WN("{a}Transplantation is not first-line for a resectable sarcoma. {b}Chemotherapy and radiation are added after resection, not instead of it. {c}Watching with echocardiograms waits for a certain recurrence.",
    [W("a", 0, "Not first-line for a **resectable** tumour."), W("b", 1, "**After** resection, not instead of it."), W("c", 2, "Waits for a **certain recurrence**.")]),
 R("Take home. {a}A cardiac sarcoma needs negative margins. {b}A shave leaves tumour behind. {answer}Full-thickness resection of the septum, with a pericardial patch.",
   [("a", "Cardiac sarcoma: **negative margins**"), ("b", "A shave **leaves tumour** behind")],
   "**Full-thickness septal resection** and pericardial patch"),
])
