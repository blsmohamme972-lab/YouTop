from sb import *
from atlas import *
from parts import lv_long, LVN, badge

GY, GH = 420, 320
svg = SVG("-190 20 1200 900", f"""
  {tube("M250 300 C230 220 190 120 140 40", 90, "art", "aor", cap="butt")}
  {lv_long()}
  <path id="jet" d="M250 300 C300 380 360 460 420 600" fill="none" stroke="none"/>
  {gauge("lp", 760, GY, 90, GH, "#C0392B", "LV diastolic", 0.2)}
  {badge("b-p", 590, 820, "pulse pressure: narrow", "#C0392B")}
  {lab("l-n", 670, 110, ["A sudden leak into a", "normal-sized ventricle", "that had no time to adapt"], (420, 600), "", frm=(660, 120))}
  {lab("l-p", 670, 110, ["its diastolic pressure", "shoots up"], cls="bad")}
  {lab("l-m", 670, 110, ["the mitral valve closes", "early: a soft first sound"], (450, 320), "hl", frm=(660, 120))}
  {lab("l-w", 670, 110, ["aortic diastolic meets", "the high LV pressure:", "no wide pulse pressure"], cls="good")}
""")

save(116, "Acute aortic regurgitation", "116", [
 Q("The question. Which statement about acute severe aortic regurgitation is correct?",
   "Which is correct about **acute severe aortic regurgitation**?"),
 A("The correct answer is {reveal}D. {state}A wide pulse pressure is not seen.",
   ["Well tolerated with pressure-overload hypertrophy", "Cardiomegaly is characteristic", "Forward stroke volume rises", "Wide pulse pressure is not seen", "S1 is louder"], 3,
   "**No wide pulse pressure**."),
 DIV,
 D("A small ventricle, suddenly flooded",
   "{n}In acute severe regurgitation, a large volume suddenly enters a left ventricle of normal size and stiffness, which has had no time to adapt. {p}On the steep part of its curve, its diastolic pressure rises fast, and so does the left atrial pressure. {m}The high pressure closes the mitral valve early, so the first sound is soft. {w}And the aortic diastolic pressure falls to meet the high ventricular pressure, so there is no wide pulse pressure.",
   svg,
   [flow("#jet", "n", until="w", count=8, dur=1.2, color="#C0392B", r=10, note="Acute AR: a non-dilated, non-compliant LV."), show("#l-n", at=0.3),
    to("#lpf", "p", attr=gset(GY, GH, 0.9), dur=2.0, note="Rapid, marked rise in LVEDP and LA pressure."), hide("#l-n", dur=0.2), show("#l-p", at=0.3),
    pulse("#ant, #post", "m", times=2, note="Premature mitral closure: soft S1."), hide("#l-p", dur=0.2), show("#l-m", at=0.3),
    show("#b-p", "w", pop=True, note="Aortic diastolic equilibrates with LVEDP: no wide pulse pressure."), hide("#l-m", dur=0.2), show("#l-w", at=0.3)],
   hidden=["#b-p", "#l-n", "#l-p", "#l-m", "#l-w"]),
 CMP("Acute is not chronic",
   "{a}In acute regurgitation the heart is not enlarged, forward stroke volume falls, and tachycardia tries to keep the output up. A thick, hypertrophied ventricle tolerates it even worse. {b}The big heart and the wide pulse pressure belong to chronic regurgitation.",
   SIDE("a", "Acute", "bad", ["normal-sized LV", "**forward SV falls**", "soft S1, narrow pulse pressure"]),
   SIDE("b", "Chronic", "good", ["**cardiomegaly**", "**wide** pulse pressure"])),
 R("Take home. {a}A ventricle with no time to dilate cannot accept the leak quietly. {answer}In acute severe AR, a wide pulse pressure is not seen.",
   [("a", "Acute AR: **high LVEDP**, early mitral closure")],
   "D · **No wide pulse pressure**"),
])
