from sb import *
from atlas import *
from propk import *
from chestk import *

BL = (1, 2, 3); ids = lambda p: ", ".join(f"#pa-{p}{i}" for i in BL)
d1 = SVG(VB_CH, chest(veins=False) + pa_tree(BL) + lab("l-c", 160, 176, "old clot", (380, 499), frm=(300, 166)) + txt(566, 604, "55 mmHg", cls="big", ident="t-p"))
sweep = lambda i, x: f'<rect id="{i}" x="{x}" y="150" width="14" height="366" fill="#FBF9F4" opacity="0"/>'
d2 = SVG("0 0 1000 720", txt(270, 110, "ventilation", cls="big") + vq("v", 60, 150, .6) + sweep("sw1", 60) + txt(730, 110, "perfusion", cls="big") + vq("q", 520, 150, .6, BL, hide=True) + sweep("sw2", 520)
         + txt(500, 600, "mismatch: old clots", cls="big", ident="m1") + txt(500, 672, "then: catheterisation and angiography", ident="m2"))
def scan(i, cue): return [to(i, cue, opacity=.55, dur=.2), to(i, cue, x=406, dur=1.6, at=.2, ease="none"), to(i, cue, opacity=0, dur=.2, at=1.8)]

save(51, "Pulmonary hypertension after old emboli", "51", [
 Q("The question. Five years after a pulmonary embolism, a man on warfarin is breathless. Echo shows severe pulmonary hypertension. Creatinine is one point seven. The best next step?",
   "DVT with **pulmonary embolism 5 years ago**; on warfarin. Dyspnoea on mild activity. Echo: **mean pulmonary artery pressure 55 mmHg**, enlarged right ventricle. **Creatinine 1.7 mg/dL**.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Ventilation-perfusion scintigraphy.",
   ["Chest CT scan with contrast", "Pulmonary angiogram", "Right heart catheterization", "Ventilation-perfusion scintigraphy"], 3,
   "**A ventilation-perfusion scan** comes first."),
 DIV,
 D("Old clots that never dissolved",
   "{c}In a few patients the emboli never dissolve: they turn into scar that blocks the pulmonary arteries. {w}The lung beyond gets air but no blood, {p}and the pressure climbs.",
   d1,
   [beat("#ch-heart", scale=.97, bpm=80), *[flow(f"#f-pa{i}", color="#5B6EBA", r=5, count=2, dur=2.2, **({"until": "c"} if i in BL else {})) for i in range(6)],
    to(ids("clot"), "c", opacity=1, dur=1.2, note="Old clots turn to scar in the arteries."), to(ids("dead"), "c", opacity=.9, dur=1.2, at=.6), show("#l-c", "c", at=.8),
    to(ids("wedge"), "w", opacity=.85, dur=1.4, note="Air arrives, but no blood."),
    show("#t-p", "p"), pulse("#pa-main", "p", times=3, note="Pressure climbs in what remains.")]),
 D("Air everywhere, blood missing in wedges",
   "{v}The ventilation scan is even. {q}The perfusion scan shows wedge-shaped gaps: a mismatch. {n}A normal scan practically rules it out, with no contrast. {x}If positive, catheterisation and angiography follow, to plan endarterectomy.",
   d2,
   [*scan("#sw1", "v"), note("Ventilation: even.", "v"),
    *scan("#sw2", "q"), to("#q-def", "q", opacity=1, dur=1.0, at=1.6, note="Perfusion: wedge-shaped gaps."), show("#m1", "q", at=2.8),
    note("A normal scan rules it out. No contrast.", "n"),
    show("#m2", "x", note="If positive: catheter and angiogram.")]),
 WN("{a}CT angiography misses organised clots more often, and needs contrast with a poor kidney. {b}Angiography {c}and right heart catheterisation come after a positive scan.",
    [W("a", 0, "Less sensitive; **needs contrast**."), W("b", 1, "**After** a positive scan."), W("c", 2, "**After** a positive scan.")]),
 R("Take home. {a}Pulmonary hypertension after an embolism: look for chronic clots. {b}The screening test is the V/Q scan. {answer}Ventilation-perfusion scintigraphy.",
   [("a", "Pulmonary hypertension after emboli: **old clots?**"), ("b", "Screen with a **V/Q scan**; normal excludes it")],
   "**Ventilation-perfusion scintigraphy**"),
])
