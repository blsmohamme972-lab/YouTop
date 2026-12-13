from sb import *
from atlas import *

RCA = "M900 300 C800 300 650 300 520 300"; CX = "M100 300 C220 300 360 300 480 300"
PDA = "M520 300 C510 420 500 560 500 780"; PDAL = "M480 300 C490 420 500 560 500 780"
svg = SVG("40 100 920 800", DEFS + f"""
  <path d="M120 300 C110 560 300 800 500 840 C700 800 890 560 880 300 Z" fill="#E7A193" stroke="#A9574A" stroke-width="4"/>
  <path d="M140 300 C150 200 300 150 480 170 L480 300 Z" fill="#F1CEC6" stroke="#96584E" stroke-width="4"/><path d="M520 170 C700 150 850 200 860 300 L520 300 Z" fill="#F1CEC6" stroke="#96584E" stroke-width="4"/>
  <text class="s" x="300" y="250" text-anchor="middle">left atrium</text><text class="s" x="700" y="250" text-anchor="middle">right atrium</text>
  <text class="s" x="300" y="600" text-anchor="middle">left ventricle</text><text class="s" x="700" y="600" text-anchor="middle">right ventricle</text>
  {artery(CX, 12, "art", "cx")}{artery(RCA, 12, "art", "rca")}{artery(PDA, 11, "art", "pda")}
  <path id="pdal" d="{PDAL}" fill="none" stroke="#C0392B" stroke-width="10" stroke-dasharray="12 10"/>
  <circle id="avn" cx="500" cy="320" r="18" fill="#E6B94F" stroke="#9A7420" stroke-width="4"/>
  <text x="500" y="130" text-anchor="middle" class="s">the heart from behind</text>
  {lab("l-r", 620, 380, ["right coronary"], cls="", lh=30)}{lab("l-c", 160, 380, ["circumflex"], cls="", lh=30)}
  {lab("l-p", 540, 700, ["posterior descending:", "in 85%, from the right"], cls="good", lh=34)}
  {lab("l-a", 540, 470, ["AV node branch"], (500, 320), "hl", frm=(536, 462), lh=30)}
  {lab("l-l", 60, 700, ["15%: from the", "circumflex"], cls="", lh=34)}
""")

save(68, "Coronary dominance", "68", [
 Q("The question. What does right-sided coronary dominance mean?",
   "**Right coronary dominance** means"),
 A("The correct answer is {reveal}B. {state}The R C A supplies the posterior descending artery, which in turn supplies the A V node.",
   ["The RCA supplies the conus branch", "The RCA supplies the PDA, which in turn supplies the AV node", "The RCA supplies the posterior septum",
    "The RCA supplies the SA node", "The RCA supplies > 75% of the right ventricle"], 1,
   "Dominance = who gives the **PDA**."),
 DIV,
 D("Decided at the back",
   "{a}Seen from behind, the right coronary and the circumflex both run in the atrioventricular groove towards the crux. {p}Whichever gives the posterior descending artery is dominant. In eighty-five percent, it is the right. {n}Near the crux, the dominant artery also supplies the A V node. {l}In the other fifteen percent, the circumflex gives it.",
   svg,
   [drw("#rca path", "a", dur=1.4, note="Posterior view: RCA and circumflex in the AV groove."), drw("#cx path", at=0.4, dur=1.4), show("#l-r", at=0.6), show("#l-c", at=1.0),
    drw("#pda path", "p", dur=1.4, note="Dominance: the artery that gives the PDA. Right in 85%."), show("#l-p", at=0.8),
    show("#avn", "n", pop=True, note="The AV nodal artery arises from the dominant artery."), show("#l-a", at=0.3),
    hide("#pda", "l", dur=0.5, note="Left dominance (about 15%): the circumflex gives the PDA."), show("#pdal", at=0.4, dur=0.6), hide("#l-p", dur=0.2), show("#l-l", at=0.6)],
   hidden=["#pdal", "#avn", "#l-r", "#l-c", "#l-p", "#l-a", "#l-l"]),
 P("Not what decides it",
   "{a}The conus branch, the sinus node branch, and most of the right ventricle come from the right coronary whatever the dominance. So they do not define it.",
   [I("a", "Conus, SA node, most of the RV: **not** dominance", icon="cross", tone="bad")]),
 R("Take home. {a}Follow the posterior descending artery to its origin. {answer}Right dominance means the R C A gives the P D A, which supplies the A V node.",
   [("a", "Dominant = gives the **PDA**")],
   "B · **RCA → PDA → AV node**"),
])
