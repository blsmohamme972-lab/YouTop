from sb import *
from atlas import *

RINGS = "".join(f'<path d="M462 {y} L538 {y}" stroke="#A8A295" stroke-width="6"/>' for y in range(140, 700, 36))
svg = SVG("60 40 1180 920", f"""
  <g opacity=".75">{tube("M372 380 C420 330 480 330 500 350 C520 330 580 330 628 380", 50, "art")}{tube("M500 360 L500 940", 54, "art")}</g>
  {tube("M566 80 L566 760", 56, "mus", "oes")}
  <g id="tr">{tube("M500 60 L500 720", 80, "neu")}{RINGS}</g>
  <g id="ra">{tube("M500 940 C500 760 420 700 380 600 C350 520 352 440 372 380", 40, "art")}</g>
  <g id="la">{tube("M500 940 C500 760 590 700 630 600 C660 520 650 440 628 380", 56, "art")}</g>
  <g id="cut"><path d="M330 520 L400 540 M326 560 L396 580" stroke="#25282D" stroke-width="7" stroke-linecap="round"/></g>
  <text class="s" x="500" y="30" text-anchor="middle">trachea</text><text class="s" x="640" y="70">oesophagus</text>
  {lab("l-r", 760, 260, ["both arches persist:", "right and left pass", "either side, and join", "behind"], (640, 520), "bad", frm=(754, 254))}
  {lab("l-c", 760, 260, ["a complete ring:", "it squeezes trachea", "and oesophagus"], cls="bad")}
  {lab("l-d", 760, 260, ["treatment: divide", "the smaller arch"], (365, 550), "good", frm=(754, 254))}
""")

save(8, "Double aortic arch", "8", [
 Q("The question. Which of these is a true vascular ring?", "Which is a **true vascular ring**?"),
 A("The answer is {reveal}B. {state}Double aortic arch.",
   ["Pulmonary artery sling", "Double aortic arch", "Aberrant right subclavian from the descending aorta", "Cervical aortic arch"], 1, "**Double aortic arch**."),
 DIV,
 D("A ring of arches",
   "{r}In a double aortic arch both the right and the left arch persist. They pass on either side of the trachea and the oesophagus, and join behind them. {c}So the two arches close a complete ring, which squeezes the airway and the gullet. {d}It is treated by dividing the smaller of the two arches.",
   svg,
   [pulse("#ra", "r", times=2, scale=1.02), pulse("#la", at=0.6, times=2, scale=1.02, note="Both arches persist, encircling trachea and oesophagus."), show("#l-r", at=0.3),
    to("#ra", "c", scale=0.97, svgOrigin="500 500", dur=0.8, repeat=3, yoyo=True, note="Complete ring: tracheal and oesophageal compression."), to("#la", at=0.0, scale=0.97, svgOrigin="500 500", dur=0.8, repeat=3, yoyo=True), hide("#l-r", dur=0.2), show("#l-c", at=0.3),
    show("#cut", "d", pop=True, note="Divide the smaller (here the right) arch."), to("#ra", at=0.8, opacity=0.25, dur=1.0), hide("#l-c", dur=0.2), show("#l-d", at=0.3)],
   hidden=["#cut", "#l-r", "#l-c", "#l-d"]),
 WN("{a}A pulmonary artery sling squeezes the airway, but it is not a ring of arches. {c}An aberrant right subclavian passes behind the oesophagus, but closes no ring by itself. {d}A cervical arch rises into the neck; it is not a ring by itself.",
    [W("a", "Pulmonary artery sling", "Compresses, but **not a ring** of arches."), W("c", "Aberrant right subclavian", "Behind the oesophagus, **no ring**."), W("d", "Cervical arch", "High, but **not a ring**.")]),
 R("Take home. {a}Two arches around the trachea and oesophagus, joined behind. {answer}The double aortic arch is a true ring.",
   [("a", "Complete ring: **divide the smaller arch**")],
   "B · **Double aortic arch**"),
])
