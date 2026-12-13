from sb import *
from atlas import *

LV = "M300 760 L340 760 C350 600 360 380 400 360 C460 350 520 380 560 600 C570 720 576 760 584 760 L920 760"
AO = "M300 600 L344 600 C380 420 420 372 460 372 C520 380 552 450 572 530 L584 540 C660 560 800 590 920 610"
AOB = "M300 640 L344 640 C380 450 420 410 460 410 C520 416 552 470 572 530 L584 540 C604 380 660 366 710 396 C790 446 860 560 920 640"
TTI1 = "M340 760 C350 600 360 380 400 360 C460 350 520 380 560 600 C570 720 576 760 584 760 Z"
TTI2 = "M340 760 C350 620 362 420 400 400 C460 392 520 420 560 620 C570 720 576 760 584 760 Z"
DP1 = "M584 760 L584 540 C660 560 800 590 920 610 L920 760 Z"
DP2 = "M584 760 L584 540 C604 380 660 366 710 396 C790 446 860 560 920 640 L920 760 Z"
svg = SVG("-40 140 1000 820", DEFS + tube("M120 200 L120 860", 90, "art", "aor") + f"""
  <ellipse id="bal" cx="120" cy="560" rx="10" ry="210" fill="#EEF1F4" stroke="#767D86" stroke-width="4"/>
  <path id="tti" d="{TTI1}" fill="#C0392B" opacity=".25"/><path id="dp1" d="{DP1}" fill="#2F7D5B" opacity=".25"/><path id="dp2" d="{DP2}" fill="#2F7D5B" opacity=".3"/>
  <path id="lv" d="{LV}" fill="none" stroke="#C0392B" stroke-width="6"/><path id="ao" d="{AO}" fill="none" stroke="#25282D" stroke-width="6"/>
  <path id="aob" d="{AOB}" fill="none" stroke="#25282D" stroke-width="6"/>
  <path d="M300 800 L920 800" stroke="#8F8A80" stroke-width="4"/><text class="s" x="610" y="842" text-anchor="middle">one beat</text>
  {lab("l-t", 360, 230, ["TTI: demand"], cls="bad")}{lab("l-d", 680, 230, ["DPTI: supply"], cls="good")}
  {lab("l-i", 720, 300, ["inflates in", "diastole"], cls="good", lh=30)}{lab("l-f", 420, 300, ["deflates before", "systole"], cls="bad", lh=30)}
  {lab("l-e", 300, 920, ["EVR = DPTI / TTI: it rises"], cls="good")}
""")

save(39, "Intra-aortic balloon pump", "39", [
 Q("The question. Which statement about the physiological effects of intra-aortic balloon pump therapy is correct?",
   "Which is correct about the **physiology of the IABP**?"),
 A("The correct answer is {reveal}E. {state}The endocardial viability ratio should increase if the balloon pump is working optimally.",
   ["Inflation during diastole decreases the DPTI", "Deflation during systole increases the TTI", "Coronary sinus lactate rises if the IABP works optimally",
    "A shorter diastole gives greater augmentation per unit time", "The endocardial viability ratio (EVR) should increase if the IABP works optimally"], 4,
   "Supply up, demand down: the **EVR rises**."),
 DIV,
 D("Supply and demand",
   "{t}The area under the left ventricular pressure in systole is the tension time index: oxygen demand. {d}The area between aortic and ventricular pressure in diastole is the diastolic pressure time index: the supply to the heart muscle. {i}The balloon inflates at the start of diastole. Diastolic pressure rises, and so does the supply. {f}It deflates just before systole. Afterload falls, and so does the demand. {e}Their ratio, supply over demand, is the endocardial viability ratio. With a working pump, it rises.",
   svg,
   [drw("#lv", "t", dur=1.4, note="TTI: area under the LV systolic pressure curve, a measure of O₂ demand."), drw("#ao", at=0.6, dur=1.6), show("#tti", at=1.2, opacity=0.25, dur=0.6), show("#l-t", at=1.2),
    show("#dp1", "d", opacity=0.25, dur=0.6, note="DPTI: aortic minus LV diastolic pressure over time, a measure of O₂ supply."), show("#l-d", at=0.3),
    to("#bal", "i", attr={"rx": 34}, dur=0.6, note="Inflation at the dicrotic notch: diastolic augmentation."), hide("#ao, #dp1", at=0.4, dur=0.4), show("#aob", at=0.6, dur=0.6), show("#dp2", at=0.8, opacity=0.3, dur=0.6), show("#l-i", at=0.6),
    to("#bal", "f", attr={"rx": 10}, dur=0.4, note="Deflation before systole: lower afterload, lower TTI."), to("#tti", at=0.5, attr={"d": TTI2}, dur=1.2), to("#lv", at=0.5, attr={"d": LV.replace("380 400 360 C460 350 520 380", "420 400 400 C460 392 520 420").replace("C350 600", "C350 620")}, dur=1.2), show("#l-f", at=0.6),
    show("#l-e", "e", pop=True, note="EVR = DPTI / TTI; coronary sinus lactate should fall.")],
   hidden=["#lv", "#ao", "#aob", "#tti", "#dp1", "#dp2", "#l-t", "#l-d", "#l-i", "#l-f", "#l-e"]),
 WN("Why not the others? {a}Inflation raises the supply index. {b}Deflation lowers the demand index. {c}Lactate in the coronary sinus should fall. {d}And a shorter diastole gives less augmentation.",
    [W("a", "A · inflation lowers DPTI", "it **raises** it"), W("b", "B · deflation raises TTI", "it **lowers** it"), W("c", "C · lactate rises", "it **falls**"), W("d", "D · short diastole helps", "**less** augmentation")]),
 R("Take home. {a}More supply, less demand. {answer}The endocardial viability ratio should increase.",
   [("a", "EVR = **DPTI ÷ TTI**, up")],
   "E · **EVR increases**"),
])
