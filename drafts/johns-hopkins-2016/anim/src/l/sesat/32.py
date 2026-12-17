from sb import *
from atlas import *
from propk import *
import aok
from aok import *

V = "150 0 680 1030"
base = lambda *ids: on(aorta(gut=True, kidneys=True), "ao-fet", "ao-fl-desc", "ao-fl-abd", *ids)
lac = lambda f: gauge("lac", 196, 560, 56, 200, "#A9690A", "lactate", f)
cath = '<path id="cath" d="%s" fill="none" stroke="#2D4E8A" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>' % (aok._rev(side(0, 1, 0, 10, (aok.BR["ill"][0],))) + " L" + side(3, 2.76, 0)[1:])
stent = '<g id="sst" opacity="0">' + tube(side(0, .62, 0, 6, (aok.BR["sma"][0],)), 17, "graft", cap="round") + '</g>'
d1 = SVG(V, base() + lac(.2))
d2 = SVG(V, base("ao-gut-isc") + lac(.85) + cath + stent)
legs = [beat("#ao-heart", scale=.96, bpm=88), flow("#f-ao-ilr", color="#D9584A", r=6, count=3, dur=1.2), flow("#f-ao-ill", color="#D9584A", r=6, count=3, dur=1.2)]

save(32, "Acidosis after repair of a dissection", "32", [
 Q("The question. After a frozen elephant trunk for type A dissection, a man who came in with abdominal pain stays acidotic, despite good haemodynamics and pulses in both femoral arteries. The best next step?",
   "Type A dissection; presented with **a cold left leg and abdominal pain**. Frozen elephant trunk done. Afterwards: **persistent acidosis**, good heart function, **pulses in both femoral arteries**.", ask="The best next step?"),
 A("The answer is {reveal}B. {state}Image the visceral vessels, by angiogram or intravascular ultrasound.",
   ["Initiate hemofiltration to clear the acidosis", "Obtain visceral vessel imaging by angiogram or intravascular ultrasound", "Perform fasciotomy on the left leg", "Volume resuscitation and bicarbonate until acidosis is corrected"], 1,
   "**Image the visceral vessels**: angiogram or intravascular ultrasound."),
 DIV,
 D("The legs are fed, the gut is not",
   "{r}The repair reopened the true channel, and both legs have pulses. {g}But a gut artery can still be fed by a collapsed channel. {a}The bowel starves silently, and lactic acid builds up.",
   d1,
   [*legs, flow("#f-ao-true", color="#D9584A", r=7, count=4, dur=2.4),
    pulse("#ao-fet", "r", times=2, note="The repair: both legs have pulses."),
    to("#ao-sma", "g", opacity=.35, dur=1.0, note="A gut artery fed by a collapsed channel."),
    to("#ao-gut-isc", "a", opacity=1, dur=1.6, note="The bowel starves; lactic acid builds up."), to("#lacf", "a", attr=gset(560, 200, .85), dur=2.0, at=.4)]),
 D("Look at the vessel, then open it",
   "{i}An angiogram or intravascular ultrasound shows which vessel is compromised. {s}Then it is opened, with a stent or a fenestration, {p}and the gut is perfused again. Delay is often fatal.",
   d2,
   [to("#ao-sma", opacity=.35, dur=.01), *legs,
    drw("#cath", "i", dur=1.6, note="Angiogram or intravascular ultrasound."), pulse("#ao-sma", "i", at=1.8, times=2),
    to("#sst", "s", opacity=1, dur=.8, note="It is opened: a stent or a fenestration."), to("#ao-sma", "s", opacity=1, dur=.8),
    to("#ao-gut-isc", "p", opacity=0, dur=1.6, note="The gut is perfused again."), flow("#f-ao-sma", "p", color="#D9584A", r=5, count=3, dur=1.2), to("#lacf", "p", attr=gset(560, 200, .2), dur=2.2, at=.4)]),
 WN("{a}Haemofiltration {d}and bicarbonate treat the number, not the cause. {c}A fasciotomy treats the leg, and the leg has a pulse.",
    [W("a", 0, "Treats the **number**, not the cause."), W("d", 3, "Treats the **number**, not the cause."), W("c", 2, "The leg **has a pulse**.")]),
 R("Take home. {a}Unexplained acidosis after dissection repair is mesenteric malperfusion until proven otherwise. {b}Find the vessel. {answer}Visceral imaging.",
   [("a", "Acidosis after dissection repair: **the gut**"), ("b", "Femoral pulses do **not** clear the viscera")],
   "**Visceral vessel imaging**"),
])
