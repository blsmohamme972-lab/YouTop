from sb import *
from atlas import *
from parts import ecg

def narrow(x0, y, w, n, h=60):
    b = w / n; d = f"M{x0} {y}"
    for _ in range(n): d += f" l{b * .3:.1f} 0 l{b * .1:.1f} {-h} l{b * .1:.1f} {h} l{b * .5:.1f} 0"
    return d
svg = SVG("60 100 1180 800", f"""
  <path id="svt" d="{narrow(100, 260, 600, 18)}" fill="none" stroke="#C0392B" stroke-width="4"/>
  <text id="t180" class="bad" x="720" y="250">180 / min</text>
  <g id="g1">{gauge("bp", 1000, 200, 90, 360, "#C0392B", "BP", 0.75)}</g>
  <g id="pace">{"".join(f'<path d="M{120 + k * 24} 420 L{120 + k * 24} 500" stroke="#2D6CB0" stroke-width="4"/>' for k in range(10))}<text class="s" x="120" y="400">atrial overdrive pacing</text></g>
  <path id="sin" d="{ecg(380, 470, 500, 4)}" fill="none" stroke="#2F7D5B" stroke-width="4"/>
  <g id="ver"><rect x="120" y="620" width="320" height="70" rx="35" fill="#2D6CB0"/><text x="280" y="666" text-anchor="middle" style="fill:#FBF9F4;font-size:28px;font-weight:700">IV verapamil</text></g>
  <text id="tv" class="good" x="480" y="666">slows the AV node</text>
""")

save(147, "A fast rhythm after surgery", "147", [
 Q("The question. After an operation, a fifty-two-year-old has a supraventricular tachycardia of one hundred and eighty, with hypotension. Which statements are true?", "Post-op **SVT 180** with hypotension: which are true?"),
 A("The answers are {reveal}C and D. {state}Try atrial overdrive pacing for paroxysmal atrial tachycardia, and intravenous verapamil for the rate.",
   ["180 is tolerated: look elsewhere", "Vagal break: atrial flutter", "Overdrive pacing for PAT", "IV verapamil for rate", "Cardioversion preferred on digoxin"], [2, 3], "**C** and **D**."),
 DIV,
 D("Too fast to fill",
   "{s}At one hundred and eighty a minute, the ventricles have too little time to fill, and the pressure falls. {p}Pacing the atrium a little faster than the tachycardia, then stopping, can break paroxysmal atrial tachycardia. {v}Intravenous verapamil slows conduction through the AV node, and the rate.",
   svg,
   [drw("#svt", "s", dur=1.2), show("#t180", at=0.8), show("#g1", at=0.4, dur=0.3), to("#bpf", at=0.8, attr=gset(200, 360, 0.3), dur=1.2, note="Short diastole: hypotension."),
    show("#pace", "p", dur=0.6, note="Overdrive pacing ends PAT."), drw("#sin", at=0.8, dur=1.4),
    show("#ver", "v", pop=True, note="Verapamil for rate control."), show("#tv", at=0.4)],
   hidden=["#svt", "#t180", "#g1", "#pace", "#sin", "#ver", "#tv"]),
 WN("{a}A rate of one eighty can itself cause the hypotension. {b}A vagal manoeuvre that breaks it points to re-entry, not flutter. {e}Cardioversion on digoxin risks dangerous arrhythmias.",
    [W("a", "180 is tolerated", "It **causes** the hypotension."), W("b", "Vagal break: flutter", "Points to **re-entry**."), W("e", "Cardiovert on digoxin", "**Risky**.")]),
 R("Take home. {a}Pace it out, or slow the node. {answer}C and D.",
   [("a", "SVT: **overdrive pacing**, **verapamil**")],
   "C, D"),
])
