from sb import *
from atlas import *

cone = lambda x: (f'<path d="M{x - 40} 520 L{x + 40} 520" stroke="#7A3A0E" stroke-width="14" stroke-linecap="round"/><path d="M{x - 30} 514 L{x - 6} 400 C{x - 4} 392 {x + 4} 392 {x + 6} 400 L{x + 30} 514 Z" fill="#E8782A" stroke="#9A4A12" stroke-width="3.5" stroke-linejoin="round"/>'
                  f'<path d="M{x - 20} 470 L{x + 20} 470 L{x + 15} 446 L{x - 15} 446 Z" fill="#FBF6EA"/><path d="M{x - 12} 500 L{x - 2} 410" stroke="#F6B27A" stroke-width="6" stroke-linecap="round"/>')
BX = lambda n: 100 + n * 16
svg = SVG("0 130 1000 800", f"""
  {DEFS}{ground(500, 530, 430, 20)}
  <path d="M60 524 L940 524" stroke="#8F8A80" stroke-width="5" stroke-linecap="round"/>
  {cone(200)}{cone(800)}
  <g id="dim"><path d="M200 330 L800 330 M200 312 L200 348 M800 312 L800 348" fill="none" stroke="#25282D" stroke-width="4" stroke-linecap="round"/><text x="500" y="312" text-anchor="middle">10 metres</text></g>
  {person(270, 520, "walker", "ven", 190)}
  <g id="beep"><path d="M470 220 C486 206 486 184 470 170 M492 236 C520 212 520 178 492 154" fill="none" stroke="#25282D" stroke-width="6" stroke-linecap="round"/><text class="s" x="540" y="206">faster at every level</text></g>
  <g id="bar"><rect x="100" y="690" width="800" height="52" rx="12" fill="#E4DFD4" stroke="#8F8A80" stroke-width="3"/>
    <rect id="fill" x="103" y="693" width="0" height="46" rx="10" fill="#D63C20"/>
    <path d="M500 670 L500 762" stroke="#25282D" stroke-width="5" stroke-dasharray="5 9"/>
    <text class="s" x="100" y="790" text-anchor="middle">0</text><text class="s" x="900" y="790" text-anchor="middle">50</text><text x="500" y="800" text-anchor="middle">25 shuttles · 250 m</text>
    <text class="mono" x="100" y="664">SHUTTLES COMPLETED</text></g>
  <g id="l-p"><text class="bad big" x="500" y="880" text-anchor="middle">Fewer than 25: prohibitive risk</text></g>
""")

save(1, "Preoperative assessment", "1.1", [
 Q("The question. Which of the following is correct regarding assessment of preoperative performance and functional status?",
   "Which is correct regarding **preoperative performance and functional status**?"),
 A("The correct answer is {reveal}D. {state}Less than twenty five shuttles is considered a prohibitive operative risk.",
   ["A Karnofsky score of 10 percent is associated with a low risk of death", "A Zubrod score of 10 is considered normal risk", "A healthy adult should be able to climb one flight of stairs",
    "Less than 25 shuttles is considered a prohibitive operative risk", "A drop in oxygen saturation of 2 percent during activity is significant"], 3,
   "**Fewer than 25 shuttles**: a prohibitive operative risk."),
 DIV,
 D("The shuttle walk",
   "{t}In the shuttle walk test, the patient walks back and forth between two cones, ten metres apart. {f}A beep sets the pace, and it comes faster at every level.",
   svg,
   [show("#dim", "t", note="Two cones 10 metres apart; one length is one shuttle."), to("#walker", at=0.4, x=460, dur=1.7, repeat=5, yoyo=True, ease="sine.inOut"),
    show("#beep", "f", pop=True, note="The pace is set by a beep and rises at every level."), pulse("#beep", at=0.6)],
   hidden=["#dim", "#beep", "#bar", "#l-p"]),
 D("Count the shuttles",
   "{c}The result is the number of shuttles completed. {l}Fewer than twenty five, that is under two hundred and fifty metres, {p}is considered a prohibitive operative risk.",
   svg,
   [show("#bar", "c", note="The score is the number of 10-metre shuttles completed."), to("#walker", at=0.2, x=460, dur=1.5, repeat=3, yoyo=True, ease="sine.inOut"),
    to("#fill", "l", attr={"width": 300}, dur=1.8, note="Fewer than 25 shuttles: less than 250 metres."),
    show("#l-p", "p", note="A prohibitive operative risk for lung resection.")],
   hidden=["#beep", "#bar", "#l-p"]),
 WN("{a}A Karnofsky score of ten percent describes a dying patient, a very high risk. {b}A Zubrod score of zero, not ten, is normal. {e}And it is a fall in saturation of more than four percent that matters.",
    [W("a", 0, "Karnofsky 10 percent: **moribund**"), W("b", 1, "Zubrod **0** is normal"), W("e", 4, "Desaturation: **more than 4 percent**")]),
 R("Take home. {a}Two cones, ten metres, a quickening beep. {answer}Fewer than twenty five shuttles means a prohibitive operative risk.",
   [("a", "25 shuttles = **250 metres**")],
   "D · **Fewer than 25 shuttles**"),
])
