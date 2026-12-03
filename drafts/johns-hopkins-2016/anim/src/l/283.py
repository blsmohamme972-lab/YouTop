from sb import *
from atlas import *

PC = (660, 320); px = ""
for i in range(-5, 6):
    for j in range(-5, 6):
        r = math.hypot(i, j)
        if r <= 5.2: px += f'<rect class="px p{min(int(r / 1.8), 2)}" x="{PC[0] + i * 26 - 12}" y="{PC[1] + j * 26 - 12}" width="24" height="24" rx="3" fill="#C9C4BA"/>'
OPEN = ("M176 742 C186 700 190 670 186 640", "M344 742 C334 700 330 670 334 640")
SHUT = ("M176 742 C206 700 232 690 252 692", "M344 742 C314 700 288 690 268 692")
svg = SVG("60 150 820 830", f"""
  {DEFS}{tube("M260 960 L260 190", 170, "art")}
  <path id="c1" fill="none" stroke="#F4E9D2" stroke-width="9" stroke-linecap="round" d="{OPEN[0]}"/><path id="c2" fill="none" stroke="#F4E9D2" stroke-width="9" stroke-linecap="round" d="{OPEN[1]}"/>
  <ellipse id="plane" class="sysC" style="fill-opacity:.6" cx="260" cy="470" rx="92" ry="24"/>
  <path id="up" fill="none" stroke="none" d="M260 940 L260 200"/><path id="down" fill="none" stroke="none" d="M260 440 L260 930"/>
  <text class="s" x="260" y="230" text-anchor="middle" style="fill:#FBF9F4">aorta</text><text class="s" x="412" y="750">valve</text>
  <path id="lead" class="lead" d="M352 470 L520 356"/>
  <circle class="panel" cx="{PC[0]}" cy="{PC[1]}" r="156"/>{px}
  <path class="axis" d="M480 800 L870 800"/>
  <path id="fwd" class="sysB" style="fill-opacity:.6" d="M480 800 C540 580 620 580 680 800 Z"/><path id="rev" class="accent" style="fill-opacity:.7" d="M680 800 C730 868 800 856 866 804 L866 800 Z"/>
  <text id="l-f" class="good" x="580" y="570" text-anchor="middle">forward 100 mL</text><text id="l-r" class="bad" x="776" y="900" text-anchor="middle">back 40 mL</text>
  <text id="l-rf" class="bad" x="676" y="962" text-anchor="middle">Regurgitant fraction 40%</text>
  <text id="l-ex" class="mono" x="480" y="840" style="font-size:20px">EXAMPLE</text>
""")
valve = lambda v, cue=None, **kw: [to("#c1", cue, attr={"d": v[0]}, dur=0.4, **kw), to("#c2", attr={"d": v[1]}, dur=0.4)]
dye = lambda cols, at: [to(f".p{k}", at=at, fill=c, dur=0.5) for k, c in enumerate(cols)]

save(283, "Cardiac MRI", "57.3", [
 Q("The question. Valvular regurgitation is best quantified using which M R I technique?",
   "**Valvular regurgitation** is best quantified using:"),
 A("The correct answer is {reveal}B: velocity encoded M R I. {state}It measures the speed and the direction of blood, so the flow each way can be counted.",
   ["Delayed enhancement MRI", "Velocity-encoded MRI", "Bright-blood steady state free precession MRI", "T2-weighted MRI", "First-pass perfusion GRE MRI"], 1,
   "**Velocity-encoded (phase-contrast) MRI** quantifies regurgitation."),
 DIV,
 D("Counting the blood both ways",
   "{p}A plane is laid across the aorta, just above the valve. {s}In systole, every pixel of that plane reports blood moving forward, and how fast. {d}In diastole, a leaking valve lets blood fall back, and the pixels report that too. {c}Add the pixels up, beat by beat: forward volume, backward volume, and the regurgitant fraction.",
   svg,
   [show("#plane", "p", pop=True, note="An imaging plane across the vessel."), drw("#lead", at=0.4, dur=0.5), show(".px", at=0.6, stagger=0.004, dur=0.2),
    flow("#up", "s", count=5, dur=1.3, color="#FBF9F4", r=11, note="Systole: forward velocity in every pixel.")] + dye(("#2F7D62", "#4C9A80", "#8CC4AE"), 0.3) + [show("#fwd", at=0.8), show("#l-f", at=1.0)]
   + valve(SHUT, "d", note="Diastole: the leak runs backward through the plane.") + [flow("#down", at=0.3, count=3, dur=1.3, color="#FBF9F4", r=11)] + dye(("#E8472A", "#EE7A60", "#C9C4BA"), 0.4) + [show("#rev", at=0.9), show("#l-r", at=1.1),
    show("#l-rf", "c", note="Regurgitant fraction = backward volume / forward volume."), show("#l-ex", dur=0.3)]),
 TB("What the other sequences show",
    "{a}Delayed enhancement shows scar. {b}Bright blood cine shows motion and size. {c}T 2 shows oedema. {d}First pass shows perfusion. None of them measures flow.",
    ["Sequence", "Shows"],
    [ROW(["Velocity-encoded", "{+Flow, both directions+}"], None, True), ROW(["Delayed enhancement", "Scar"], "a"), ROW(["Cine (SSFP)", "Motion and volumes"], "b"), ROW(["T2-weighted", "Oedema"], "c"), ROW(["First-pass", "Perfusion"], "d")]),
 R("Take home. {a}Only velocity encoding measures flow. {answer}Regurgitation is best quantified with velocity encoded M R I.",
   [("a", "Forward and backward flow, **beat by beat**")],
   "B · **Velocity-encoded MRI**"),
])
