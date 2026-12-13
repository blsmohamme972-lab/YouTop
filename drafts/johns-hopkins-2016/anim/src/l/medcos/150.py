from sb import *
from atlas import *

svg = SVG("-440 40 1600 1010", heart() + conduction() + f"""
  <g id="wave">{"".join(f'<circle cx="286" cy="326" r="{r}" fill="none" stroke="#E3A33B" stroke-width="4" opacity="{op}"/>' for r, op in ((60, .8), (110, .6), (160, .4), (210, .25)))}</g>
  <g id="sna">{tube("M200 420 C220 380 250 350 280 334", 7, "art", cap="round")}</g>
  <path id="amc" d="M600 430 L680 430" stroke="#2F7D5B" stroke-width="10" stroke-linecap="round"/>
  {lab("l-n", -420, 200, ["no special tract: the", "impulse spreads through", "ordinary atrial muscle"], (286, 326), "")}
  {lab("l-h", -420, 480, ["the bundle of His: the", "only normal bridge to", "the ventricles"], (498, 480), "good")}
  {lab("l-a", -420, 720, ["sinus node artery: from", "the right or circumflex"], (230, 380), "")}
  {lab("l-m", 860, 300, ["aortomitral", "continuity: no", "accessory pathways"], (680, 430), "good")}
""")

save(150, "The conduction system", "150", [
 Q("The question. Which statements about the anatomy of the conduction system are true?", "**Conduction system** anatomy: which are true?"),
 A("The answers are {reveal}A, C, D and E. {state}No special SA to AV tract, His the only bridge, no pathways at the aortomitral continuity, and the sinus node artery from the right or circumflex.",
   ["No special SA-to-AV tract", "AV node from the LAD", "His: the only normal bridge", "No pathways at the aortomitral continuity", "Sinus node artery: right or circumflex"], [0, 2, 3, 4], "**A, C, D, E**."),
 DIV,
 D("From node to node",
   "{n}In the book, there is no special tract between the sinus and AV nodes: the impulse spreads through ordinary atrial muscle. {h}The bundle of His is the only normal muscular bridge from atria to ventricles. {m}At the aortomitral continuity, atrium and ventricle do not meet, so accessory pathways cannot occur there. {a}The sinus node artery comes from the right coronary or the circumflex.",
   svg,
   [show("#wave", "n", dur=0.3), to("#wave", at=0.3, scale=1.3, svgOrigin="286 326", dur=1.2, repeat=1, yoyo=True, note="Spread through atrial muscle."), show("#l-n", at=0.6),
    pulse("#c-his", "h", times=3, scale=1.05, note="The bundle of His."), show("#l-h", at=0.4),
    show("#amc", "m", pop=True, note="Aortomitral continuity."), show("#l-m", at=0.4),
    show("#sna", "a", dur=0.6, note="The sinus node artery."), show("#l-a", at=0.4)],
   hidden=["#wave", "#sna", "#amc", "#l-n", "#l-h", "#l-a", "#l-m"]),
 WN("{b}The AV node is usually supplied by the right coronary artery, not the anterior descending.",
    [W("b", "AV node from the LAD", "Usually the **right** coronary.")]),
 R("Take home. {a}Atrial muscle carries it, His bridges it. {answer}A, C, D and E.",
   [("a", "**His**: the only bridge")],
   "A, C, D, E"),
])
