from sb import *
from atlas import *
from parts import axes

svg = SVG("60 100 1220 820", axes(160, 760, 1160, 180, "time on bypass", "") + f"""
  <rect id="ear" x="160" y="180" width="300" height="580" fill="#2F7D5B" fill-opacity=".08"/>
  <text id="te" class="good" x="310" y="210" text-anchor="middle">first minutes</text>
  <path id="pl" d="M180 300 L1140 300" fill="none" stroke="#C0392B" stroke-width="6"/>
  <path id="pu" d="M180 300 q20 -40 40 0 q20 -40 40 0" fill="none" stroke="#C0392B" stroke-width="6"/>
  <text id="t1" class="s" x="300" y="280">flow: nonpulsatile</text>
  <path id="plt" d="M180 420 C260 420 300 500 460 520 L1140 540" fill="none" stroke="#C3952E" stroke-width="6"/><text id="t2" class="s" x="480" y="500">platelets fall</text>
  <path id="svr" d="M180 600 C240 600 280 680 460 690 L1140 680" fill="none" stroke="#2D6CB0" stroke-width="6"/><text id="t3" class="s" x="480" y="670">resistance falls (thinner blood)</text>
  <path id="isf" d="M180 740 L560 740 C760 730 900 600 1140 560" fill="none" stroke="#6B4160" stroke-width="6" stroke-dasharray="14 8"/><text id="t4" class="bad" x="820" y="540">interstitial fluid: later</text>
""")

save(103, "The first minutes of bypass", "103", [
 Q("The question. Which does not typically occur in the first few minutes of cardiopulmonary bypass?", "**First minutes of bypass**: which does **not** occur?"),
 A("The answer is {reveal}A. {state}An increase in interstitial fluid.", ["Interstitial fluid increases", "Flow becomes nonpulsatile", "Platelets fall", "Complement is activated", "Vascular resistance falls"], 0,
   "**Interstitial fluid** rises later."),
 DIV,
 D("Early and late",
   "{p}As bypass starts, the flow becomes nonpulsatile. {l}Platelets fall, by dilution and by sticking to the circuit, and complement is activated. {r}Systemic vascular resistance falls, mainly because the diluted blood is thinner. {i}The rise in interstitial fluid comes later, from capillary leak and haemodilution.",
   svg,
   [show("#ear", "p", dur=0.4), show("#te", at=0.2), drw("#pu", at=0.2, dur=0.4), drw("#pl", at=0.6, dur=1.2, note="Nonpulsatile flow."), show("#t1", at=0.6),
    drw("#plt", "l", dur=1.2, note="Platelets fall; complement activated."), show("#t2", at=0.6),
    drw("#svr", "r", dur=1.2, note="SVR falls with haemodilution."), show("#t3", at=0.6),
    drw("#isf", "i", dur=1.6, note="Interstitial fluid rises later."), show("#t4", at=1.0)],
   hidden=["#ear", "#te", "#pl", "#pu", "#t1", "#plt", "#t2", "#svr", "#t3", "#isf", "#t4"]),
 P("In the first minutes",
   "{a}Nonpulsatile flow, falling platelets, complement activation, and falling resistance all happen early. {b}Only the fluid shift into the tissues takes longer.",
   [I("a", "Early: B, C, D, E", "all typical", "good"), I("b", "Later: interstitial fluid", "the exception", "bad")]),
 R("Take home. {a}The leak comes later. {answer}An increase in interstitial fluid.",
   [("a", "Interstitial fluid: **later**")],
   "A · **Interstitial fluid**"),
])
