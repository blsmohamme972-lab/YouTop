from sb import *
from atlas import *
from parts import badge

PERI = "M430 470 C360 520 330 640 380 760 C430 880 560 960 640 930 C760 880 860 740 860 600 C860 500 800 460 700 470 C600 480 520 450 430 470 Z"
WAV = "".join(f'<path d="M{880 + k * 26} {380 - k * 4} C{900 + k * 26} 400 {900 + k * 26} 440 {880 + k * 26} {460 + k * 4}" fill="none" stroke="#2D6CB0" stroke-width="6" stroke-linecap="round"/>' for k in range(3))
svg = SVG("-60 0 1440 1000", f'<path id="peri" d="{PERI}" fill="#8C2B21" opacity=".5"/>' + ext() + f"""
  <path id="cut" d="M600 700 L640 670 L622 662 L660 630" fill="none" stroke="#25282D" stroke-width="8" stroke-linecap="round"/>
  <g id="snd">{WAV}</g>
  {badge("b-1", 960, 560, "1 · hypotension", "#C0392B")}{badge("b-2", 960, 640, "2 · distended neck veins", "#3F4D94")}{badge("b-3", 960, 720, "3 · muffled heart sounds", "#2D6CB0")}
  {lab("l-t", 960, 150, ["blood from the wound", "fills the pericardium", "and squeezes the heart:", "tamponade"], (600, 900), "bad", frm=(954, 144))}
""")

save(6, "Beck's triad", "6", [
 Q("The question. In a penetrating chest injury, which physical signs make an injury to the heart most likely?", "Penetrating chest injury: which signs point to the **heart**?"),
 A("The answer is {reveal}D. {state}All of the above: hypotension, distended neck veins and decreased heart sounds.",
   ["Hypotension", "Distended neck veins", "Decreased heart sound", "All of the above"], 3, "**All three**: Beck's triad."),
 DIV,
 D("Blood around the heart",
   "{t}Blood from a cardiac wound collects in the pericardium and squeezes the heart: tamponade. {h}The squeezed heart fills poorly, so the blood pressure falls. {v}Venous return backs up, and the neck veins distend. {s}And blood around the heart muffles its sounds.",
   svg,
   [show("#cut", "t", pop=True), show("#peri", at=0.4, opacity=0.5, dur=1.6, note="Pericardial blood: tamponade."), to("#vent", at=1.0, scale=0.94, svgOrigin="600 700", dur=1.4), show("#l-t", at=0.4),
    show("#b-1", "h", pop=True, note="Poor filling: low output, hypotension."),
    show("#b-2", "v", pop=True, note="Raised venous pressure: distended neck veins."), to("#svc", at=0.3, scale=1.2, svgOrigin="282 300", dur=1.0),
    show("#b-3", "s", pop=True, note="Muffled heart sounds."), show("#snd", at=0.2, dur=0.4), to("#snd", at=0.8, opacity=0.15, dur=1.4)],
   hidden=["#peri", "#cut", "#snd", "#b-1", "#b-2", "#b-3", "#l-t"]),
 P("Do not wait for all three", "{a}Each sign makes a cardiac injury more likely. {b}But the full triad appears in only a minority, so its absence does not rule it out. {c}Ultrasound looks for blood in the pericardium.",
   [I("a", "Each sign **raises** the likelihood"), I("b", "Full triad: a **minority**", tone="hl"), I("c", "**Ultrasound** for pericardial blood", tone="good")]),
 R("Take home. {a}Low pressure, full neck veins, quiet heart. {answer}All of them point to the heart.",
   [("a", "**Beck's triad**: tamponade")],
   "D · **All of the above**"),
])
