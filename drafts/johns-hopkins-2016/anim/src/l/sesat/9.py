from sb import *
from atlas import *
from aorta import aorta, INN
from parts import badge

svg = SVG("60 0 1300 980", aorta() + f"""
  <g id="can">{tube("M150 360 C240 340 300 320 352 300", 14, "gold", cap="round")}</g>
  <ellipse id="hem" cx="370" cy="300" rx="70" ry="54" fill="#6E3C7A" fill-opacity=".75"/>
  <path id="flap" d="M374 620 L374 320 C380 150 660 150 666 320 L666 700" fill="none" stroke="#FBF9F4" stroke-width="6" stroke-dasharray="14 8"/>
  {badge("p300", 80, 440, "line pressure > 300", "#C0392B", 330)}
  <g id="axc">{tube("M60 150 C100 110 130 84 160 72", 14, "gold", cap="round")}</g>
  <path id="tf" d="M160 70 C280 60 360 70 390 110 L420 190 C520 130 660 160 680 320 L680 940" fill="none" stroke="none"/>
  {lab("l-d", 860, 340, ["a purple haematoma and", "high line pressure:", "an aortic dissection"], (420, 300), "bad")}
  {lab("l-a", 860, 160, ["right axillary artery:", "flow into the true lumen"], (200, 70), "good")}
""")

save(9, "A dissection at the cannula", "9", [
 Q("The question. During bypass grafting, the aortic cannula was hard to place. On bypass, the arterial line pressure stays above three hundred, and a purple haematoma grows around the cannula. What is the best next step?", "Haematoma and **high line pressure** at the cannula?"),
 A("The answer is {reveal}B. {state}A new arterial cannula in the right axillary artery.", ["New cannula elsewhere in the ascending aorta", "New cannula in the right axillary artery", "Remove it, convert to off-pump", "Larger cannula, same site"], 1, "**B**."),
 DIV,
 D("Pumping into the wrong channel",
   "{c}The cannula sits in the distal ascending aorta. {d}A line pressure that stays high, and a spreading purple haematoma, mean the cannula has dissected the aorta. Pumping now drives blood into the false lumen and extends the tear. {a}So inflow moves to the right axillary artery. It feeds the true lumen, flowing forwards, and allows brain perfusion if the arch must be repaired.",
   svg,
   [show("#can", "c", dur=0.6),
    show("#hem", "d", pop=True), show("#p300", at=0.4, pop=True), drw("#flap", at=0.8, dur=1.6, note="An iatrogenic dissection."), show("#l-d", at=0.8),
    hide("#can", "a", dur=0.4), show("#axc", at=0.4, dur=0.6), flow("#tf", at=0.8, count=4, dur=2.4, color="#C0392B", r=10), show("#l-a", at=0.8, note="Right axillary inflow.")],
   hidden=["#can", "#hem", "#flap", "#p300", "#axc", "#l-d", "#l-a"]),
 WN("{a}Another site in the ascending aorta, {d}or a larger cannula at the same site, keeps pumping into dissected aorta. {c}And going off-pump does not treat the dissection, which needs repair.",
    [W("a", "Another ascending site", "Still **dissected aorta**."), W("d", "Larger cannula, same site", "**Worse**."), W("c", "Convert to off-pump", "Dissection **untreated**.")]),
 R("Take home. {a}Cannula dissection: move inflow to the right axillary artery. {answer}B.",
   [("a", "Cannula dissection: **right axillary**")],
   "B"),
])
