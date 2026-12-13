from sb import *
from atlas import *

D_ = "M290 560 L610 560 C660 680 580 800 450 800 C320 800 240 680 290 560 Z"
D_BIG = "M250 560 L650 560 C710 700 610 850 450 850 C290 850 190 700 250 560 Z"
svg = SVG("60 100 840 840", DEFS + f"""
  <g id="ao">{root_top(450, 340, 150)}</g>
  <path id="mv" d="{D_}" fill="#EDE1C6" stroke="#A8935F" stroke-width="8"/>
  <path id="coap" d="M330 640 C400 690 500 690 570 640" fill="none" stroke="#8C7A46" stroke-width="6" stroke-linecap="round"/>
  <path id="str" d="M290 560 L610 560" stroke="#C0392B" stroke-width="14" stroke-linecap="round"/>
  <path id="la" d="M300 600 C270 700 340 790 450 790 C560 790 630 700 600 600" fill="none" stroke="#C97868" stroke-width="16" stroke-dasharray="2 18" stroke-linecap="round"/>
  <ellipse id="gap" cx="450" cy="690" rx="70" ry="20" fill="#C0392B" opacity=".75"/>
  {lab("l-a", 640, 220, ["aortic valve:", "in front"], cls="", lh=34)}
  {lab("l-m", 640, 760, ["mitral valve:", "behind, D-shaped"], cls="", lh=34)}
  {lab("l-s", 640, 520, ["the straight border", "lies behind the", "aortic valve"], (600, 560), "good", frm=(630, 512))}
  {lab("l-l", 80, 880, ["atrial muscle reaches the posterior leaflet"], cls="hl")}
  {lab("l-d", 80, 880, ["a dilated annulus: the leaflets fail to meet"], cls="bad")}
""")

save(35, "Mitral valve", "35", [
 Q("The question. Which statement about the mitral valve is correct?",
   "Which statement about the **mitral valve** is correct?"),
 A("The correct answer is {reveal}E. {state}The straight border of the annulus is posterior to the aortic valve.",
   ["The mitral valve lies obliquely anterior to the aortic valve", "Left atrial myocardium extends over the anterior leaflet", "The mitral annulus is a continuous ring",
    "The mitral annulus is a fibromuscular ring", "The straight border of the annulus is posterior to the aortic valve"], 4,
   "The **straight border** of the D lies **behind the aortic valve**."),
 DIV,
 D("A D behind the aorta",
   "{a}Seen from above, the aortic valve is in front. {m}The mitral valve lies obliquely behind it. Its annulus is a fibrous ring, not continuous, and shaped like a D, not a circle. {s}The straight border of the D lies behind the aortic valve: the anterior leaflet hangs from the aortic root. {l}Left atrial muscle reaches over the posterior leaflet only. {d}When the annulus dilates, the leaflets no longer meet, and the valve leaks.",
   svg,
   [show("#ao", "a", dur=0.6, note="Viewed from the atrium: the aortic valve lies anteriorly."), show("#l-a", at=0.4),
    show("#mv", "m", dur=0.8, note="The mitral annulus: fibrous, discontinuous, D-shaped."), show("#coap", at=0.6), show("#l-m", at=0.6),
    show("#str", "s", dur=0.5, note="The straight border of the D is posterior to the aortic valve."), pulse("#str", at=0.6, times=2, scale=1.02), show("#l-s", at=0.4),
    show("#la", "l", dur=0.8, note="Left atrial myocardium extends over the posterior leaflet."), show("#l-l", at=0.4),
    to("#mv", "d", attr={"d": D_BIG}, dur=1.6, ease="power2.inOut", note="Annular dilatation: poor apposition, mitral regurgitation."), hide("#la, #coap", dur=0.4), show("#gap", at=1.4, pop=True), hide("#l-l", dur=0.2), show("#l-d", at=0.4)],
   hidden=["#ao", "#mv", "#coap", "#str", "#la", "#gap", "#l-a", "#l-m", "#l-s", "#l-l", "#l-d"]),
 WN("Why not the others? {a}The mitral valve is behind the aortic valve. {b}Atrial muscle covers the posterior leaflet. {c}The annulus is not a continuous ring. {d}And it is fibrous, not fibromuscular.",
    [W("a", "A · anterior to the aorta", "it is **behind**"), W("b", "B · over the anterior leaflet", "the **posterior** one"), W("c", "C · continuous ring", "**discontinuous**, a D"), W("d", "D · fibromuscular", "**fibrous**")]),
 R("Take home. {a}A D-shaped valve, its flat side against the aorta. {answer}The straight border of the annulus is posterior to the aortic valve.",
   [("a", "Mitral annulus: a **D**, behind the aorta")],
   "E · **Straight border behind the aortic valve**"),
])
