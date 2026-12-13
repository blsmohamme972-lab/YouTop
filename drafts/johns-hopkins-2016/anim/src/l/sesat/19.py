from sb import *
from atlas import *
from parts import lv_long, LVN, badge

FLAIL = "M600 300 C570 200 520 170 486 186"
svg = SVG("100 40 1300 880", DEFS + lv_long(LVN) + f"""
  <path id="jet" d="M470 320 C420 260 370 200 320 150" fill="none" stroke="#7F92D6" stroke-width="20" stroke-linecap="round" opacity=".8"/>
  <g id="bio"><path d="M300 300 L330 400 L570 400 L600 300 Z" fill="#F3DDC8" stroke="#B08A64" stroke-width="6"/><path d="M330 400 L350 440 M450 400 L450 446 M570 400 L550 440" stroke="#8C6A48" stroke-width="8" stroke-linecap="round"/><path d="M296 300 L604 300" stroke="#8F8A80" stroke-width="16" stroke-linecap="round"/></g>
  {badge("cabg", 900, 640, "CABG: LAD and right coronary", "#2F7D5B", 440)}
  {lab("l-r", 900, 260, ["a papillary muscle torn", "in infarcted muscle:", "the leaflet flails"], (520, 420), "bad")}
  {lab("l-v", 900, 480, ["chordal-sparing", "replacement"], (580, 380), "good")}
""")

save(19, "A torn papillary muscle", "19", [
 Q("The question. A sixty-year-old diabetic has acute pulmonary oedema from severe mitral regurgitation due to a ruptured papillary muscle. The right coronary is occluded and the LAD severely narrowed. What is best?", "**Papillary muscle rupture** + 2-vessel CAD?"),
 A("The answer is {reveal}A. {state}Chordal-sparing mitral valve replacement and bypass grafting.", ["Chordal-sparing MVR and CABG", "Neochords and undersized ring", "Stent the right coronary", "Percutaneous repair and IABP"], 0, "**A**."),
 DIV,
 D("Replace, spare, and graft",
   "{r}The papillary muscle has torn, in infarcted muscle. Its chords no longer hold the leaflet, which flails into the atrium. {v}Repair in dead tissue is unreliable, so the valve is replaced, keeping the remaining chordae to preserve the ventricle. {c}And grafts to the LAD and the right coronary, at the same operation, improve survival.",
   svg,
   [to("#pp", "r", y=-120, x=-30, dur=1.2), to("#post", attr={"d": FLAIL}, dur=1.2), to("#cp", attr={"d": "M486 186 L520 470"}, dur=1.2), show("#jet", at=1.0, dur=0.6, note="Flail leaflet: acute MR."), show("#l-r", at=0.6),
    hide("#jet", "v", dur=0.4), hide("#post", at=0.2, dur=0.3), hide("#ant", at=0.2, dur=0.3), show("#bio", at=0.5, dur=0.8, note="Chordal-sparing replacement."), show("#l-v", at=0.6),
    show("#cabg", "c", pop=True, note="With CABG.")],
   hidden=["#jet", "#bio", "#cabg", "#l-r", "#l-v"]),
 WN("{b}Neochords and a ring in infarcted tissue are unreliable. {c}A stent alone, {d}or a percutaneous repair with a balloon pump, does not fix the torn support of the valve.",
    [W("b", "Neochords and ring", "**Unreliable** in dead muscle."), W("c", "Stent the RCA", "Valve **untreated**."), W("d", "Percutaneous repair, IABP", "Torn support **not fixed**.")]),
 R("Take home. {a}Papillary rupture: chordal-sparing replacement with grafts. {answer}A.",
   [("a", "Papillary rupture: **MVR + CABG**")],
   "A"),
])
