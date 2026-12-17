from sb import *
from atlas import *
from propk import *
import ecgk

E = dict(x=60, w=700, secs=3.75); YE, HE = 90, 190; EB = YE + .62 * HE
HID, VFB, SIN = ecgk.ecg("hidden", y=EB, **E), ecgk.ecg("vf", y=EB, **E), ecgk.ecg("sinus", y=EB, rate=80, **E)
AX, AW, AYB = 60, 700, 468
def art(amp, n=5):
    bw = AW / n; d = f"M{AX} {AYB}"
    for i in range(n):
        x = AX + i * bw
        d += (f" L{x + .10 * bw:.0f} {AYB} C{x + .18 * bw:.0f} {AYB - 1.02 * amp:.0f} {x + .26 * bw:.0f} {AYB - amp:.0f} {x + .34 * bw:.0f} {AYB - .62 * amp:.0f}"
              f" L{x + .40 * bw:.0f} {AYB - .70 * amp:.0f} C{x + .58 * bw:.0f} {AYB - .34 * amp:.0f} {x + .80 * bw:.0f} {AYB - .06 * amp:.0f} {x + bw:.0f} {AYB}")
    return d
def artp(amp):
    return (f'<rect x="{AX}" y="310" width="{AW}" height="190" rx="12" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/>'
            f'<path id="artline" d="{art(amp)}" fill="none" stroke="#C8402F" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>')
pacer = ('<g id="pacer"><rect x="60" y="560" width="330" height="200" rx="22" fill="#DDE1E7" stroke="#565A61" stroke-width="5"/><rect x="90" y="588" width="270" height="92" rx="10" fill="#22262B"/>'
         + txt(225, 650, "DOO 80", "big", ident="t-on", style="fill:#8CE0A0") + txt(225, 650, "OFF", "big", ident="t-off", style="fill:#F2B8A8")
         + '<circle cx="118" cy="722" r="16" fill="#8F8A80" stroke="#565A61" stroke-width="3"/><circle id="lamp" cx="118" cy="722" r="16" fill="#3FBF6A" stroke="#565A61" stroke-width="3"/>'
         + txt(150, 734, "pacer", anchor="start") + '</g>')
cpr = ('<g id="cpr"><rect x="540" y="700" width="340" height="70" rx="35" fill="#F0C9B0" stroke="#B0805E" stroke-width="5"/>'
       '<g id="hands"><path d="M710 592 L710 668" stroke="#4E545B" stroke-width="18" stroke-linecap="round"/><rect x="668" y="664" width="84" height="30" rx="10" fill="#E9BFA4" stroke="#B0805E" stroke-width="4"/></g>'
       + txt(772, 652, "compressions", anchor="start") + '</g>')
flash = f'<rect id="flash" x="60" y="{YE}" width="700" height="{HE}" fill="#FFE27A" opacity="0"/>'
alt = '<g id="altline" opacity="0">' + ecgk.strip("asystole", "e2", x=420, y=610, w=540, h=120, secs=3.75) + txt(690, 590, "or a flat line: no capture") + '</g>'
def mon(kind, amp):
    return (ecgk.strip(kind, "e1", y=YE, h=HE, **E) + artp(amp) + txt(785, 195, "ECG", anchor="start") + txt(785, 395, "arterial", anchor="start") + txt(785, 437, "pressure", anchor="start") + pacer)
VBX = "40 70 960 720"
d1 = SVG(VBX, mon("vpace", 130) + cpr)
d2 = SVG(VBX, mon("hidden", 45) + cpr + flash + alt)

save(79, "Pacer spikes without a pulse", "79", [
 Q("The question. A man paced in D, O, O mode after double valve replacement becomes pulseless: pacer spikes on the monitor, but no pressure. The best next step?",
   "After AVR and MVR, paced **DOO at 80**. That night: systolic pressure in the 40s. **Pacer spikes, no pressure**.", ask="The best next step?"),
 A("The answer is {reveal}D. {state}Start external compressions, and turn the pacer off to see the underlying rhythm.",
   ["Open the chest and begin manual compressions to achieve better blood pressure", "Start external compressions and administer amiodarone 300 mg intravenous bolus",
    "Start external compressions and change the pacer mode to a DDD setting", "Start external compressions and turn the pacer off to assess the underlying rhythm"], 3,
   "**Compress**, and **turn the pacer off** to see the rhythm."),
 DIV,
 D("Spikes are not heartbeats",
   "{p}D, O, O pacing fires at a fixed rate, whatever the heart does. {s}The spikes march on {f}even when no beat follows: the pressure is flat. {c}Compressions start at once.",
   d1,
   [pulse("#pacer", "p", times=2, note="DOO: a fixed rate, sensing nothing."),
    to("#e1", "s", attr={"d": HID}, dur=.6, note="The spikes march on, whatever is beneath."),
    to("#artline", "f", attr={"d": art(4)}, dur=.9, note="No pressure: spikes are not heartbeats."),
    show("#cpr", "c"), loop("#hands", "c", y=18, dur=.27), to("#artline", "c", attr={"d": art(45)}, dur=.6, at=.3, note="Start external compressions.")],
   hidden=["#t-off"]),
 D("Switch it off and look",
   "{o}With the pacer off, the spikes vanish {v}and the true rhythm shows. Ventricular fibrillation {d}needs a shock. {n}A flat line means the wires were not capturing. {t}Either way, look for tamponade and bleeding.",
   d2,
   [loop("#hands", y=18, dur=.27, until="d"),
    hide("#t-on", "o"), show("#t-off", "o"), hide("#lamp", "o"), to("#e1", "o", attr={"d": VFB}, dur=.6, at=.3, note="Pacer off: the spikes vanish."),
    note("The true rhythm: ventricular fibrillation.", "v"),
    to("#flash", "d", opacity=.85, dur=.12), to("#flash", "d", opacity=0, dur=.5, at=.2), to("#e1", "d", attr={"d": SIN}, dur=.4, at=.3), hide("#cpr", "d", at=.5),
    to("#artline", "d", attr={"d": art(130)}, dur=.8, at=.6, note="A shock: rhythm and pressure return."),
    show("#altline", "n", note="A flat line instead: no capture."),
    note("Either way: tamponade? bleeding?", "t")]),
 WN("{b}Amiodarone treats a rhythm nobody has seen yet. {c}D, D, D mode leaves the spikes on the screen. {a}Opening the chest may follow, but not first.",
    [W("b", 1, "Treats a rhythm **nobody has seen**."), W("c", 2, "The spikes **still hide** the rhythm."), W("a", 0, "May follow, but **not first**.")]),
 R("Take home. {a}Pacer spikes are not heartbeats. {b}No pulse: compress, and switch the pacer off. {answer}Compressions, pacer off, read the rhythm.",
   [("a", "Pacer spikes are **not heartbeats**"), ("b", "No pulse: **compress**, pacer **off**")],
   "**Compressions; pacer off; read the rhythm**"),
])
