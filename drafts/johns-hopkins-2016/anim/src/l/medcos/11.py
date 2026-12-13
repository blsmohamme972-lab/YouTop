from sb import *
from atlas import *
from parts import badge, sector

GREY = "#B7B2AA"
svg = SVG("-220 20 1440 940", f"""
  <path d="{sector(600, 120, 40, 620, 235, 305)}" fill="#25282D"/>
  <rect x="560" y="70" width="80" height="60" rx="16" fill="#8F8A80" stroke="#5E5A53" stroke-width="3"/>
  <text class="s" x="680" y="100">probe</text>
  <g id="img" opacity=".9">
    <path d="M380 420 C480 380 640 380 760 440" fill="none" stroke="{GREY}" stroke-width="64" stroke-linecap="round"/>
    <circle cx="600" cy="620" r="70" fill="none" stroke="{GREY}" stroke-width="14"/>
    <path d="M560 470 C570 520 585 550 592 560" fill="none" stroke="{GREY}" stroke-width="28" stroke-linecap="round"/>
  </g>
  <g id="jet"><path d="M592 560 C580 520 566 480 548 440 C590 450 630 460 660 440 C640 480 610 520 600 560 Z" fill="#E8762A" opacity=".9"/><path d="M590 540 C584 510 576 486 566 462 C590 470 612 472 630 462 C618 490 604 514 598 540 Z" fill="#F2CB5C"/></g>
  <text class="s" x="300" y="330" style="fill:#5E5A53" text-anchor="end">pulmonary artery</text><text class="s" x="700" y="720" style="fill:#5E5A53">aorta</text>
  <g id="dop"><rect x="160" y="780" width="880" height="160" rx="10" fill="#25282D"/><path d="M180 880 L1020 880" stroke="#8F8A80" stroke-width="3"/>
    <path id="env" d="M190 880 C220 860 240 810 270 812 C300 816 330 850 380 856 C430 860 450 830 470 812 C500 812 520 850 570 856 C620 860 640 830 660 812 C690 812 710 850 760 856 C810 860 830 830 850 812 C880 812 900 850 960 860 L1010 862" fill="none" stroke="#F2EFE9" stroke-width="5"/></g>
  {lab("l-2", 200, 520, ["2D echo:", "the duct itself"], (570, 510), "", anchor="end")}
  {lab("l-c", 1000, 420, ["colour flow:", "aorta → pulmonary", "artery"], (630, 470), "bad")}
  {lab("l-d", 150, 840, ["Doppler: flow all", "through the cycle"], cls="hl", anchor="end")}
""")

save(11, "Confirming a PDA", "11", [
 Q("The question. In an infant with a suspected patent ductus, what is the optimal way to confirm the diagnosis?", "Suspected **PDA** in an infant: the **optimal** confirming test?"),
 A("The answer is {reveal}D. {state}Two-dimensional echocardiography with continuous-wave and colour-flow Doppler.",
   ["Chest film", "Cardiac catheterization", "Retrograde aortography via an umbilical artery catheter", "2D echo with continuous-wave and colour-flow Doppler"], 3,
   "**2D echo with Doppler**."),
 DIV,
 D("Seeing the duct",
   "{i}The probe sits on the chest. Two-dimensional echo shows the pulmonary artery, the aorta, and the duct between them. {c}Colour-flow Doppler paints the jet running from the aorta into the pulmonary artery. {d}Continuous-wave Doppler shows flow all through the cardiac cycle. Echo also sizes the shunt and excludes other lesions, without harm.",
   svg,
   [show("#img", "i", dur=0.8, note="2D echo: the duct between the aorta and pulmonary artery."), show("#l-2", at=0.4),
    show("#jet", "c", pop=True, note="Colour flow: left-to-right ductal jet."), pulse("#jet", at=0.4, times=3, scale=1.06), show("#l-c", at=0.3),
    show("#dop", "d", dur=0.4), drw("#env", at=0.3, dur=2.0, note="Continuous-wave Doppler: continuous flow."), show("#l-d", at=0.6)],
   hidden=["#img", "#jet", "#dop", "#l-2", "#l-c", "#l-d"]),
 WN("{a}A chest film shows only indirect signs: a big heart and full lung vessels. {b}Catheterisation and aortography can show the duct, but they are invasive, and no longer needed.",
    [W("a", "Chest film", "Only **indirect** signs."), W("b", "Catheterization, aortography", "**Invasive**, not needed.")]),
 R("Take home. {a}Echo shows the duct and the flow through it, safely. {answer}Two-dimensional echo with Doppler.",
   [("a", "See the duct, **see the flow**, no harm")],
   "D · **2D echo + Doppler**"),
])
