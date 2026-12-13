from sb import *
from atlas import *

BR = "M250 400 C240 280 340 190 500 190 C660 190 780 270 780 390 C780 460 740 510 680 520 C660 570 600 590 560 570 L548 640 L470 640 L478 552 C400 560 290 520 250 400 Z"
gy = "".join(f'<path d="{d}" fill="none" stroke="#A8935F" stroke-width="5" stroke-linecap="round" opacity=".7"/>' for d in ("M320 330 C360 290 400 330 440 290 C470 260 520 300 560 260", "M300 420 C350 390 380 440 430 400 C480 360 520 420 580 370 C620 340 680 380 720 340", "M380 500 C420 470 470 520 520 480 C570 440 620 500 680 450", "M420 240 C460 220 500 250 540 226 C600 200 660 250 700 280"))
emb = "".join(f'<circle class="em" cx="{x}" cy="{y}" r="9" fill="#25282D"/>' for x, y in ((360, 360), (470, 300), (590, 330), (520, 430), (660, 420), (410, 450), (620, 250)))
ppl = "".join(person(70 + i * 104, 880, f"p{i}", "ven" if i == 3 else "mix", 170) for i in range(4))
svg = SVG("0 60 1000 880", f"""
  {DEFS}{tube("M509 900 L509 640", 34, "art", "car")}{vol(BR, "tis", "br", lx=.35, ly=.25)}{gy}
  <g id="emb">{emb}</g><path id="fe" d="M509 900 L509 640 C509 560 500 480 480 400" fill="none" stroke="none"/>
  {ppl}
  <g id="big"><text x="620" y="800" style="font-size:96px;font-weight:700;fill:#8E5C80">75%</text><text class="s" x="624" y="840">subtle deficits,</text><text class="s" x="624" y="870">early after surgery</text></g>
  {lab("l-e", 600, 660, ["microemboli"], (512, 700), "bad", frm=(596, 650))}
  {lab("l-t", 40, 130, ["memory, attention:", "subtle, often temporary"], cls="hl")}
""")

save(135, "Outcomes after CABG", "27.5", [
 Q("The question. Which is true regarding outcomes after coronary artery bypass?",
   "Which is true regarding **outcomes** after coronary artery bypass?"),
 A("The correct answer is {reveal}A. {state}Up to 75 percent of patients have evidence of subtle neurobehavioral deficits.",
   ["Up to 75 percent of patients have evidence of subtle neurobehavioral deficits", "Gross neurologic deficit occurs in about 20 percent of patients over age 75", "Functional capacity is not improved after operation",
    "Less than 50 percent have improvement in regional perfusion defects", "Only hypokinetic areas can be expected to improve in systolic function"], 0,
   "Up to **75%** have **subtle** neurobehavioral deficits."),
 DIV,
 D("Small emboli, subtle effects",
   "{e}During the operation, small emboli of air, fat and atheroma can travel to the brain. {b}They seldom cause an obvious stroke. {p}But careful testing early after surgery finds subtle deficits, of memory or attention, in up to 75 percent of patients. {t}They are often temporary.",
   svg,
   [flow("#fe", "e", until="p", count=5, dur=2.2, color="#25282D", r=6, note="Microemboli of air, fat and atheroma reach the brain."), show("#l-e", at=0.3),
    show("#emb .em", "b", stagger=0.25, note="A gross neurological deficit is uncommon."),
    show("#p0, #p1, #p2, #p3", "p", stagger=0.2, note="Subtle neurobehavioral deficits: in up to 75 percent of patients."), show("#big", at=0.8, pop=True), hide("#l-e", dur=0.2),
    show("#l-t", "t", note="The deficits are subtle and often fade with time."), hide("#emb .em", at=0.6, dur=1.6, stagger=0.2)],
   hidden=["#p0", "#p1", "#p2", "#p3", "#big", "#l-e", "#l-t"]),
 WN("{b}Gross neurological deficit is far less common than 20 percent. {c}Functional capacity improves after the operation. {d}Most patients improve their regional perfusion. {e}And akinetic, hibernating segments can recover too.",
    [W("b", 1, "Far **less** than 20%"), W("c", 2, "Capacity **improves**"), W("d", 3, "**Most** improve"), W("e", 4, "**Akinetic** hibernating muscle recovers")]),
 R("Take home. {a}Stroke after bypass is uncommon; subtle cognitive change is common. {answer}Up to 75 percent have subtle neurobehavioral deficits.",
   [("a", "Stroke: uncommon. Subtle change: **common**")],
   "A · Up to **75%**: subtle neurobehavioral deficits"),
])
