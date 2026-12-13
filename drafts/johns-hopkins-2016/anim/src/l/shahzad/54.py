from sb import *
from atlas import *
from parts import sector

C = (520, 480); R1, R2 = 150, 260
seg = lambda i, a1, a2, f="#E7A193": f'<path id="{i}" d="{sector(*C, R1, R2, a1, a2)}" fill="{f}" stroke="#A9574A" stroke-width="3"/>'
DEAD = "#6E3A33"
svg = SVG("60 120 940 760", DEFS + f"""
  <path d="M{C[0] - 250} {C[1] - 170} C{C[0] - 420} {C[1] - 80} {C[0] - 420} {C[1] + 110} {C[0] - 240} {C[1] + 180} C{C[0] - 300} {C[1] + 60} {C[0] - 300} {C[1] - 60} {C[0] - 250} {C[1] - 170} Z" fill="{BLUE}" stroke="#A9574A" stroke-width="4"/>
  {seg("ant", 45, 135)}{seg("as", 135, 180)}{seg("ps", 180, 225)}{seg("inf", 225, 315)}{seg("lat", -45, 45)}
  <circle cx="{C[0]}" cy="{C[1]}" r="{R1}" fill="{RED}" stroke="#A9574A" stroke-width="3"/>
  <text class="s" x="{C[0]}" y="{C[1] - 196}" text-anchor="middle">anterior</text><text class="s" x="{C[0] + 205}" y="{C[1] + 10}" text-anchor="middle">lateral</text>
  <text class="s" x="{C[0]}" y="{C[1] + 214}" text-anchor="middle">inferior</text><text class="s" x="{C[0] - 205}" y="{C[1] - 40}" text-anchor="middle">septum</text>
  <text class="s" x="{C[0] - 340}" y="{C[1] + 10}" text-anchor="middle">RV</text>
  {lab("l-c", 600, 180, ["circumflex blocked"], (760, 360), "bad", frm=(700, 196))}
  {lab("l-d", 580, 820, ["left dominant: the circumflex", "also gives the PDA"], cls="bad", lh=34)}
  {lab("l-s", 80, 180, ["apex, anterior septum:", "LAD, spared"], cls="good", lh=34)}
""")

save(54, "Coronary anatomy", "54", [
 Q("The question. A man has an occlusion at the origin of the left circumflex artery, and a left dominant coronary circulation. Where has necrosis most likely occurred?",
   "Occlusion at the origin of the **circumflex**, **left dominant** circulation. Where is the infarct?", facts=["Circumflex: occluded at its origin", "Left dominant"]),
 A("The correct answer is {reveal}B. {state}The lateral left ventricular wall, and the posterior portion of the septum.",
   ["Apex of LV and anterior septum", "Lateral LV wall and posterior septum", "Lateral wall only", "Posterior septum only", "Right ventricular wall"], 1,
   "**Lateral wall** and **posterior septum**."),
 DIV,
 D("A slice of the ventricles",
   "{c}This is a cross-section of the ventricles. The circumflex supplies the lateral wall, so a block at its origin kills it. {d}In a left dominant heart, about eight percent, the circumflex goes on to give the posterior descending artery, whose septal branches feed the back of the septum. So that dies too. {s}The apex and the anterior septum belong to the L A D, and are spared. In a right dominant heart, the lateral wall alone would be lost.",
   svg,
   [to("#lat", "c", fill=DEAD, dur=1.2, note="Circumflex territory: the lateral (posterolateral) wall."), show("#l-c", at=0.3),
    to("#ps", "d", fill=DEAD, dur=1.2, note="Left dominance: the circumflex gives the PDA, supplying the posterior septum."), to("#inf", at=0.6, fill=DEAD, dur=1.2), show("#l-d", at=0.4),
    pulse("#ant, #as", "s", times=2, scale=1.02, note="LAD territory spared; right dominance would leave only the lateral wall."), show("#l-s", at=0.4)],
   hidden=["#l-c", "#l-d", "#l-s"]),
 WN("Why not the others? {a}The apex and anterior septum are the L A D's. {c}The lateral wall alone fits a right dominant heart. {e}And the right ventricle is fed by the right coronary.",
    [W("a", "A · apex, anterior septum", "the **LAD**"), W("c", "C · lateral only", "if **right** dominant"), W("e", "E · RV wall", "the **RCA**")]),
 R("Take home. {a}Dominance decides who feeds the back of the septum. {answer}The lateral left ventricular wall and the posterior septum are lost.",
   [("a", "Left dominant: **Cx → PDA**")],
   "B · **Lateral wall + posterior septum**"),
])
