from sb import *
from atlas import *
from valves import mitral

CAL = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#F4EFD9" stroke="#9A8F6A" stroke-width="3"/>' for x, y, r in ((330, 420, 22), (380, 400, 16), (520, 410, 20), (570, 430, 14), (420, 520, 18), (500, 530, 22), (300, 500, 14), (600, 500, 16)))
svg = SVG("60 160 1200 640", mitral() + f"""
  <g id="ring"><ellipse cx="450" cy="460" rx="214" ry="138" fill="none" stroke="#4E545B" stroke-width="12" stroke-dasharray="40 10"/></g>
  <path id="ch" d="M450 380 C470 330 500 300 520 280" fill="none" stroke="#C0392B" stroke-width="6" stroke-linecap="round"/>
  <g id="cal">{CAL}</g>
  {lab("l-r", 760, 260, ["a dilated annulus, a", "ruptured chord:", "usually repaired"], (520, 300), "good")}
  {lab("l-c", 760, 520, ["extensive calcium: a", "repair will not hold,", "so replace it"], (600, 500), "bad")}
""")

save(75, "Repair or replace the mitral valve", "75", [
 Q("The question. Which is a relative indication for mitral replacement rather than repair?", "Mitral **replace** rather than **repair**?"),
 A("The answer is {reveal}A. {state}Extensive leaflet calcification.", ["Extensive leaflet calcification", "Mitral regurgitation", "Ruptured chord, anterior leaflet", "Significant annular dilatation"], 0,
   "**Extensive calcification**."),
 DIV,
 D("Stone does not stitch",
   "{r}Most leaking mitral valves can be repaired: a ruptured chord is replaced or the leaflet resected, and a dilated annulus is reshaped with a ring. {c}But when the leaflets are heavily calcified, stitches will not hold, and the valve is replaced.",
   svg,
   [drw("#ch", "r", dur=0.6, note="Ruptured chorda: repairable."), show("#ring", at=0.8, dur=0.8, note="Annuloplasty ring for a dilated annulus."), show("#l-r", at=0.6),
    hide("#ring", "c", dur=0.3), hide("#ch", "c", dur=0.3), show("#cal", "c", at=0.3, dur=1.2, note="Extensive calcification: replace."), show("#l-c", at=0.8)],
   hidden=["#ring", "#ch", "#cal", "#l-r", "#l-c"]),
 P("Why repair is preferred",
   "{v}Repair keeps the valve and its chords, so the ventricle works better. {w}And it avoids lifelong warfarin. {m}Regurgitation, a ruptured anterior chord, or a dilated annulus are all usually repairable.",
   [I("v", "Preserves ventricular function", "", "good"), I("w", "No lifelong anticoagulation", "", "good"), I("m", "B, C, D: usually repairable", "not reasons to replace", "")]),
 R("Take home. {a}Repair whenever you can; calcium forces replacement. {answer}Extensive leaflet calcification.",
   [("a", "**Calcified** leaflets: replace")],
   "A · **Calcification**"),
])
