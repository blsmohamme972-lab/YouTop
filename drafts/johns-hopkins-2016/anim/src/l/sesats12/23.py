from sb import *
from atlas import *
from propk import *
from rightk import *

small, big = plume_d((338, 562), (326, 520), (306, 468), 13), plume_d((338, 562), (324, 500), (282, 404), 28)
left = SVG(VB_R, heart() + '<path id="tr" d="%s" fill="#4C5FB8" opacity=".8"/>' % small + lab("l-an", 112, 812, ["tricuspid", "annulus"], RP["ann"]))
row = lambda i, y, t: f'<g id="r{i}"><circle cx="126" cy="{y - 12}" r="12" fill="{AMB}"/>' + txt(154, y, t, anchor="start") + '</g>'
pred = SVG("0 0 1000 900", txt(110, 110, "Tricuspid regurgitation before surgery", anchor="start")
           + scale("tg", 110, 230, 780, [(0, .375, "good", "mild or less"), (.375, 1, "bad", "more than mild")], [(0, "0"), (.25, "1+"), (.5, "2+"), (.75, "3+"), (1, "4+")])
           + txt(110, 470, "These add to it:", anchor="start", ident="t-a") + row(0, 540, "Atrial fibrillation") + row(1, 610, "A dilated annulus") + row(2, 680, "Older age") + row(3, 750, "Rheumatic disease")
           + txt(110, 850, "More than mild: repair it now.", anchor="start", cls="big", ident="t-r"))

save(23, "The tricuspid valve left alone", "23", [
 Q("The question. A woman having mitral surgery also has mild to moderate tricuspid regurgitation. If the tricuspid valve is not repaired, which is a risk factor for progression of its regurgitation?",
   "Severe mitral regurgitation, atrial fibrillation, four-chamber enlargement. **Tricuspid regurgitation 1-2+**, moderate pulmonary hypertension. **If the tricuspid valve is not repaired** at mitral surgery:", ask="A risk factor for progression of tricuspid regurgitation?"),
 A("The answer is {reveal}D. {state}The degree of tricuspid regurgitation before the operation.",
   ["Younger age", "Non-rheumatic changes of tricuspid valve", "Pulmonary hypertension", "Degree of preoperative TR"], 3,
   "**The degree of preoperative tricuspid regurgitation**."),
 DIV,
 D("A leak from a stretched ring",
   "{f}Functional tricuspid regurgitation comes from a stretched annulus; the leaflets are normal. {l}Left alone at mitral surgery, it often does not regress, {g}and over the years it can grow.",
   left,
   [loop("#tr", opacity=.12, dur=.45), pulse("#l-an", "f", times=2, note="A stretched annulus; normal leaflets."),
    note("Left alone, it often does not regress.", "l"),
    to("#tr", "g", attr={"d": big}, dur=2.4, note="Over the years it can grow.")]),
 D("What predicts progression",
   "{p}The leak already present is the most consistent predictor. {a}Atrial fibrillation, a dilated annulus, older age and rheumatic disease add to it. {r}So more than mild regurgitation is repaired at the same operation.",
   pred,
   [to("#tg-m", "p", x=.375 * 780, dur=1.4, note="The leak already there predicts best."),
    show("#t-a", "a"), show("#r0", "a", at=.3), show("#r1", "a", at=1.1), show("#r2", "a", at=1.9), show("#r3", "a", at=2.7),
    show("#t-r", "r", note="Repair it at the same operation.")]),
 WN("{a}Younger age {b}and a non-rheumatic valve protect; they are not risks. {c}Pulmonary hypertension usually falls once the mitral valve is corrected.",
    [W("a", 0, "Younger age **protects**."), W("b", 1, "A non-rheumatic valve **protects**."), W("c", 2, "Usually **falls** after mitral surgery.")]),
 R("Take home. {a}Tricuspid regurgitation left behind can progress. {b}The more there is, the more it grows. {answer}The degree of preoperative regurgitation.",
   [("a", "Tricuspid regurgitation left behind **can progress**"), ("b", "More than mild, or a wide annulus: **repair it**")],
   "**Degree of preoperative TR**"),
])
