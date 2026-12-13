from sb import *
from atlas import *
from parts import axes

def wave(x0, n, w=300):
    d = f"M{x0} 680"
    for i in range(n):
        x = x0 + i * w
        d += f" C{x + 20} 600 {x + 34} 330 {x + 56} 320 C{x + 80} 312 {x + 100} 400 {x + 112} 440 L{x + 124} 430 C{x + 150} 560 {x + 176} 650 {x + 220} 668 C{x + 250} 676 {x + 280} 679 {x + w} 680"
    return d
svg = SVG("40 160 1180 760", axes(160, 760, 1160, 260, "time", "pressure, mm Hg", "ax") + f"""
  <text class="s" x="146" y="330" text-anchor="end">130</text><text class="s" x="146" y="690" text-anchor="end">70</text>
  <path id="wv" d="{wave(180, 3)}" fill="none" stroke="#C0392B" stroke-width="7" stroke-linejoin="round"/>
  <g id="avg"><path d="M160 500 L1100 500" stroke="#8F8A80" stroke-width="5" stroke-dasharray="16 12"/><text x="1110" y="508" style="font-size:30px;font-weight:700;fill:#6A665E">100</text></g>
  <g id="map"><path d="M160 560 L1100 560" stroke="#2F7D5B" stroke-width="7"/><text x="1110" y="570" style="font-size:34px;font-weight:700;fill:#2F7D5B">90</text></g>
  {lab("l-d", 560, 220, ["most of each beat", "is spent near diastolic"], cls="hl")}
  {lab("l-a", 560, 220, ["the plain average, 100,", "is too high"], cls="bad")}
  {lab("l-m", 560, 220, ["mean = 70 + 60 ÷ 3 = 90"], cls="good")}
""")

save(170, "Total peripheral resistance", "170", [
 Q("The question. At rest, a man's blood pressure is 130 over 70, and his cardiac output is 5 litres a minute. What is his total peripheral resistance?",
   "BP **130/70**, cardiac output **5 L/min**. Total peripheral resistance?", facts=["BP 130/70 mm Hg", "Cardiac output 5 L/min"]),
 A("The correct answer is {reveal}A. {state}18 millimetres of mercury minutes per litre.",
   ["18 mm Hg·min/L", "20 mm Hg·min/L", "22 mm Hg·min/L", "0.05 L/min·mm Hg", "20 L/min·mm Hg"], 0,
   "**18** mm Hg·min/L."),
 DIV,
 D("Find the true mean",
   "{d}Resistance is the mean arterial pressure divided by the cardiac output. But the pressure stays close to diastolic for most of each beat. {a}So the plain average, one hundred, is too high: it gives the wrong answer of twenty. {m}The mean is the diastolic plus a third of the pulse pressure: seventy plus twenty, ninety.",
   svg,
   [drw("#wv", "d", dur=2.4, note="Arterial pressure stays near diastolic for most of the cycle."), show("#l-d", at=0.6),
    show("#avg", "a", dur=0.6, note="The arithmetic average (100) is the tempting error."), hide("#l-d", dur=0.2), show("#l-a", at=0.3),
    show("#map", "m", dur=0.8, note="MAP = diastolic + pulse pressure / 3 = 90 mm Hg."), to("#avg", at=0.3, opacity=0.35, dur=0.5), hide("#l-a", dur=0.2), show("#l-m", at=0.3)],
   hidden=["#avg", "#map", "#l-d", "#l-a", "#l-m"]),
 NUM("The resistance", "{n}Ninety divided by five is eighteen millimetres of mercury minutes per litre. Litres per minute per millimetre would be the inverse: a conductance, not a resistance.",
     "n", "18", unit="mm Hg·min/L", caption="90 ÷ 5", sub="L/min per mm Hg is a conductance"),
 R("Take home. {a}Use the true mean, diastolic plus a third of the pulse pressure. {answer}Ninety over five: eighteen.",
   [("a", "**MAP = DBP + PP ÷ 3** = 90")],
   "A · **18** mm Hg·min/L"),
])
