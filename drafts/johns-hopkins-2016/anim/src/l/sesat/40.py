from sb import *
from atlas import *
from propk import *
from aok import *

tear = '<path id="tear" d="M486 147 L500 147" stroke="#5A1410" stroke-width="10" stroke-linecap="round" opacity="0"/>'
d1 = SVG("40 -80 920 860", chest_axial(adh=True) + cx_aneurysm() + tear
         + lab("l-st", 730, -20, "sternum", (556, 110)) + lab("l-an", 56, -20, "aneurysm", (420, 196), frm=(226, -30)))
d2 = SVG("190 0 800 1030", on(aorta(), "ao-an-asc", "ao-an-arch") + gauge("tg", 880, 330, 50, 300, "#C7392B", "", 1.0)
         + txt(905, 296, "37 °C", cls="big", ident="t37") + txt(905, 296, "18 °C", cls="big", ident="t18") + txt(905, 690, "arrest", cls="big", ident="t-arr")
         + lab("l-fem", 770, 960, ["femoral", "cannula"], AOP["feml"]))

save(40, "Bleeding at a redo sternotomy over an aneurysm", "40", [
 Q("The question. Redo sternotomy for an ascending and arch aneurysm; femoral lines are in. As the saw passes the posterior table, bright blood gushes and the pressure falls. The best next step?",
   "Redo sternotomy for a large **ascending and arch aneurysm**; femoral arterial and venous lines are in place. Entering the posterior table: **a gush of bright red blood, acute hypotension**.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Bypass and deep hypothermia first, then complete the sternotomy.",
   ["Complete the sternotomy to repair the source of bleeding", "Initiate CPB to deep hypothermia, then complete the sternotomy",
    "Initiate CPB, repair the bleeding source, then complete the sternotomy", "Suture repair the bleeding source, then complete the sternotomy"], 1,
   "**Bypass and deep hypothermia first**, then complete the sternotomy."),
 DIV,
 D("The saw has opened the aneurysm",
   "{a}The aneurysm lies against the back of the sternum, held there by scar. {s}The saw has opened it. {w}Spreading the bone, or reaching in to stitch, only tears the hole wider.",
   d1,
   [show("#l-st", "a"), show("#l-an", "a", at=.4), pulse("#cx-aa", "a", times=2, at=.6, note="The aneurysm is stuck behind the sternum."),
    to("#saw", "s", y=66, dur=1.1), to("#cx-bleed", "s", opacity=1, dur=.3, at=1.0), to("#tear", "s", opacity=1, dur=.2, at=1.0),
    flow("#f-cx-bleed", "s", color="#C7392B", r=8, count=5, dur=1.0, at=1.0, until="w", note="The saw has opened it: bright blood."),
    to("#tear", "w", attr={"d": "M450 152 L542 152"}, dur=1.8), flow("#f-cx-bleed", "w", color="#C7392B", r=10, count=9, dur=.8, note="Spreading or stitching tears it wider.")]),
 D("Bypass, cool, then open",
   "{f}So start bypass through the femoral lines; suckers return the shed blood. {c}Cool to deep hypothermia, {o}then complete the sternotomy. {x}If the aneurysm tears, stop the circulation and repair it in a still field.",
   d2,
   [beat("#ao-heart", scale=.96, bpm=84, until="x"), flow("#f-ao-out", color="#D9584A", r=7, count=3, dur=2.4, until="f"),
    show("#ao-can-fem", "f"), show("#l-fem", "f", at=.5), flow("#f-ao-fem", "f", color="#D9584A", r=7, count=5, dur=2.2, until="x", note="Bypass through the femoral lines."),
    to("#tgf", "c", attr=gset(330, 300, .45), fill="#3F7FD9", dur=2.2, note="Cool to deep hypothermia: 18 °C."), hide("#t37", "c", at=1.4), show("#t18", "c", at=1.6),
    note("Then complete the sternotomy.", "o"),
    show("#t-arr", "x"), to("#ao-heart", "x", opacity=.55, dur=.8, note="If it tears: stop the circulation, repair.")]),
 WN("{a}Completing the sternotomy first, {c}or repairing before cooling, {d}or stitching blindly through the bone, all risk a wider tear and fatal bleeding.",
    [W("a", 0, "Spreading the bone **widens the tear**."), W("c", 2, "The hole is **behind the bone**."), W("d", 3, "Blind stitches **tear it more**.")]),
 R("Take home. {a}Before a redo over an aneurysm, place femoral lines. {b}If it bleeds: bypass, cool, then open. {answer}Bypass and deep hypothermia first.",
   [("a", "Redo over an aneurysm: **femoral lines first**"), ("b", "Bleeding: **bypass, cool**, then open")],
   "**CPB to deep hypothermia**, then complete the sternotomy"),
])
