from sb import *
from atlas import *
from parts import clock

IC = "".join(f'<path d="M780 {y} C830 {y - 10} 870 {y} 900 {y + 10}" fill="none" stroke="#C0392B" stroke-width="9" stroke-linecap="round"/>' for y in (600, 680, 760, 840))
svg = SVG("-60 40 1080 900", coarct() + f"""
  <rect x="900" y="560" width="44" height="360" rx="20" fill="#F2E4B8" stroke="#A8935F" stroke-width="4"/>
  <rect id="cord" x="900" y="560" width="44" height="360" rx="20" fill="#7C8592" opacity="0"/>
  <text class="mono" x="922" y="545" text-anchor="middle">CORD</text>
  <g id="ic">{IC}</g>
  <path id="tear" d="M690 480 L720 470 L705 495 L735 490" fill="none" stroke="#25282D" stroke-width="7" stroke-linecap="round"/>
  <g id="c1"><rect x="650" y="372" width="180" height="22" rx="10" fill="#4E545B"/></g>
  <g id="c2"><rect x="650" y="552" width="180" height="22" rx="10" fill="#4E545B"/></g>
  <path id="sh" d="M640 300 C520 360 520 640 700 700" fill="none" stroke="#8C7A46" stroke-width="16" stroke-linecap="round"/>
  {clock(120, 700, 90, "clamp time", 180, "ck")}
  {lab("l-t", -40, 120, ["A tear at the", "isthmus is repaired", "between two clamps"], (720, 480), "", frm=(200, 140))}
  {lab("l-i", -40, 120, ["Below the clamp, the", "intercostal arteries to", "the spinal cord lose flow"], (840, 680), "bad", frm=(300, 140))}
  {lab("l-s", -40, 120, ["Under 30 minutes: no", "shunt. Longer: a shunt", "or distal bypass"], cls="good")}
""")

save(107, "Traumatic aortic transection", "107", [
 Q("The question. What is the most important factor to consider in repairing a traumatic transection of the thoracic aorta?",
   "Repair of **traumatic aortic transection**: the most important factor?"),
 A("The correct answer is {reveal}B. {state}The risk of paraplegia.",
   ["Timing of repair", "Risk of paraplegia", "Coronary artery disease", "Renal failure", "Age of the patient"], 1,
   "The **risk of paraplegia**."),
 DIV,
 D("The cord below the clamp",
   "{t}The repair usually means cross-clamping the descending aorta, above and below the tear. {i}Below the clamp, the spinal cord loses part of its blood supply, which comes through intercostal branches of the aorta. {s}Under 30 minutes of clamping, no shunt is used. Over 30 minutes, a shunt or a distal bypass keeps blood flowing beyond the clamp. Never underestimate the clamp time.",
   svg,
   [hide("#co", dur=0.01), show("#tear", "t", pop=True, note="Isthmic transection."), show("#c1", at=0.4, pop=True), show("#c2", at=0.6, pop=True), show("#l-t", at=0.3),
    to("#ic path", "i", stroke="#7C8592", dur=1.2, note="Clamping interrupts intercostal flow to the spinal cord."), to("#cord", at=0.6, opacity=0.6, dur=1.6), hide("#l-t", dur=0.2), show("#l-i", at=0.3),
    to("#ckh", "s", rotation=180, svgOrigin="120 700", dur=2.0, note="Clamp time > 30 min: shunt or left-heart/femoral bypass."), show("#ck", at=0.01), show("#sh", at=1.4, dur=0.8), to("#ic path", at=2.4, stroke="#C0392B", dur=1.0), to("#cord", at=2.4, opacity=0, dur=1.0), hide("#l-i", dur=0.2), show("#l-s", at=0.3)],
   hidden=["#tear", "#c1", "#c2", "#sh", "#ck", "#l-t", "#l-i", "#l-s"]),
 P("Paraplegia can come late",
   "{a}Paraplegia may appear at once, {b}or only hours or days later.",
   [I("a", "**Immediate**", tone="bad", icon="alert"), I("b", "or **delayed**: hours to days", tone="bad", icon="alert")]),
 R("Take home. {a}Clamping the descending aorta starves the cord. {answer}The risk of paraplegia matters most.",
   [("a", "Clamp > 30 min: **shunt or bypass**")],
   "B · **Risk of paraplegia**"),
])
