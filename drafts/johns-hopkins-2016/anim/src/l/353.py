from sb import *
from atlas import *

AOD0 = "M420 520 C420 380 470 300 560 280 C660 260 720 330 720 460"; AOD1 = "M560 592 C560 430 540 310 600 284 C660 260 720 330 720 460"
BAR = "M300 450 C420 420 680 420 800 450"
BTN = lambda i, x, y: f'<g id="{i}"><circle cx="{x}" cy="{y}" r="17" fill="#F2D97E" stroke="#7A6520" stroke-width="4"/></g>'
svg = SVG("120 100 800 800", DEFS + f"""
  <g id="pab">{tube(BAR, 44, "ven", cap="round")}{tube("M560 520 L560 440", 54, "ven")}</g>
  {tube("M720 460 L720 880", 60, "art", cap="round")}
  {tube("M560 800 L560 580", 64, "ven", "rootp")}{tube("M420 820 L420 580", 64, "art", "roota")}
  <g id="bra">{tube("M420 582 L420 518", 64, "art")}</g><g id="brp">{tube("M560 582 L560 518", 54, "ven")}</g>
  <g id="aod">{tube(AOD0, 60, "art")}</g>
  <g id="paf">{tube("M420 592 L420 450", 54, "ven")}{tube(BAR, 44, "ven", cap="round")}</g>
  <g id="patch"><ellipse cx="398" cy="650" rx="15" ry="22" fill="#FBF9F4" stroke="#6F6A60" stroke-width="3"/><ellipse cx="444" cy="650" rx="15" ry="22" fill="#FBF9F4" stroke="#6F6A60" stroke-width="3"/></g>
  {BTN("b1", 392, 650)}{BTN("b2", 450, 650)}
  <text class="s" x="420" y="870" text-anchor="middle">from RV</text><text class="s" x="560" y="850" text-anchor="middle">from LV</text>
  {lab("l-t", 140, 180, ["Transposition:", "the aorta in front,", "from the right ventricle"], cls="bad")}
  {lab("l-c", 140, 180, ["Coronaries moved", "to the back root:", "the neoaorta"], cls="hl")}
  {lab("l-a", 140, 180, ["Distal aorta", "joined to it"], cls="hl")}
  {lab("l-l", 140, 180, ["Lecompte: the", "pulmonary arteries", "come to the front"], cls="good")}
""")

save(353, "Transposition of the great arteries", "74.4", [
 Q("The question. Which is not part of the surgical strategy for transposition of the great arteries without pulmonary stenosis?",
   "Which is **not** part of the arterial switch for TGA?"),
 A("The correct answer is {reveal}A. {state}The pulmonary artery is not translocated posteriorly. It is brought anterior.",
   ["The PA is translocated posteriorly", "The distal aorta is anastomosed to the proximal PA", "The neoaorta is reconstructed prior to translocating the coronary arteries",
    "The proximal aorta is reconstructed using autologous pericardium", "The VSD is closed transatrially"], 0,
   "The pulmonary artery is brought **anterior** (Lecompte), not posterior."),
 DIV,
 D("The arterial switch",
   "{t}In transposition, the aorta lies in front and rises from the right ventricle. The pulmonary artery lies behind it, from the left ventricle. {d}Both great arteries are divided. {c}The coronary arteries are moved, on buttons, to the root at the back, which becomes the new aorta. {a}The distal aorta is joined to it. {l}Then the Lecompte manoeuvre: the pulmonary bifurcation is brought in front of the aorta, and joined to the old aortic root, patched with pericardium.",
   svg,
   [show("#l-t", "t", note="TGA: aorta anterior from the right ventricle, pulmonary artery posterior."),
    hide("#bra, #brp", "d", dur=0.5, note="Both great arteries are transected."),
    to("#b1", "c", x=146, y=10, dur=1.2, note="The coronary buttons go to the posterior root: the neoaorta."), to("#b2", x=132, y=10, dur=1.2), show("#patch", at=0.6, dur=0.6), hide("#l-t", dur=0.2), show("#l-c", at=0.3),
    to("#aod path", "a", attr={"d": AOD1}, dur=1.4, ease="power2.inOut", note="The distal aorta is anastomosed to the old pulmonary root."), hide("#l-c", dur=0.2), show("#l-a", at=0.3),
    hide("#pab", "l", dur=0.8, note="Lecompte manoeuvre: the pulmonary arteries are brought anterior to the aorta."), show("#paf", at=0.6, dur=1.0), hide("#l-a", dur=0.2), show("#l-l", at=0.5)],
   hidden=["#paf", "#patch", "#l-t", "#l-c", "#l-a", "#l-l"]),
 P("The other steps are real",
   "{a}The old aortic root is patched with the child's own pericardium, and becomes the new pulmonary root. {b}A ventricular septal defect is closed, usually through the right atrium.",
   [I("a", "Old aortic root: **pericardial patch**, new pulmonary root", icon="check"), I("b", "VSD: closed through the **right atrium**", icon="check")]),
 R("Take home. {a}In the switch, the pulmonary arteries end up in front of the aorta. {answer}Translocating the pulmonary artery posteriorly is not part of the operation.",
   [("a", "Lecompte: pulmonary arteries **in front**")],
   "A · **The PA is not moved posteriorly**"),
])
