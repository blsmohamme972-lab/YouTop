from sb import *
from atlas import *

AP = "M920 700 L950 700 C960 620 990 600 1010 620 L1020 650 C1030 560 1060 540 1080 600 C1090 650 1110 690 1130 700 L1160 700 C1170 620 1200 600 1220 620"
svg = SVG("-60 30 1500 900", ext() + f"""
  <g id="bal"><ellipse cx="760" cy="350" rx="22" ry="120" fill="#E9F0F6" stroke="#2D6CB0" stroke-width="5" opacity=".95"/></g>
  <path id="cor" d="M470 440 C440 470 420 500 400 540" fill="none" stroke="none"/>
  <path id="lad2" d="M650 500 C672 582 676 722 628 872" fill="none" stroke="none"/>
  <path id="ap" d="{AP}" fill="none" stroke="#25282D" stroke-width="5"/>
  <text id="ta" class="good" x="1060" y="530" text-anchor="middle">augmented diastole</text>
  {lab("l-i", 910, 160, ["inflates in diastole:", "more coronary flow"], (760, 300), "good")}
  {lab("l-d", 910, 340, ["deflates before systole:", "less afterload, lower", "end-diastolic pressure"], (760, 440), "good")}
""")

save(104, "What the balloon pump does", "104", [
 Q("The question. Which are physiologic benefits of intra-aortic balloon counterpulsation for an ischaemic ventricle?", "**IABP**: benefits to the ischaemic ventricle?"),
 A("The answers are {reveal}B, C and D. {state}Less afterload, more coronary flow, and a lower end-diastolic pressure.",
   ["Preload reduction", "Afterload reduction", "Coronary flow enhancement", "Lower LV end-diastolic pressure"], [1, 2, 3], "**B, C, D**."),
 DIV,
 D("Counterpulsation",
   "{i}The balloon sits in the descending aorta. It inflates in diastole, raising the diastolic pressure and pushing more blood into the coronary arteries. {d}It deflates just before systole, so the ventricle ejects against a lower pressure: less afterload. {e}Emptying more easily, the ventricle's end-diastolic pressure falls.",
   svg,
   [show("#bal", "i", dur=0.4), to("#bal ellipse", at=0.3, attr={"rx": 44}, dur=0.5, repeat=3, yoyo=True, note="Diastolic inflation: coronary perfusion up."), flow("#lad2", at=0.6, count=5, dur=1.4, color="#C0392B", r=8), show("#l-i", at=0.6),
    drw("#ap", at=1.6, dur=1.6), show("#ta", at=2.6),
    to("#bal ellipse", "d", attr={"rx": 10}, dur=0.4, note="Presystolic deflation: afterload down."), show("#l-d", at=0.4),
    pulse("#vent", "e", times=2, scale=1.02, note="Lower LV end-diastolic pressure.")],
   hidden=["#bal", "#ap", "#ta", "#l-i", "#l-d"]),
 WN("{a}Lowering preload is not a direct effect of the balloon.",
    [W("a", "Preload reduction", "**Not** a direct effect.")]),
 R("Take home. {a}Up in diastole, down before systole. {answer}B, C and D.",
   [("a", "IABP: **afterload down**, **coronary flow up**")],
   "B, C, D"),
])
