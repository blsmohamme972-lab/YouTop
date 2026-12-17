from sb import *
from atlas import *
from propk import *
from chestk import *

base = lambda: chest(veins=False, dia=True)
BR_ = lambda **k: loop("#ch-dia-r", attr={"d": dome_d("r", 730)}, dur=1.7, **k)
d1 = SVG("150 130 800 680", base() + lab("l-n", 800, 250, ["phrenic", "nerve"], (604, 372)) + lab("l-d", 806, 540, ["left", "dome"], (730, 604)))
d2 = SVG("150 130 800 800", base().replace(dome_d("l"), dome_d("l", 590)) + '<rect x="120" y="812" width="860" height="44" fill="#F3F0EA"/>'
         + timeline("tl", 250, 882, 560, [(0, "", "day 1"), (.5, "", "weeks"), (1, "", "months")]))

save(28, "A raised hemidiaphragm after bypass surgery", "28", [
 Q("The question. One day after bypass grafting with both mammary arteries, the chest film shows a raised left hemidiaphragm. Saturation is ninety-four percent, with mild breathlessness on walking. The best next step?",
   "CABG x3 with **both internal mammary arteries**. Day 1 chest X-ray: **raised left hemidiaphragm**. **SpO2 94%** on 2 L; mild-to-moderate dyspnea when walking.", ask="The best next step?"),
 A("The answer is {reveal}A. {state}Enhanced pulmonary care and toilet.",
   ["Enhanced pulmonary care and toilet", "Fiberoptic bronchoscopy", "Left hemi-diaphragm plication", "Ultrasound-guided drainage of left pleural effusion"], 0,
   "**Enhanced pulmonary care** and toilet."),
 DIV,
 D("A nerve that stopped working",
   "{n}The phrenic nerve runs over the pericardium to the diaphragm. {i}Harvesting the mammary artery, or cold slush around the heart, can stun it. {r}The paralysed half rises, and the lung above it is squeezed.",
   d1,
   [BR_(), loop("#ch-dia-l", attr={"d": dome_d("l", 730)}, dur=1.7, until="r"),
    pulse("#ch-phr-l", "n", times=2, note="The phrenic nerve lies on the pericardium."), show("#l-n", "n"),
    to("#ch-cold", "i", opacity=.5, dur=1.0, note="Mammary harvest or cold slush can stun it."), to("#ch-phr-l", "i", opacity=.3, dur=1.2, at=1.0),
    to("#ch-dia-l", "r", attr={"d": dome_d("l", 590)}, dur=1.8, note="The paralysed half rises."), show("#l-d", "r", at=1.0)]),
 D("It recovers by itself",
   "{p}Most of these injuries recover within weeks to months. {c}Meanwhile: deep breathing, coughing, an incentive spirometer and walking keep the lung open, {d}and the dome comes down again.",
   d2,
   [to("#ch-phr-l", opacity=.3, dur=.01), BR_(),
    to("#tl-m", "p", x=280, dur=2.0, note="Most recover within weeks to months."),
    note("Breathing, coughing, spirometry, walking.", "c"),
    to("#tl-m", "d", x=560, dur=1.6), to("#ch-phr-l", "d", opacity=1, dur=1.4), to("#ch-dia-l", "d", attr={"d": dome_d("l", 706)}, dur=1.8, note="The dome comes down again.")]),
 WN("{b}Bronchoscopy is for a collapsed lobe that will not clear. {c}Plication is for paralysis that persists for months. {d}And there is no effusion to drain.",
    [W("b", 1, "For a lobe that **will not clear**."), W("c", 2, "Only if it **persists** for months."), W("d", 3, "A raised dome, **not fluid**.")]),
 R("Take home. {a}A raised hemidiaphragm after bypass surgery is a stunned phrenic nerve. {b}Most recover. {answer}Enhanced pulmonary care.",
   [("a", "Raised hemidiaphragm after CABG: **phrenic nerve**"), ("b", "Most **recover** in weeks to months")],
   "**Enhanced pulmonary care and toilet**"),
])
