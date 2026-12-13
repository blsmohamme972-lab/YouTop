from sb import *
from atlas import *
from parts import badge
from opcab import opcab

GY, GH = 300, 400
svg = SVG("-200 0 1640 960", opcab() + gauge("p1", 1040, GY, 110, GH, "#C0392B", "on pump", 0.02) + gauge("p2", 1220, GY, 110, GH, "#5B6EBA", "off pump", 0.02) + f"""
  <text class="s" x="1185" y="250" text-anchor="middle">grafts open at 6 months</text>
  <text id="t1" x="1095" y="{GY - 14}" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#C0392B">86%</text>
  <text id="t2" x="1275" y="{GY - 14}" text-anchor="middle" style="font-size:32px;font-weight:700;fill:#5B6EBA">79%</text>
  {lab("l-d", 960, 90, ["DOORS: 900 patients", "over 70 years old"], cls="hl")}
""")

save(197, "DOORS: on or off pump", "197", [
 Q("The question. The Danish On-pump versus Off-pump Randomisation Study compared the two in older patients. Which statement is correct?",
   "**DOORS** trial, on vs off pump: which is correct?"),
 A("The correct answer is {reveal}C. {state}Both groups showed a significant improvement in self-assessed quality of life.",
   ["Primary end point: graft patency", "Lower 6-month mortality off pump", "Quality of life improved in both groups", "Patients 80 and over", "No difference in open grafts"], 2,
   "**Quality of life** improved in both."),
 DIV,
 D("Older hearts, two ways",
   "{d}DOORS randomised nine hundred patients older than seventy. {o}Some were operated on pump, with the heart stopped. {f}The others off pump, on the beating heart. {g}At six months, more grafts were open after on-pump surgery: 86 against 79 percent.",
   svg,
   [show("#l-d", "d", note="900 patients > 70 years, randomised."), drw("#gr path", at=0.4, dur=1.4, stagger=0.3),
    show("#pump", "o", dur=0.8, note="On pump: cardiopulmonary bypass."),
    hide("#pump", "f", dur=0.5), show("#stab", at=0.4, dur=0.6, note="Off pump: beating heart."), pulse("#vent", at=0.8, times=3, scale=1.03),
    to("#p1f", "g", attr=gset(GY, GH, 0.86), dur=1.4, note="Open grafts at 6 months: 86% on pump vs 79% off pump (significant)."), show("#t1", at=1.2), to("#p2f", at=1.4, attr=gset(GY, GH, 0.79), dur=1.2), show("#t2", at=2.4)],
   hidden=["#pump", "#stab", "#t1", "#t2", "#l-d"]),
 TB("The rest", "{a}The primary end point was death, stroke or infarction at thirty days, about ten percent in each group, not graft patency. {b}Six-month mortality was similar. {c}And both groups gained in quality of life.",
    ["Outcome", "On vs off pump"],
    [ROW(["Death / stroke / MI at 30 days", "≈ **10%** each"], "a"), ROW(["6-month mortality", "4.7% vs 4.2%: **similar**"], "b"), ROW(["Quality of life", "**improved in both**"], "c", hi=True)]),
 R("Take home. {a}On pump kept more grafts open; death and stroke were alike. {answer}Quality of life improved in both groups.",
   [("a", "Open grafts **86%** vs 79%")],
   "C · **QoL improved** in both"),
])
