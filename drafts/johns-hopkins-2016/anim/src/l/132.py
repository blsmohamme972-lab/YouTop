from sb import *
from atlas import *

pl = lambda i, x, y: f'<ellipse id="{i}" cx="{x}" cy="{y}" rx="12" ry="12" fill="#F2D97E" stroke="#7A6520" stroke-width="3.5"/>'
CX = "M716 500 C770 560 786 640 764 730"
s1 = SVG("-130 30 1090 900", ext() + artery(CX, 10, "art", "cx") + f"""
  <g id="pa1">{pl("a1", 652, 520)}{pl("a2", 668, 590)}{pl("a3", 672, 680)}</g><g id="pr1">{pl("r1", 420, 488)}{pl("r2", 356, 540)}{pl("r3", 330, 620)}</g><g id="pc1">{pl("c1", 762, 580)}</g>
  {lab("l-a", 800, 130, ["LAD system:", "often"], (680, 590), "bad", frm=(840, 180))}
  {lab("l-r", -112, 130, ["Right coronary", "system: often"], (350, 540), "bad", frm=(40, 180))}
  {lab("l-c", 800, 800, ["circumflex:", "less often"], (774, 590), "s", frm=(850, 770), lh=30)}
""")
TOP, BOT = 330, 590
CAP = "M300 590 C360 500 460 470 520 470 C580 470 680 500 740 590"
CAPR = "M300 590 C360 500 440 474 486 470 C580 470 680 500 740 590"
s2 = SVG("0 60 1000 860", f"""
  {DEFS}<rect x="30" y="{TOP - 46}" width="940" height="46" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/><rect x="30" y="{BOT}" width="940" height="46" fill="#D9584A" stroke="#8C2B21" stroke-width="4"/>
  <rect x="30" y="{TOP}" width="940" height="{BOT - TOP}" fill="{RED}"/>
  {vol("M300 590 C360 500 460 470 520 470 C580 470 680 500 740 590 Z", "fat", "plq", lx=.4, ly=.2)}
  <path id="cap" d="{CAP}" fill="none" stroke="#A9574A" stroke-width="9" stroke-linecap="round"/>
  <path id="gap" d="M486 470 L540 468" stroke="{RED}" stroke-width="14"/>
  <g id="thr">{vol("M430 480 C400 400 440 336 520 336 C610 336 640 400 610 474 C570 456 480 456 430 480 Z", "liver", lx=.4, ly=.3)}</g>
  <path id="f1" d="M30 410 L970 410" fill="none" stroke="none"/><path id="f2" d="M30 410 L400 410" fill="none" stroke="none"/>
  <text class="mono" x="44" y="{TOP - 62}">CORONARY ARTERY</text>
  {lab("l-p", 560, 760, ["a moderate plaque,", "with a thin cap"], (600, 540), "", frm=(640, 720))}
  {lab("l-x", 60, 760, ["the cap ruptures"], (512, 470), "bad", frm=(250, 740))}
  {lab("l-t", 560, 200, ["thrombus: sudden occlusion"], (560, 360), "bad", frm=(600, 214))}
""")

save(132, "Morphology of coronary disease", "27.2", [
 Q("The question. Which of the following is true regarding the morphology of coronary artery disease?",
   "Which is true regarding the **morphology** of coronary artery disease?"),
 A("The correct answer is {reveal}C. {state}The LAD and right coronary systems are more commonly involved than the circumflex system.",
   ["Most acute MI results from plaque hemorrhage, swelling and occlusion", "Complete occlusion of one coronary is rarely associated with lesions in the others", "The LAD and RCA systems are more commonly involved than the circumflex",
    "Transmural infarctions have a complete absence of viable muscle cells", "Acute infarction usually occurs in a chronic, severely narrowed vessel"], 2,
   "**LAD and RCA** are diseased more often than the **circumflex**."),
 DIV,
 D("Where the plaques are",
   "{a}Atherosclerosis favours the left anterior descending system, {r}and the right coronary system. {c}The circumflex system is involved less often. And when one artery is completely occluded, the others usually carry significant lesions too.",
   s1,
   [show("#a1, #a2, #a3", "a", pop=True, stagger=0.25, note="The LAD system is the most frequently diseased."), show("#l-a", at=0.3),
    show("#r1, #r2, #r3", "r", pop=True, stagger=0.25, note="The right coronary system is also commonly involved."), show("#l-r", at=0.3),
    show("#c1", "c", pop=True, note="The circumflex system is involved less often. Disease is usually in several vessels."), show("#l-c", at=0.3)],
   hidden=["#l-a", "#l-r", "#l-c"]),
 D("How an infarct starts",
   "{p}Most acute infarctions do not begin in a chronic, tight stenosis. They begin in a plaque that narrows the artery only moderately. {x}Its thin cap ruptures, {t}a thrombus forms on it within minutes, and the artery is suddenly occluded.",
   s2,
   [flow("#f1", "p", until="t", count=6, dur=2.4, color="#D9584A", r=11, note="A moderately narrowing plaque with a thin fibrous cap."), show("#l-p", at=0.3),
    show("#gap", "x", dur=0.3, note="Plaque rupture exposes its core to the blood."), pulse("#gap", times=2), hide("#l-p", dur=0.2), show("#l-x", at=0.2),
    show("#thr", "t", pop=True, dur=1.2, note="Thrombus on a ruptured plaque: the usual cause of acute infarction."), show("#l-t", at=0.6), flow("#f2", count=4, dur=1.6, color="#D9584A", r=11)],
   hidden=["#gap", "#thr", "#l-p", "#l-x", "#l-t"]),
 R("Take home. {a}Infarction follows plaque rupture and thrombosis, often on a moderate lesion. {answer}The LAD and right coronary systems are more commonly involved than the circumflex.",
   [("a", "Infarct: **rupture and thrombus**, not slow closure")],
   "C · **LAD and RCA** more than the circumflex"),
])
