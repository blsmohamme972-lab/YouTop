from sb import *
from atlas import *
from propk import *
import math

RED = "#D9584A"; COLD = "#2F7FB8"; F = lambda T: (T - 10) / 30
def eeg(kind, x0, x1, y, n=180):
    pts = []
    for i in range(n + 1):
        t = i / n; x = x0 + (x1 - x0) * t
        if kind == "awake": v = 15 * math.sin(t * 150) + 10 * math.sin(t * 97 + 1) + 7 * math.sin(t * 233 + 2)
        elif kind == "slow": v = 32 * math.sin(t * 40) + 13 * math.sin(t * 63 + 1)
        elif kind == "burst": v = max(0.0, math.sin(t * 15.7 - .6)) ** 8 * (44 * math.sin(t * 130) + 16 * math.sin(t * 81))
        else: v = 1.0 * math.sin(t * 60)
        pts.append(f"{x:.1f} {y - v:.1f}")
    return "M" + " L".join(pts)
paper = lambda y, h: f'<rect x="50" y="{y}" width="640" height="{h}" rx="14" fill="#FBF9F4" stroke="#B9B4A8" stroke-width="3"/>'
trace = lambda i, d: f'<path id="{i}" d="{d}" fill="none" stroke="#25282D" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
def thermo(i, y, h, T, col, marks):
    ty = lambda t: y + 6 + (h - 12) * (1 - F(t))
    return gauge(i, 760, y, 64, h, col, "", F(T)) + "".join(f'<path d="M828 {ty(t):.0f} L846 {ty(t):.0f}" stroke="{GREY}" stroke-width="5" stroke-linecap="round"/>' + txt(856, ty(t) + 12, f"{t}°", anchor="start") for t in marks) + txt(792, y - 22, "°C")
E1 = lambda k: eeg(k, 70, 670, 240)
d1 = SVG("0 40 960 540", txt(50, 92, "EEG", anchor="start") + paper(110, 260) + trace("eeg", E1("awake")) + txt(50, 432, "brain oxygen use", anchor="start")
         + '<rect x="50" y="450" width="640" height="46" rx="10" fill="#EAE5DA"/><rect id="oxbar" x="50" y="450" width="640" height="46" rx="10" fill="#C0483A"/>'
         + thermo("tmp", 110, 430, 37, RED, (37, 28, 18)))
d2 = SVG("0 40 960 560", txt(50, 104, "patient A at 18 °C", anchor="start") + paper(120, 170) + trace("eegA", eeg("flat", 70, 670, 205))
         + txt(50, 364, "patient B at 18 °C", anchor="start") + paper(380, 170) + trace("eegB", eeg("slow", 70, 670, 465))
         + thermo("tmq", 110, 330, 18, COLD, (37, 18)) + __import__("parts").clock(800, 520, 60, "", 300, "clk"))

save(104, "How cold is cold enough", "104", [
 Q("The question. A man is cooled for a pulmonary thromboendarterectomy under deep hypothermic circulatory arrest. What best ensures that his brain's oxygen consumption is at its lowest?",
   "Pulmonary thromboendarterectomy under **deep hypothermic circulatory arrest**. How to be sure the **cerebral metabolic rate** is minimal: cool the patient...", ask="Cool the patient..."),
 A("The answer is {reveal}C. {state}Cool until the EEG shows electrocerebral silence.",
   ["For at least 50 minutes before circulatory arrest", "To a nasopharyngeal temperature of 18 °C", "Until the EEG shows electrocerebral inactivity",
    "Until near-infrared spectroscopy shows a 50% fall in cerebral oxygenation"], 2,
   "Until the **EEG is silent**."),
 DIV,
 D("Cooling quiets the brain",
   "{c}As the brain cools, its metabolism falls, {s}and the EEG slows. {b}Then come bursts separated by silence, {f}and finally a flat trace: electrocerebral inactivity. With no electrical work left, oxygen consumption is at its lowest.",
   d1,
   [to("#tmpf", "c", attr=gset(110, 430, F(30)), dur=2.0), to("#oxbar", "c", attr={"width": 430}, dur=2.0, note="Cooling: the brain's metabolism falls,"),
    to("#eeg", "s", attr={"d": E1("slow")}, dur=1.2, note="and the EEG slows."),
    to("#tmpf", "b", attr=gset(110, 430, F(22)), dur=1.6), to("#oxbar", "b", attr={"width": 230}, dur=1.6), to("#eeg", "b", attr={"d": E1("burst")}, dur=1.2, note="Then bursts, separated by silence,"),
    to("#tmpf", "f", attr=gset(110, 430, F(17)), dur=1.6), to("#oxbar", "f", attr={"width": 100}, dur=1.6), to("#eeg", "f", attr={"d": E1("flat")}, dur=1.2, note="A flat trace: oxygen use at its lowest.")]),
 D("Not every brain is silent at eighteen",
   "{t}At eighteen degrees, most brains are silent, {a}but some are still active: a number on the thermometer does not guarantee it. {m}The same is true of a fixed cooling time. {e}Only the EEG shows this patient's brain.",
   d2,
   [pulse("#eegA", "t", times=1, note="At 18 °C most brains are silent,"),
    loop("#eegB", "a", until="e", attr={"d": eeg("awake", 70, 670, 465)}, dur=.7), note("but some are still active.", "a"),
    drw("#clka", "m", dur=2.0), to("#clkh", "m", rotation=300, svgOrigin="800 520", dur=2.0, note="A fixed cooling time: no guarantee either."),
    to("#tmqf", "e", attr=gset(110, 330, F(14)), dur=1.6), to("#eegB", "e", attr={"d": eeg("flat", 70, 670, 465)}, dur=1.6, at=.2, note="Cool on, until this EEG is flat too.")]),
 WN("{a}Fifty minutes of cooling {b}or a temperature of eighteen degrees are averages, not proof. {d}Near-infrared spectroscopy follows oxygen saturation, not metabolism.",
    [W("a", 0, "An average, **not proof**."), W("b", 1, "Some brains are **still active** at 18 °C."), W("d", 3, "Follows **saturation**, not metabolism.")]),
 R("Take home. {a}The target is the brain's own silence, {b}not a time or a temperature. {answer}Cool until the EEG is flat.",
   [("a", "Target: the brain's own **silence**"), ("b", "Not a fixed **time or temperature**")],
   "**Cool until the EEG is silent**"),
])
