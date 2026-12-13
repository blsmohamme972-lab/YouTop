from sb import *
from atlas import *
from parts import lv_long, LVD

svg = SVG("100 30 1240 900", DEFS + lv_long(LVD) + f"""
  <path id="ring" d="M210 300 L690 300" stroke="#8F8A80" stroke-width="16" stroke-linecap="round"/>
  <path id="jet" d="M452 400 C452 320 452 230 452 140" fill="none" stroke="#7F92D6" stroke-width="20" stroke-linecap="round" opacity=".8"/>
  <g id="bio"><path d="M300 300 L330 400 L570 400 L600 300 Z" fill="#F3DDC8" stroke="#B08A64" stroke-width="6"/><path d="M330 400 L350 440 M450 400 L450 446 M570 400 L550 440" stroke="#8C6A48" stroke-width="8" stroke-linecap="round"/><path d="M296 300 L604 300" stroke="#8F8A80" stroke-width="16" stroke-linecap="round"/></g>
  {lab("l-t", 860, 620, ["a dilated ventricle", "tethers the leaflets"], (598, 620), "bad")}
  {lab("l-r", 860, 260, ["the ring failed:", "a central leak remains"], (452, 220), "bad")}
  {lab("l-b", 860, 440, ["a bioprosthesis,", "keeping the chordae"], (580, 380), "good")}
""")

save(13, "When the ring is not enough", "13", [
 Q("The question. A seventy-two-year-old with an ejection fraction of thirty percent had three grafts and a twenty-eight millimetre complete ring for ischaemic mitral regurgitation. Off bypass, there is still moderate to severe central regurgitation. Back on bypass, what is best?", "Ring failed for **ischaemic MR**: next?"),
 A("The answer is {reveal}B. {state}Replace the ring with a bioprosthetic valve.", ["Edge-to-edge stitch", "Replace ring with a bioprosthesis", "Smaller 24 mm ring", "Revise the circumflex graft"], 1, "**B**."),
 DIV,
 D("Tethering beats the ring",
   "{t}In ischaemic regurgitation, the dilated ventricle pulls the papillary muscles apart and tethers the leaflets. {r}A ring that has already failed shows that the tethering is too strong to repair. {b}So the valve is replaced with a bioprosthesis, keeping the chordae, which preserves the shape and function of a weak ventricle.",
   svg,
   [pulse("#pa", "t", times=2, scale=1.08), pulse("#pp", at=0.0, times=2, scale=1.08), show("#l-t", at=0.4),
    show("#ring", "r", dur=0.5), show("#jet", at=0.6, dur=0.6, note="Central regurgitation persists."), show("#l-r", at=0.6),
    hide("#jet", "b", dur=0.4), hide("#ant", at=0.3, dur=0.4), hide("#post", at=0.3, dur=0.4), show("#bio", at=0.6, dur=0.8, note="Chordal-sparing bioprosthesis."), show("#l-b", at=0.8)],
   hidden=["#ring", "#jet", "#bio", "#l-t", "#l-r", "#l-b"]),
 WN("{c}A smaller ring tightens the annulus but does not release the tethering. {a}An edge-to-edge stitch adds stenosis without fixing the cause. {d}And a central jet is a valve problem: revising a graft will not help.",
    [W("c", "Smaller ring", "Tethering **not released**."), W("a", "Edge-to-edge stitch", "Adds **stenosis**."), W("d", "Revise the graft", "A **valve** problem.")]),
 R("Take home. {a}A failed ring in ischaemic MR: replace, sparing the chordae. {answer}B.",
   [("a", "Failed ring in IMR: **chordal-sparing replacement**")],
   "B"),
])
