from sb import *
from atlas import *

V = lambda i, x: f'<g id="{i}"><path d="M{x} 300 C{x - 120} 320 {x - 140} 520 {x - 40} 640 C{x} 680 {x + 60} 660 {x + 90} 600 C{x + 140} 480 {x + 120} 320 {x} 300 Z" fill="#D7DBE0" stroke="#565A61" stroke-width="5"/><ellipse cx="{x}" cy="310" rx="60" ry="16" fill="#80858E"/></g>'
svg = SVG("60 80 1220 860", f"""
  <path d="M150 200 C150 120 850 120 850 200 L870 800 L130 800 Z" fill="#F0C9B0" stroke="#B0805E" stroke-width="5" opacity=".5"/>
  {V("rv", 380)}{V("lv", 600)}
  <path id="dl" d="M400 650 C420 760 520 820 700 830 L1100 830" fill="none" stroke="#565A61" stroke-width="10"/>
  <g id="con"><rect x="1000" y="700" width="200" height="120" rx="16" fill="#B9BEC6" stroke="#565A61" stroke-width="4"/><text class="s" x="1100" y="770" text-anchor="middle">air console</text></g>
  <path id="air" d="M1100 830 L700 830 C520 820 420 760 400 650" fill="none" stroke="none"/>
  <g id="inf"><circle cx="840" cy="828" r="30" fill="none" stroke="#C0392B" stroke-width="6" stroke-dasharray="8 6"/></g>
  <circle id="cl" cx="600" cy="450" r="18" fill="#7B2D26" stroke="#3E1410" stroke-width="3"/>
  {lab("l-i", 900, 200, ["implanted in place of", "the ventricles, much like", "a transplant"], (600, 400), "good")}
  {lab("l-d", 900, 450, ["driven by air through", "lines across the chest:", "infection"], (840, 828), "bad")}
  {lab("l-c", 900, 600, ["and thromboembolism"], (600, 450), "bad")}
""")

save(108, "The pneumatic artificial heart", "108", [
 Q("The question. Which statements about the pneumatic artificial heart are correct?", "**Pneumatic artificial heart**: which are correct?"),
 A("The answers are {reveal}A, B and E. {state}Over a year of support, infection and embolism, and implantation like a transplant.",
   ["Can support over 1 year", "Infection or thromboembolism", "Will be an ideal permanent substitute", "An ideal bridge to transplant", "Implanted like a heart transplant"], [0, 1, 4], "**A, B, E**."),
 DIV,
 D("Air through the chest wall",
   "{i}The pneumatic artificial heart replaces both ventricles, and is sewn in with techniques much like those of a transplant. It has supported patients for more than a year. {d}It is driven by air through lines that cross the chest wall to a console, and those lines can become infected. {c}Clots can form and embolize.",
   svg,
   [show("#rv", "i", dur=0.5), show("#lv", at=0.3, dur=0.5, note="Implanted like a transplant; over a year of support."), show("#l-i", at=0.6),
    show("#dl", "d", dur=0.5), show("#con", at=0.3, dur=0.4), flow("#air", at=0.6, count=5, dur=1.4, color="#2D6CB0", r=9), to("#rv", at=0.6, scale=0.95, svgOrigin="380 480", dur=0.4, repeat=3, yoyo=True), to("#lv", at=0.6, scale=0.95, svgOrigin="600 480", dur=0.4, repeat=3, yoyo=True),
    show("#inf", at=1.4, pop=True, note="Driveline infection."), show("#l-d", at=1.4),
    show("#cl", "c", pop=True, note="Thromboembolism."), show("#l-c", at=0.3)],
   hidden=["#rv", "#lv", "#dl", "#con", "#inf", "#cl", "#l-i", "#l-d", "#l-c"]),
 WN("{c}Because of infection and clots, it is not an ideal permanent heart. {d}And in the book's view, not an ideal bridge to transplantation either.",
    [W("c", "Ideal permanent substitute", "**No**: infection, clots."), W("d", "Ideal bridge", "**Not** in the book's view.")]),
 R("Take home. {a}Over a year, like a transplant, but lines and clots. {answer}A, B and E.",
   [("a", "Pneumatic heart: **drivelines** and **clots**")],
   "A, B, E"),
])
