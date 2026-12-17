from sb import *
from atlas import *
from propk import *

SX, SW = 140, 720
syr = ('<rect x="330" y="124" width="230" height="52" rx="8" fill="#F4F1EA" stroke="#25282D" stroke-width="4"/><rect id="plg" x="360" y="130" width="192" height="40" fill="#7FBF9A"/>'
       '<path d="M560 150 L640 150" stroke="#4E545B" stroke-width="5" stroke-linecap="round"/>'
       '<g id="rod"><rect x="348" y="128" width="12" height="44" rx="3" fill="#25282D"/><path d="M348 150 L133 150 M133 122 L133 178" stroke="#25282D" stroke-width="7" stroke-linecap="round" fill="none"/></g>')
d1 = SVG("0 0 1000 720", syr + txt(500, 70, "heparin 450 IU/kg", cls="big") + txt(500, 330, "activated clotting time, seconds")
         + scale("sc", SX, 520, SW, [(0, .6, "bad", "too low for bypass"), (.6, 1, "good", "480 or more")], [(.375, "300"), (.6, "480")], start=.15)
         + f'<circle id="exp" cx="{SX + .8 * SW:.0f}" cy="520" r="24" fill="none" stroke="#FBF9F4" stroke-width="6" stroke-dasharray="8 6" opacity="0"/>' + txt(SX + .8 * SW, 440, "expected", ident="t-exp")
         + txt(SX + .375 * SW, 420, "measured", ident="t-ms"))
row = lambda i, y, t: (f'<g id="r{i}"><circle cx="110" cy="{y}" r="34" fill="#25282D"/><text x="110" y="{y + 15}" text-anchor="middle" class="big" style="fill:#FBF9F4">{i}</text>' + txt(170, y + 15, t, cls="big", anchor="start") + '</g>')
mech = ('<g id="at"><ellipse cx="470" cy="620" rx="52" ry="38" fill="#7F92D6" stroke="#3F4D94" stroke-width="4"/>' + txt(470, 720, "antithrombin") + '</g>'
        '<g id="hep"><path d="M150 620 q14 -24 28 0 t28 0 t28 0 t28 0" fill="none" stroke="#2E7D66" stroke-width="11" stroke-linecap="round"/>' + txt(206, 570, "heparin") + '</g>'
        '<g id="thr"><circle cx="800" cy="620" r="46" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/><path d="M800 620 L750 594 L750 646 Z" fill="#F3F0EA"/>' + txt(800, 720, "thrombin") + '</g>'
        '<path id="thr-x" d="M768 588 L832 652 M832 588 L768 652" stroke="#25282D" stroke-width="10" stroke-linecap="round"/>')
d2 = SVG("0 0 1000 780", row(1, 110, "Recheck the ACT") + row(2, 240, "Still low: more heparin") + row(3, 370, "Still low: antithrombin") + mech)

save(54, "A low ACT after a full dose of heparin", "54", [
 Q("The question. During coronary surgery, four hundred and fifty units per kilo of heparin are given. Before cannulation the ACT is only three hundred seconds. The best next step?",
   "CABG; **450 IU/kg of unfractionated heparin** given after sternotomy. Before cannulation the **ACT is 300 seconds**.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Recheck the ACT.",
   ["Give additional 150 IU/kg of unfractionated heparin", "Give fresh frozen plasma and recheck ACT", "Proceed with CABG", "Recheck ACT"], 3,
   "**Recheck the ACT** first."),
 DIV,
 D("An ACT that does not fit",
   "{h}A full dose of heparin {e}should take the ACT above four hundred and eighty seconds. {m}Three hundred does not fit: first make sure the value is real.",
   d1,
   [to("#plg", "h", attr={"x": 540, "width": 12}, dur=1.4), to("#rod", "h", x=180, dur=1.4, note="A full dose of heparin."),
    to("#exp", "e", opacity=1, dur=.5), show("#t-exp", "e", note="Expected: above 480 seconds."),
    to("#sc-m", "m", x=.375 * SW, dur=1.6), show("#t-ms", "m", at=1.2), note("300 does not fit: is the value real?", "m")]),
 D("Recheck, then heparin, then antithrombin",
   "{a}First, repeat the ACT on a fresh sample. {b}If it is truly low, give more heparin. {c}If it still does not rise, suspect heparin resistance: heparin works only through antithrombin, {d}so give antithrombin or plasma.",
   d2,
   [show("#r1", "a", note="First: repeat it on a fresh sample."), show("#r2", "b", note="Truly low: give more heparin."),
    show("#r3", "c"), show("#hep", "c", at=.3), show("#thr", "c", at=.3), to("#hep", "c", x=480, dur=1.4, at=1.2), to("#hep", "c", x=0, dur=1.0, at=3.0, note="Heparin alone cannot block thrombin."),
    show("#at", "d"), to("#hep", "d", x=264, dur=.9, at=.5), to("#hep", "d", x=494, dur=1.2, at=1.6), to("#at", "d", x=230, dur=1.2, at=1.6),
    to("#thr circle", "d", fill="#BBB5A9", dur=.5, at=2.8), show("#thr-x", "d", at=2.8), note("With antithrombin, thrombin is blocked.", "d")]),
 WN("{a}More heparin before confirming the value risks overdose. {b}Plasma is for proven heparin resistance. {c}Going on bypass with an ACT of three hundred risks clot in the circuit.",
    [W("a", 0, "Confirm the value **first**."), W("b", 1, "Only for proven **heparin resistance**."), W("c", 2, "**Clot** in the circuit.")]),
 R("Take home. {a}An ACT that does not fit the dose: check it again. {b}Then heparin, then antithrombin. {answer}Recheck the ACT.",
   [("a", "An ACT that does not fit: **repeat it**"), ("b", "Then **more heparin**, then **antithrombin**")],
   "**Recheck the ACT**"),
])
