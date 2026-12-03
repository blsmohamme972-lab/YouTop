from sb import *
from atlas import *

rep = SVG("-60 40 1080 880", coarct() + f"""
  <path id="fa" fill="none" stroke="none" d="{AO_ARCH}"/>
  <path id="sut" d="M694 480 C720 492 760 492 786 480" {STITCH} style="stroke-width:4"/>
  <g id="l-l"><path class="lead" d="M790 700 L830 650"/><circle class="dot" cx="830" cy="650" r="5"/><text class="s" x="812" y="590">low, damped</text><text class="s" x="812" y="622">pressure</text></g>
  <g id="l-r"><text class="good big" x="-46" y="700">Repaired</text><text class="s" x="-46" y="740">the narrowing</text><text class="s" x="-46" y="772">is cut out</text></g>
  <g id="l-p"><path class="lead" d="M790 700 L830 650"/><circle class="dot" cx="830" cy="650" r="5"/><text class="bad" x="812" y="556">full pulsatile</text><text class="bad" x="812" y="590">pressure,</text><text class="bad" x="812" y="624">suddenly</text></g>
""")
BW = "M640 200 C800 190 830 330 700 372 C850 400 850 540 706 572 C830 620 800 780 640 790"
gut = SVG("-60 110 1080 820", f"""
  {DEFS}
  {tube("M160 110 L160 930", 80, "art", "dao")}
  {artery("M556 264 C600 300 612 340 600 368", 9, "art", "", "mes")}{artery("M612 376 C644 440 644 500 622 556", 9, "art", "", "mes")}{artery("M622 590 C644 660 620 720 590 752", 9, "art", "", "mes")}
  {artery("M300 392 C400 300 520 240 640 214", 12, "art", "", "mes")}{artery("M360 424 C460 380 580 360 688 370", 12, "art", "", "mes")}{artery("M420 490 C500 500 600 540 692 570", 12, "art", "", "mes")}{artery("M440 520 C480 640 560 740 640 776", 12, "art", "", "mes")}
  {tube("M196 380 C300 380 380 440 440 520", 34, "art", "sma", cap="round")}
  {tube(BW, 78, "lung", "bowel", cap="round")}
  <g id="l-a"><text class="bad big" x="230" y="200">Arteritis</text><text class="s" x="230" y="240">mesenteric arteries</text></g>
  <g id="l-s"><text class="s" x="220" y="690">abdominal pain,</text><text class="s" x="220" y="722">distension, ileus;</text><text class="s" x="220" y="754">rarely ischaemia</text></g>
  <g id="l-t"><text class="good big" x="1010" y="900" text-anchor="end">Delay feeding, control pressure</text></g>
""")

save(377, "Coarctation of the aorta", "79.3", [
 Q("The question. Which is correct regarding postoperative complications after repair of coarctation?",
   "Which is correct regarding **complications after coarctation repair**?"),
 A("The correct answer is {reveal}B. {state}Postcoarctectomy syndrome occurs in five to ten percent.",
   ["Arterial hypertension is uncommon", "Postcoarctectomy syndrome occurs in 5 to 10 percent", "Paraplegia occurs in 2 percent of patients",
    "Division of arterial collaterals is not a risk factor for paraplegia", "Neonatal repair has an operative mortality of 3 percent"], 1,
   "**Postcoarctectomy syndrome**: 5 to 10 percent."),
 DIV,
 D("The narrowing is cut out",
   "{l}Below a coarctation, the arteries have lived at a low, damped pressure. {r}The repair removes the narrowing, {p}and full pulsatile pressure suddenly reaches them.",
   rep,
   [show("#l-l", "l", note="Below the coarctation: low, damped arterial pressure."), flow("#fa", at=0.2, until="r", count=3, dur=3.6, color="#7A1810", r=6),
    hide("#co", "r", dur=0.8, note="Repair: resection of the narrowing."), show("#sut", at=0.6), show("#l-r", at=0.5),
    hide("#l-l", "p", dur=0.3), show("#l-p", note="Sudden pulsatile pressure in the arteries below."), flow("#fa", count=9, dur=2.0, color="#7A1810", r=10)],
   hidden=["#sut", "#l-l", "#l-r", "#l-p"]),
 D("The gut complains",
   "{m}In five to ten percent, the mesenteric arteries react with an arteritis. {s}The child has abdominal pain, distension and ileus, and rarely bowel ischaemia. {t}So feeding is delayed, and the blood pressure is tightly controlled.",
   gut,
   [to(".mes .body", "m", stroke="#B4201A", dur=1.0, note="Postcoarctectomy syndrome: mesenteric arteritis in 5 to 10 percent."), pulse(".mes", at=0.4), show("#l-a", at=0.4),
    to("#bowel .body", "s", stroke="#C99AA6", dur=1.4, note="Abdominal pain, distension, ileus; rarely bowel ischaemia."), to("#bowel .hi", stroke="#E3C6CC", dur=1.4), show("#l-s", at=0.4),
    show("#l-t", "t", note="Feeding is delayed and blood pressure is controlled.")],
   hidden=["#l-a", "#l-s", "#l-t"]),
 WN("{a}Paradoxical hypertension after repair is common. {c}Paraplegia is rare, well under one percent, {d}and poor or divided collaterals raise its risk.",
    [W("a", 0, "Paradoxical hypertension is **common**"), W("c", 2, "Paraplegia: **well under 1 percent**"), W("d", 3, "Divided collaterals **raise** the risk")]),
 R("Take home. {a}Arteries that never felt a pulse react when it arrives. {answer}Postcoarctectomy syndrome occurs in five to ten percent.",
   [("a", "Mesenteric **arteritis**: pain, ileus")],
   "B · **Postcoarctectomy syndrome: 5 to 10 percent**"),
])
