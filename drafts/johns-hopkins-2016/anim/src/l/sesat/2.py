from sb import *
from atlas import *
from parts import badge

RL = "M446 262 C392 206 304 232 254 332 C204 440 172 600 182 716 C232 760 384 742 434 702 C446 600 450 420 446 262 Z"
LL = "M554 262 C608 206 696 232 746 332 C796 440 828 600 818 716 C770 758 664 750 604 706 C574 650 600 566 574 486 C560 424 552 330 554 262 Z"
svg = SVG("120 150 1240 720", DEFS + vol(RL, "lung", "lr") + vol(LL, "lung", "ll") + f"""
  <path id="ef" d="M186 650 C240 640 330 650 432 640 L434 702 C384 742 232 760 182 716 Z M604 650 C680 640 760 640 820 650 L818 716 C770 758 664 750 604 706 Z" fill="#7F92D6" fill-opacity=".75"/>
  {badge("b-a", 900, 220, "aspirin", "#2F7D5B", 260)}
  {badge("b-s", 900, 300, "statin", "#2F7D5B", 260)}
  {badge("b-b", 900, 380, "beta-blocker", "#2F7D5B", 260)}
  {badge("b-d", 900, 460, "diuretic", "#2D6CB0", 260)}
  {lab("l-e", 900, 620, ["small pleural effusions:", "a short diuretic course"], (300, 690), "")}
""")

save(2, "Going home after bypass", "2", [
 Q("The question. A sixty-eight-year-old has recovered well after bypass for stable angina. The ejection fraction is preserved, and the chest film shows small pleural effusions. What is the best discharge regimen?", "Discharge **medicines** after CABG?"),
 A("The answer is {reveal}B. {state}Aspirin, a beta-blocker, a statin and a diuretic.", ["Aspirin, beta-blocker, ACE inhibitor, statin", "Aspirin, beta-blocker, statin, diuretic", "Aspirin, clopidogrel, ACE inhibitor, diuretic", "Aspirin, statin, ACE inhibitor, diuretic"], 1, "**B**."),
 DIV,
 D("Four medicines, four reasons",
   "{a}Aspirin keeps the grafts open. {s}A statin slows disease in grafts and native arteries. {b}A beta-blocker protects the heart, and lowers atrial fibrillation after surgery. {d}And the small pleural effusions, with the fluid gained on bypass, call for a short course of diuretic.",
   svg,
   [show("#lr", "a", dur=0.4), show("#ll", at=0.1, dur=0.4), show("#ef", at=0.3, dur=0.5), show("#b-a", at=0.6, pop=True, note="Aspirin: graft patency."),
    show("#b-s", "s", pop=True, note="Statin."), show("#b-b", "b", pop=True, note="Beta-blocker."),
    show("#b-d", "d", pop=True), show("#l-e", at=0.3), to("#ef", at=0.8, attr={"fill-opacity": 0.12}, dur=1.6, note="Diuretic for the effusions.")],
   hidden=["#lr", "#ll", "#ef", "#b-a", "#b-s", "#b-b", "#b-d", "#l-e"]),
 WN("{c}An ACE inhibitor is not routine when the ejection fraction is normal and there is no hypertension, diabetes or kidney disease. {p}Clopidogrel follows an acute coronary syndrome, not elective bypass for stable angina.",
    [W("c", "ACE inhibitor", "**Not routine** with a normal EF."), W("p", "Clopidogrel", "For **ACS**, not elective CABG.")]),
 R("Take home. {a}Aspirin, statin, beta-blocker, and a diuretic for the fluid. {answer}B.",
   [("a", "After CABG: **ASA, statin, BB** (+ diuretic)")],
   "B"),
])
