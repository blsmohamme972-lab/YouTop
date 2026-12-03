from sb import *
from atlas import *

AO = "M604 500 C596 420 500 330 490 240 C500 140 650 112 728 192 C764 240 760 330 756 480"
N0 = "M498 512 C496 480 500 450 506 430 C510 410 516 380 524 352 L604 352 C598 380 592 410 588 430 C584 450 584 480 582 512 Z"
N1 = "M498 512 C500 480 520 452 530 430 C524 410 518 380 524 352 L604 352 C598 380 574 410 566 430 C576 452 584 480 582 512 Z"
BR = "M152 332 C300 320 470 316 562 346 C650 312 790 314 872 338"
FRONT = (tube(NECK, 32, "art", "neck") + cut(480, 66, 32, 80) + cut(590, 54, 32, 90) + cut(690, 70, 32, 98) + tube(AO, 84, "art", "ao")
         + tube(BR, 50, "ven", "pab") + cut(152, 332, 50, 0, "ven") + cut(872, 338, 50, 0, "ven") + vol(N0, "ven", "npa"))
svg = SVG("-110 30 1140 900", ext("bare", front=FRONT) + f"""
  <path id="sut" d="M512 412 C536 424 560 424 584 414" {STITCH} style="stroke-width:4"/>
  <ellipse id="bal" cx="548" cy="430" rx="12" ry="46" fill="#FBF9F4" fill-opacity=".9" stroke="#6F6A60" stroke-width="3.5" transform="rotate(8 548 430)"/>
  <g id="l-l"><path class="lead" d="M400 318 L110 200"/><circle class="dot" cx="110" cy="200" r="5"/><text class="s" x="-96" y="118">Lecompte: the</text><text class="s" x="-96" y="150">pulmonary arteries</text><text class="s" x="-96" y="182">in front of the aorta</text></g>
  <g id="l-s"><path class="lead" d="M590 420 L880 620"/><circle class="dot" cx="880" cy="620" r="5"/><text class="bad" x="840" y="660">suture line:</text><text class="bad" x="840" y="694">supravalvar</text><text class="bad" x="840" y="728">narrowing</text></g>
  <g id="l-t"><path class="lead" d="M760 322 L900 230"/><circle class="dot" cx="900" cy="230" r="5"/><text class="s" x="860" y="180">branches</text><text class="s" x="860" y="212">stretched</text></g>
  <g id="l-b"><text class="good big" x="-96" y="118">Balloon,</text><text class="good big" x="-96" y="166">or a patch</text><text class="s" x="-96" y="206">the commonest</text><text class="s" x="-96" y="238">reintervention</text></g>
""")

save(354, "Transposition of the great arteries", "74.5", [
 Q("The question. Which is true regarding outcomes after surgical repair of transposition of the great arteries?",
   "Which is true regarding **outcomes after repair of TGA**?"),
 A("The correct answer is {reveal}B. {state}The most common cause for reintervention after the arterial switch is supravalvar pulmonary stenosis.",
   ["The subset of D-TGA/IVS generally has a higher mortality", "The most common cause for reintervention after arterial switch is supravalvar PS",
    "Actuarial survival at 10 years for arterial switch is 80 percent", "Actuarial survival at 10 years for Rastelli procedure is 70 percent", "The Nikaidoh procedure eliminates RVOT reintervention"], 1,
   "Commonest reintervention after the switch: **supravalvar PS**."),
 DIV,
 D("The new pulmonary artery",
   "{l}After the arterial switch, the pulmonary arteries are brought in front of the aorta, and the new trunk is rebuilt with a patch. {s}Its suture line, just above the valve, can scar and narrow, {t}and the branches are stretched around the aorta. {b}A balloon, or a patch, opens it again.",
   svg,
   [show("#l-l", "l", note="Arterial switch with the Lecompte manoeuvre: the pulmonary bifurcation lies in front of the aorta."), pulse("#pab", at=0.4),
    show("#sut", "s", note="Supravalvar pulmonary stenosis at the suture line of the reconstructed pulmonary artery."), to("#npa path", at=0.7, attr={"d": N1}, dur=1.6), show("#l-s", at=0.8),
    show("#l-t", "t", note="The branch pulmonary arteries are stretched by the Lecompte manoeuvre."), pulse("#pab", at=0.2),
    hide("#l-l", "b", dur=0.3), show("#bal", pop=True, note="Treated with balloon dilation or patch enlargement."), to("#bal", at=0.6, attr={"rx": 30}, dur=0.8), to("#npa path", at=0.6, attr={"d": N0}, dur=0.9),
    hide("#bal", at=1.8, dur=0.4), show("#l-b", at=1.0)],
   hidden=["#sut", "#bal", "#l-l", "#l-s", "#l-t", "#l-b"]),
 NUM("Ten years after the arterial switch", "{n}Survival is excellent: above ninety percent at ten years, and babies with an intact septum do best of all.",
     "n", "90", unit="%", prefix=">", caption="actuarial survival at **10 years**", sub="intact septum: the **lowest** mortality"),
 WN("{d}After a Rastelli repair, about eighty percent survive ten years. {e}And both the Rastelli and the Nikaidoh still need later work on the right ventricular outflow.",
    [W("d", 3, "Rastelli: about **80 percent** at 10 years"), W("e", 4, "Nikaidoh: outflow reinterventions **still occur**")]),
 R("Take home. {a}The rebuilt pulmonary artery narrows at its suture line. {answer}Supravalvar pulmonary stenosis is the commonest reason to reintervene after the arterial switch.",
   [("a", "Narrowing **at the suture line**, branches stretched")],
   "B · **Supravalvar pulmonary stenosis**"),
])
