from sb import *
from atlas import *
from parts import SVG_RCA

svg = SVG("-190 0 1120 980", ext() + f"""
  <g id="vg">{tube("M440 300 C320 380 290 560 340 690", 14, "ven", cap="round")}</g>
  <g id="lc">{tube("M720 110 C840 260 870 440 830 600", 12, "art", cap="round")}</g>
  <g id="st"><rect x="470" y="20" width="70" height="900" rx="30" fill="#EDE6D6" stroke="#9C9384" stroke-width="5" opacity=".85"/></g>
  <path id="saw" d="M505 20 L505 920" stroke="#C0392B" stroke-width="6" stroke-dasharray="16 12"/>
  {lab("l-s", -170, 110, ["The saw passes in the", "midline, just in front", "of whatever lies there"], cls="")}
  {lab("l-d", -170, 110, ["at risk: a big right", "ventricle or atrium, a", "6 cm aorta, a vein graft", "across the front"], cls="bad")}
  {lab("l-l", -170, 110, ["A mammary graft to the", "circumflex runs at the", "side: out of the way"], (840, 400), "good", frm=(100, 150))}
""")

save(100, "Redo sternotomy", "100", [
 Q("The question. Which of these does not increase the risk of re-entry at a redo median sternotomy?",
   "Redo sternotomy: which does **not** add risk at **re-entry**?"),
 A("The correct answer is {reveal}C. {state}A patent in-situ LIMA to the circumflex.",
   ["Patent vein graft to the RCA", "RV enlargement", "Patent in-situ LIMA to the circumflex", "RA enlargement", "A 6 cm ascending aorta"], 2,
   "A **LIMA to the circumflex** lies at the side."),
 DIV,
 D("What lies under the saw",
   "{s}At a redo sternotomy the saw passes in the midline, just in front of whatever lies behind the breastbone. {d}An enlarged right ventricle or atrium is pressed against the bone, and so is a six-centimetre aorta. A vein graft to the right coronary crosses the front. All are easily cut. {l}A mammary graft to the circumflex runs at the side, well away from the midline, so it adds no risk.",
   svg,
   [show("#st", "s", dur=0.6, note="Resternotomy: the oscillating saw in the midline."), drw("#saw", at=0.4, dur=1.0), show("#l-s", at=0.3),
    pulse("#vent, #ra, #ao", "d", times=2, scale=1.03, note="Structures adherent to the posterior sternum: RV, RA, dilated aorta, crossing grafts."), show("#vg", at=0.6, dur=0.6), pulse("#vg", at=1.0, times=2), hide("#l-s", dur=0.2), show("#l-d", at=0.3),
    show("#lc", "l", dur=0.8, note="In-situ LIMA to the circumflex: lateral course, away from the midline."), hide("#l-d", dur=0.2), show("#l-l", at=0.3)],
   hidden=["#st", "#vg", "#lc", "#l-s", "#l-d", "#l-l"]),
 CMP("It depends where the mammary goes",
   "{a}To the circumflex, the mammary graft lies at the side: safe. {b}To the anterior descending artery, it crosses behind the sternum, and is very much at risk.",
   SIDE("a", "LIMA to circumflex", "good", ["**lateral**", "away from the saw"]),
   SIDE("b", "LIMA to LAD", "bad", ["crosses **behind the sternum**", "high risk at re-entry"])),
 R("Take home. {a}Anything in the midline behind the sternum is at risk. {answer}A LIMA to the circumflex is not.",
   [("a", "Re-entry risk: what lies **in the midline**")],
   "C · **Patent LIMA to the circumflex**"),
])
