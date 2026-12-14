from sb import *
from atlas import *
from propk import *
import ecgk

X0, WD = 150, 700; TX = lambda m: X0 + WD * m / 90
drop = lambda i, x, y, col: f'<path id="{i}" d="M{x:.0f} {y - 26} C{x + 17:.0f} {y - 4} {x + 19:.0f} {y + 8} {x:.0f} {y + 18} C{x - 19:.0f} {y + 8} {x - 17:.0f} {y - 4} {x:.0f} {y - 26} Z" fill="{col}" stroke="#25282D" stroke-width="3" opacity="0"/>'
ticks = [(0, "", "0"), (20 / 90, "", "20"), (40 / 90, "", "40"), (60 / 90, "", "60"), (80 / 90, "", "80 min")]
dose = SVG("0 0 1000 860", txt(110, 110, "Blood cardioplegia", anchor="start", cls="big") + timeline("tb", X0, 250, WD, ticks) + "".join(drop(f"b{k}", TX(20 * k), 196, "#C7392B") for k in range(5))
           + txt(110, 450, "Del Nido", anchor="start", cls="big") + timeline("tn", X0, 590, WD, ticks) + span("sn", X0 + 8, TX(72), 590, col="good", sw=22) + drop("n0", TX(0), 536, "#2E7D66")
           + txt(110, 760, "Lidocaine and magnesium:", anchor="start", ident="r1") + txt(110, 810, "a steady membrane, less calcium entry", anchor="start", ident="r2"))
E = dict(x=60, w=880, secs=3.6); YA, YB, H = 190, 560, 210
zap = '<path id="zap" d="M880 92 L846 146 L872 146 L850 186 L912 130 L884 130 L904 92 Z" fill="#E3A33B" stroke="#25282D" stroke-width="3" stroke-linejoin="round" opacity="0"/>'
restart = SVG("0 0 1000 860", txt(64, YA - 22, "After blood cardioplegia", anchor="start") + ecgk.strip("vf", "e1", y=YA, h=H, **E)
              + txt(64, YB - 22, "After del Nido", anchor="start") + ecgk.strip("asystole", "e2", y=YB, h=H, **E) + zap)

save(36, "Del Nido cardioplegia", "36", [
 Q("The question. Compared with standard blood cardioplegia, and besides its longer interval between doses, the main advantage of del Nido cardioplegia is a lower what?",
   "**Del Nido cardioplegia** versus standard blood cardioplegia in adults. Besides a **longer time between doses**:", ask="Its principal advantage is a lower:"),
 A("The answer is {reveal}B. {state}A lower requirement for defibrillation.",
   ["Incidence of peri-operative myocardial infarction", "Requirement for defibrillation", "Requirement for inotropic support", "Requirement for peri-operative blood transfusion"], 1,
   "**A lower need for defibrillation**."),
 DIV,
 D("One long dose",
   "{s}Standard blood cardioplegia is repeated about every twenty minutes. {n}A single dose of del Nido protects for an hour or more. {l}Its lidocaine and magnesium steady the cell membrane and limit calcium entry.",
   dose,
   [to("#b0", "s", opacity=1, dur=.3, note="Blood cardioplegia: about every 20 minutes."),
    to("#tb-m", "s", x=WD * 80 / 90, dur=3.2, ease="none"), to("#b1", "s", opacity=1, dur=.3, at=.8), to("#b2", "s", opacity=1, dur=.3, at=1.6), to("#b3", "s", opacity=1, dur=.3, at=2.4), to("#b4", "s", opacity=1, dur=.3, at=3.2),
    to("#n0", "n", opacity=1, dur=.3), drw("#sn", "n", dur=2.4, at=.3, note="Del Nido: one dose, an hour or more."), to("#tn-m", "n", x=WD * 72 / 90, dur=2.4, at=.3, ease="none"),
    show("#r1", "l"), show("#r2", "l", at=.5, note="Lidocaine and magnesium steady the cell.")]),
 D("The heart restarts by itself",
   "{c}When the clamp comes off, a heart may fibrillate and need a shock. {d}After del Nido it more often returns to an organised rhythm by itself. {e}Infarction, inotropes and transfusion are the same.",
   restart,
   [note("The clamp comes off: fibrillation.", "c"),
    to("#zap", "c", opacity=1, dur=.15, at=2.2), to("#zap", "c", opacity=0, dur=.4, at=2.9),
    to("#e1", "c", attr={"d": ecgk.ecg("sinus", y=YA + .62 * H, rate=70, **E)}, dur=.5, at=2.6, note="A shock restores the rhythm."),
    to("#e2", "d", attr={"d": ecgk.ecg("sinus", y=YB + .62 * H, rate=70, **E)}, dur=1.2, note="An organised rhythm returns by itself."),
    note("Infarction, inotropes, transfusion: equal.", "e")]),
 WN("{a}Perioperative infarction, {c}inotropic support {d}and transfusion were no different in the studies.",
    [W("a", 0, "**No difference** in the studies."), W("c", 2, "**No difference** in the studies."), W("d", 3, "**No difference** in the studies.")]),
 R("Take home. {a}Del Nido: one dose for about an hour, {b}and a heart that restarts without a shock. {answer}Less defibrillation.",
   [("a", "Del Nido: **one dose**, an hour or more"), ("b", "Lidocaine and magnesium: **a quiet restart**")],
   "**Lower requirement for defibrillation**"),
])
