from sb import *
from atlas import *
from h4 import h4
from pace import gen, lead, LEAD_V

SC = lambda v: 880 + v * 0.26
svg = SVG("-200 30 1480 900", h4() + gen() + lead("lv", LEAD_V) + f"""
  <g id="meter"><rect x="{SC(0)}" y="640" width="{SC(1500) - SC(0)}" height="40" rx="20" fill="#E9E4DA" stroke="#8F8A80" stroke-width="3"/>
   <rect x="{SC(300)}" y="640" width="{SC(800) - SC(300)}" height="40" fill="#2F7D5B"/>
   {"".join(f'<text class="s" x="{SC(v)}" y="720" text-anchor="middle">{v}</text>' for v in (0, 300, 800, 1500))}
   <text class="mono" x="{SC(750)}" y="620" text-anchor="middle">OHMS AT 5 V</text></g>
  <path id="nd" d="M{SC(0)} 600 L{SC(0)} 690" stroke="#25282D" stroke-width="7" stroke-linecap="round"/>
  {lab("l-n", 870, 500, ["a normal lead:", "300 to 800 ohms"], cls="good")}
  {lab("l-l", 870, 90, ["too low: an", "insulation break"], cls="bad")}
  {lab("l-h", 870, 190, ["too high: a fractured", "wire, a loose connection"], cls="bad")}
""")

save(90, "Lead resistance at implant", "90", [
 Q("The question. At ventricular pacemaker implantation, what should the lead resistance be at five volts?", "Lead resistance at **5 V** should be?"),
 A("The answer is {reveal}C. {state}Three hundred to eight hundred ohms.", ["10 to 100 ohms", "125 to 250 ohms", "300 to 800 ohms", "1000 to 1500 ohms"], 2, "**300 to 800 Ω**."),
 DIV,
 D("Testing the wire",
   "{m}At implantation, the resistance of the lead is measured at a voltage near the pacemaker's output. {n}At five volts, a normal lead reads about three hundred to eight hundred ohms. {l}A much lower value suggests a break in the insulation, {h}and a much higher one, a fractured conductor or a loose connection.",
   svg,
   [show("#gen", "m", dur=0.5), show("#lv", at=0.3, dur=0.8), show("#meter", at=0.8, dur=0.6, note="Lead impedance at pacing output."),
    show("#nd", "n", dur=0.2), to("#nd", at=0.2, x=SC(550) - SC(0), dur=1.4, ease="power2.out", note="Normal: 300-800 ohms."), show("#l-n", at=1.0),
    to("#nd", "l", x=SC(60) - SC(0), dur=0.8, note="Low: insulation failure."), show("#l-l", at=0.4),
    to("#nd", "h", x=SC(1450) - SC(0), dur=1.0, note="High: conductor fracture."), show("#l-h", at=0.4),
    to("#nd", at=1.4, x=SC(550) - SC(0), dur=0.8)],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#gen", "#lv", "#meter", "#nd", "#l-n", "#l-l", "#l-h"]),
 WN("{a}Ten to two hundred and fifty ohms is too low for a normal lead. {d}Above a thousand ohms suggests a fracture, though modern high-impedance leads may read that high by design.",
    [W("a", "10 to 250 ohms", "Too **low**."), W("d", "1000 to 1500 ohms", "Too **high**, unless a high-impedance lead.")]),
 R("Take home. {a}Low: insulation; high: fracture. {answer}Three hundred to eight hundred ohms.",
   [("a", "Normal lead: **300-800 Ω**")],
   "C · **300-800 Ω**"),
])
