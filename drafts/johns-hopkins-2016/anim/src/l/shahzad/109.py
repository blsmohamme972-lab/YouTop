from sb import *
from atlas import *
from parts import badge

def la_trace(x0, y, n, v):
    d = f"M{x0} {y}"
    for i in range(n): d += f" l30 -14 l24 14 l20 6 q24 {-v} 50 {-v} q26 0 46 {v} l40 -4"
    return d
svg = SVG("-190 40 1120 1060", heart() + f"""
  <g id="ring"><ellipse cx="655" cy="456" rx="58" ry="15" fill="none" stroke="#4E545B" stroke-width="9"/></g>
  <path id="jet" d="M650 600 C652 540 655 490 660 440 C665 400 680 350 700 310" fill="none" stroke="none"/>
  <g id="tr"><rect x="-170" y="940" width="1080" height="120" rx="14" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/>
   <path id="small" d="{la_trace(-150, 1030, 3, 24)}" fill="none" stroke="#2D6CB0" stroke-width="4"/>
   <path id="big" d="{la_trace(-150, 1030, 3, 76)}" fill="none" stroke="#C0392B" stroke-width="5" opacity="0"/>
   <text class="mono" x="890" y="1050" text-anchor="end">LEFT ATRIAL PRESSURE</text></g>
  {badge("b-b", -170, 860, "back on bypass: look again", "#2F7D5B")}
  {lab("l-r", -170, 110, ["Barlow's valve: bulky,", "billowing leaflets,", "repaired with a ring"], (655, 456), "", frm=(100, 200))}
  {lab("l-v", -170, 110, ["Large v waves after", "the repair: the valve", "may still leak"], cls="bad")}
  {lab("l-g", -170, 110, ["The repair can still", "be fixed"], cls="good")}
""")

save(109, "Mitral valve repair", "109", [
 Q("The question. After a mitral repair for Barlow's disease and weaning from bypass, the left atrial waveform shows large v waves. What is the next step?",
   "After **mitral repair** for **Barlow's**: large **v waves**. Next step?"),
 A("The correct answer is {reveal}A. {state}Return to cardiopulmonary bypass.",
   ["Return to bypass", "Diuretic", "Afterload reduction", "Balloon pump", "Adrenaline"], 0,
   "Go **back on bypass**."),
 DIV,
 D("The tracing says it leaks",
   "{r}In Barlow's disease the leaflets are bulky and billowing, and the valve is usually repaired. {v}Large v waves in the left atrial tracing after a repair may mean that the valve still leaks. {g}Return to bypass, and look at the repair again, while it can still be fixed.",
   svg,
   [show("#ring", "r", pop=True, note="Barlow's disease: mitral repair with annuloplasty."), show("#tr", at=0.4), show("#l-r", at=0.3),
    hide("#small", "v", dur=0.4, note="Large v waves: possible residual MR."), to("#big", at=0.3, opacity=1, dur=0.6), flow("#jet", at=0.6, until="g", count=6, dur=1.4, color="#C0392B", r=9), hide("#l-r", dur=0.2), show("#l-v", at=0.3),
    show("#b-b", "g", pop=True, note="Re-institute bypass and re-evaluate the repair (with TOE)."), hide("#l-v", dur=0.2), show("#l-g", at=0.3)],
   hidden=["#ring", "#tr", "#b-b", "#l-r", "#l-v", "#l-g"]),
 WN("Why not the others? {b}Diuretics, {c}afterload reduction, {d}a balloon pump {e}or adrenaline only treat the effects of a leaking valve that can still be fixed.",
    [W("b", "B · diuretic", "treats the **effect**"), W("c", "C · afterload", "treats the **effect**"), W("d", "D · balloon pump", "treats the **effect**"), W("e", "E · adrenaline", "treats the **effect**")]),
 P("After a replacement it is different",
   "{a}After mitral valve replacement, the left atrial pressure and v waves are often high anyway. {b}So there, they are not a reliable sign of a leak.",
   [I("a", "After **replacement**: v waves often high anyway"), I("b", "Not a reliable sign **there**")]),
 R("Take home. {a}Big v waves after a repair suggest a residual leak. {answer}Go back on bypass and look again.",
   [("a", "After repair: **v waves** mean look again")],
   "A · **Return to bypass**"),
])
