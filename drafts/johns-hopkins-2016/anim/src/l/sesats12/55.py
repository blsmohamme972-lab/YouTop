from sb import *
from atlas import *
from cabgk import *
from propk import *
from lax import *

W_ = 780
marks = ('<g id="m-hole"><ellipse cx="674.5" cy="606" rx="36" ry="17" fill="none" stroke="#1D2433" stroke-width="4" stroke-dasharray="7 5"/></g>'
         '<g id="m-neck"><path d="M656 574 L656 592 M693 574 L693 592 M656 583 L693 583" fill="none" stroke="#1D2433" stroke-width="4" stroke-linecap="round"/></g>')
frac = (f'<g id="fr">' + txt(250, 1012, "One stroke", anchor="start") + f'<rect x="250" y="1030" width="336" height="44" rx="10" fill="{GOOD}"/><rect x="586" y="1030" width="274" height="44" rx="10" fill="{BAD}"/>'
        + txt(418, 1118, "forward") + txt(723, 1118, "backward") + '</g>')
meas = SVG("150 20 810 1120", lax("tethered", "open", "dilated", "big", sys=True, jet="mr") + marks + lx_names(la=None) + frac)
def row(i, y, name, tick, f, val):
    return (txt(110, y - 62, name, anchor="start") + scale(f"s{i}", 110, y, W_, [(0, .667, "good", ""), (.667, 1, "bad", "")], [(.667, tick)]) + txt(110 + f * W_, y + 72, val, ident=f"v{i}"))
cut = SVG("0 0 1000 1000", row(0, 170, "Orifice area", "severe: 0.4 cm²", .8, "0.48") + row(1, 400, "Vena contracta", "severe: 0.7 cm", .219, "0.23")
          + row(2, 630, "Regurgitant volume", "severe: 60 mL", .278, "25") + row(3, 860, "Regurgitant fraction", "severe: 50%", .387, "29%"))

save(55, "How severe is the regurgitation?", "55", [
 Q("The question. A man with an old infarction and a poor ventricle has severe mitral regurgitation. Which echo finding indicates the need to consider valve replacement at bypass surgery?",
   "Old MI, angina, EF 30-40%, **severe mitral regurgitation**. Which echo finding means: **consider mitral valve replacement** at CABG?", ask="Which finding?"),
 A("The answer is {reveal}D. {state}An effective regurgitant orifice area of zero point four eight square centimetres.",
   ["Vena contracta width of 0.23 cm", "Regurgitant volume of 25 mL/beat", "Regurgitant fraction of 29%", "Effective regurgitant orifice area of 0.48 cm2"], 3,
   "**An orifice area of 0.48 cm²**: severe regurgitation."),
 DIV,
 D("Four ways to measure a leak",
   "{o}The orifice area is the size of the hole. {v}The vena contracta is the jet's narrowest neck. {r}The regurgitant volume is the blood going back each beat, {f}and the fraction is its share of the stroke.",
   meas,
   [cam(None, "o", view="535 430 280 387", dur=1.2), show("#m-hole", "o", note="Orifice area: the size of the hole."),
    hide("#m-hole", "v", dur=.3), show("#m-neck", "v", note="Vena contracta: the jet's narrowest neck."),
    hide("#m-neck", "r", dur=.3), cam(None, "r", dur=1.0), pulse("#lx-jet-mr", "r", times=2, note="Regurgitant volume: blood sent back per beat."),
    flow("#f-lx-mr", "r", color="#C7392B", r=8, count=4, dur=.9),
    show("#fr", "f", note="Regurgitant fraction: its share of the stroke."), flow("#f-lx-out", "f", color="#D9584A", r=8, count=4, dur=1.2)]),
 D("Where severe begins",
   "{e}Severe begins at zero point four square centimetres. {m}His orifice is larger. {o}The other three values are mild. {c}With so large a leak in a poor ventricle, a ring often fails.",
   cut,
   [pulse("#s0", "e", times=1, note="Severe: an orifice of 0.4 cm² or more."), to("#s0-m", "m", x=.8 * W_, dur=1.2), show("#v0", "m", at=1.0),
    to("#s1-m", "o", x=.219 * W_, dur=1.0), show("#v1", "o", at=.8), to("#s2-m", "o", x=.278 * W_, dur=1.0, at=.5), show("#v2", "o", at=1.3),
    to("#s3-m", "o", x=.387 * W_, dur=1.0, at=1.0), show("#v3", "o", at=1.8), note("A large leak, a poor ventricle: a ring often fails.", "c")]),
 WN("{a}For the vena contracta, severe is zero point seven centimetres. {b}For the volume, sixty millilitres. {c}For the fraction, fifty percent.",
    [W("a", 0, "Mild; severe is **0.7 cm**."), W("b", 1, "Mild; severe is **60 mL**."), W("c", 2, "Mild; severe is **50%**.")]),
 R("Take home. {a}A severe leak has an orifice of zero point four or more. {b}Severe and ischaemic at bypass surgery, consider replacement. {answer}An orifice area of zero point four eight.",
   [("a", "Severe MR: EROA **0.4 cm²**, volume **60 mL**, fraction **50%**"), ("b", "Severe ischaemic MR at CABG: **consider replacement**")],
   "**EROA 0.48 cm²**"),
])
