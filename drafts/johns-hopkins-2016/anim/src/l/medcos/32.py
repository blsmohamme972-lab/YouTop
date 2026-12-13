from sb import *
from atlas import *
from parts import ta_heart, badge

svg = SVG("100 30 1200 940", ta_heart() + f"""
  <g id="bt">{tube("M516 112 C440 130 360 190 326 256", 20, "graft", cap="round")}</g>
  <g id="bd"><path d="M490 317 L544 357" stroke="#8F8A80" stroke-width="22" stroke-linecap="round"/><path d="M490 317 L544 357" stroke="#CBD0D5" stroke-width="12" stroke-linecap="round"/></g>
  {lab("l-f", 900, 560, ["no tricuspid valve:", "a muscular floor"], (330, 510), "bad")}
  {badge("b-1", 860, 120, "too little lung flow: shunt", "#2D6CB0")}
  {badge("b-2", 860, 190, "too much: band the artery", "#C0392B")}
  {badge("b-3", 860, 260, "balanced: observe", "#2F7D5B")}
""")

save(32, "Tricuspid atresia: the first month", "32", [
 Q("The question. In the first month of life, management of tricuspid atresia may include which?", "**Tricuspid atresia**, first month: which?"),
 A("The answers are {reveal}A, B and D. {state}A systemic-to-pulmonary shunt, observation, or pulmonary artery banding.",
   ["Systemic-to-pulmonary shunt", "Observation", "Bidirectional Glenn", "Pulmonary artery banding", "Fontan"], [0, 1, 3],
   "**Shunt**, **observe**, or **band**."),
 DIV,
 D("Match the lung flow",
   "{f}With no tricuspid valve, all the blood must cross the atrial septum. {s}If too little reaches the lungs, and the baby is blue, a shunt is made. {b}If too much, with heart failure, the pulmonary artery is banded. {o}If the flow is balanced, the baby is simply watched.",
   svg,
   [pulse("#floor", "f", times=2, scale=1.06, note="Tricuspid atresia: a muscular floor."), show("#l-f", at=0.3),
    show("#b-1", "s", pop=True, note="Inadequate pulmonary flow: systemic-to-pulmonary shunt."), show("#bt", at=0.4, dur=0.8),
    hide("#bt", "b", dur=0.3), show("#b-2", at=0.2, pop=True, note="Excessive pulmonary flow: PA band."), show("#bd", at=0.5, pop=True),
    hide("#bd", "o", dur=0.3), show("#b-3", at=0.2, pop=True, note="Balanced flow: observation.")],
   hidden=["#bt", "#bd", "#b-1", "#b-2", "#b-3", "#l-f"]),
 WN("{c}A Glenn waits until about three to six months, when the lung resistance has fallen. {e}The Fontan comes later still.",
    [W("c", "Bidirectional Glenn", "At **3 to 6 months**."), W("e", "Fontan", "**Later** still.")]),
 R("Take home. {a}Too little: shunt; too much: band; balanced: watch. {answer}A, B and D.",
   [("a", "**Shunt**, **band**, or watch")],
   "A, B, D"),
])
