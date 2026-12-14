from sb import *
from atlas import *
from propk import *
import aok
from aok import on, aorta

COLD = "#2F7FB8"; RED = "#D9584A"
fp = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="none"/>'
def specks(i, x, y):
    dk = lambda a, b, r: f'<circle cx="{a}" cy="{b}" r="{r}" fill="#3B2A20"/>'
    air = lambda a, b, r: f'<circle cx="{a}" cy="{b}" r="{r}" fill="#FFFFFF" stroke="#3B2A20" stroke-width="2"/>'
    return f'<g id="{i}">' + dk(x - 5, y, 5) + air(x + 5, y + 16, 5) + dk(x + 4, y - 18, 4) + air(x - 4, y + 32, 4.5) + '</g>'
flush = fp("f-bkr", "M462 66 C462 118 465 141 457 181 L471 265 L446 294") + fp("f-bkl", "M535 66 L533 243 L506 262")
labs = lab("l-svc", 222, 300, "SVC", (318, 320), size="s", frm=(272, 292)) + lab("l-br", 590, 62, "brain", size="s")
base = on(aorta(brain=True), "ao-svc", "ao-can-rcp")
d1 = SVG(aok.VB_ARCH, base + flush + specks("dbR", 462, 118) + specks("dbL", 534, 128) + labs + lab("l-arch", 506, 332, ["open", "arch"], (506, 262), size="s"))
d2 = SVG(aok.VB_ARCH, base + labs)

save(97, "Retrograde cerebral perfusion", "97", [
 Q("The question. In arch surgery under deep hypothermic circulatory arrest, what is the principal benefit of retrograde cerebral perfusion over selective antegrade perfusion?",
   "Arch surgery under deep hypothermic circulatory arrest. **Retrograde cerebral perfusion** compared with selective **antegrade** perfusion.", ask="Its principal benefit?"),
 A("The answer is {reveal}D. {state}It flushes debris and air out of the brain's arteries.",
   ["Improved nutrient delivery to the brain", "Improved safety of warmer core temperatures", "Reduced surgical complexity", "Removal of debris and air from the cerebral circulation"], 3,
   "**Flushes debris and air** out of the brain's arteries."),
 DIV,
 D("Backwards through the brain",
   "{c}Cold blood is pumped into the superior vena cava, and runs up the veins to the brain. {b}It passes backwards through the brain, {o}and comes out of the arch vessels into the open arch, carrying debris and air.",
   d1,
   [flow("#f-ao-rcp", color=COLD, r=6, count=4, dur=2.6),
    pulse("#ao-can-rcp", "c", times=2, note="Cold blood into the superior vena cava,"),
    pulse("#ao-brain", "b", times=2, note="backwards through the brain,"),
    cam(None, "o", view="330 20 440 397"),
    flow("#f-bkr", "o", color=COLD, r=5, count=3, dur=2.2), flow("#f-bkl", "o", color=COLD, r=5, count=3, dur=2.0),
    to("#dbR", "o", x=10, y=150, dur=2.8, ease="none", at=.6), to("#dbL", "o", x=-4, y=118, dur=2.6, ease="none", at=.9),
    show("#l-arch", "o", note="and out into the open arch, with debris.")]),
 D("Washing is not feeding",
   "{r}But little of that flow reaches the capillaries: it feeds the brain poorly. {d}So it depends on deep hypothermia and a short arrest. {a}Antegrade perfusion, up the carotid arteries, {f}feeds the brain well, and allows warmer temperatures.",
   d2,
   [cam(), flow("#f-ao-rcp", color=COLD, r=6, count=4, dur=2.6, until="a"),
    to("#ao-brain-isc", "r", opacity=.6, dur=1.6, note="Little reaches the capillaries."),
    note("So: deep hypothermia, and a short arrest.", "d"),
    hide("#ao-can-rcp", "a"), show("#ao-acp", "a"),
    flow("#f-ao-rcc", "a", color=RED, r=6, count=3, dur=1.6), flow("#f-ao-lcc", "a", color=RED, r=6, count=3, dur=1.6, note="Antegrade: up the carotid arteries."),
    to("#ao-brain-isc", "f", opacity=0, dur=1.4, note="It feeds the brain; warmer is safe.")]),
 WN("{a}Nutrient delivery {b}and safety at warmer temperatures belong to antegrade perfusion. {c}Retrograde is simple to set up, but that is not its main benefit.",
    [W("a", 0, "That is **antegrade** perfusion's strength."), W("b", 1, "Warmer is safe with **antegrade** flow."), W("c", 2, "True, but **not the main benefit**.")]),
 R("Take home. {a}Retrograde cerebral perfusion washes the arteries clean; {b}antegrade perfusion feeds the brain. {answer}Removal of debris and air.",
   [("a", "Retrograde: **washes the arteries clean**"), ("b", "Antegrade: **feeds the brain**")],
   "**Removal of debris and air**"),
])
