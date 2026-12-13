from sb import *
from atlas import *

MD = 'class="muscle-dark"'
MVA = "M592 448 C600 490 612 524 634 552 C628 520 618 486 608 448 Z"
ANT2 = "M592 448 C596 490 600 522 608 550 C610 518 608 486 608 448 Z"
SAM = "M592 448 C590 480 574 506 552 524 C572 500 594 478 608 448 Z"
MVP = "M694 448 C690 490 680 514 664 534 C676 506 682 480 680 448 Z"
TALL = "M694 448 C688 500 666 548 626 580 C652 540 674 494 680 448 Z"
SHORT = "M694 448 C692 474 688 492 676 506 C680 490 684 468 680 448 Z"
OUT = "M630 720 C610 620 580 520 566 456 C500 410 430 350 432 296 C438 196 520 136 612 160"
svg = SVG("-170 40 1100 920", heart() + f"""
  <path {MD} d="M690 668 C672 650 650 632 640 612 C640 660 644 706 656 744 Z"/><path {MD} d="M618 806 C610 776 600 744 594 716 C584 750 578 800 578 842 Z"/>
  <g id="ringd"><circle cx="590" cy="448" r="9" fill="#25282D"/><circle cx="696" cy="448" r="9" fill="#25282D"/></g>
  <path id="fo" d="{OUT}" fill="none" stroke="none"/><path id="jet" d="M616 600 C636 530 650 470 664 380" fill="none" stroke="none"/>
  <g id="blk"><path d="M540 500 L580 540 M580 500 L540 540" stroke="#B4342A" stroke-width="9" stroke-linecap="round"/></g>
  {lab("l-t", -150, 130, ["Posterior leaflet", "too tall: the closing", "line moves forward"], (650, 550), "hl", frm=(110, 210))}
  {lab("l-s", -150, 130, ["SAM: the anterior", "leaflet is drawn", "into the outflow"], (566, 512), "bad", frm=(100, 210))}
  {lab("l-r", -150, 640, ["a smaller ring", "makes it worse"], cls="s", lh=30)}
  {lab("l-l", -150, 130, ["Sliding repair:", "a lower posterior", "leaflet"], (680, 500), "good", frm=(90, 210))}
  {lab("l-o", -150, 760, ["outflow clear"], cls="good")}
""")
E = dict(dur=1.0, ease="power2.inOut")
save(176, "Mitral valve repair", "36.1", [
 Q("The question. The sliding repair technique for mitral repair was developed to do which of the following?",
   "The **sliding repair** was developed to:"),
 A("The correct answer is {reveal}B. {state}Reduce the risk of systolic anterior motion after repair.",
   ["Avoid the creation of mitral stenosis", "Reduce the risk of postrepair systolic anterior motion", "Increase the area of the zone of coaptation", "Increase the long-term durability of the repair", "Obviate the need for an annuloplasty band"], 1,
   "Sliding repair: to prevent **SAM** after mitral repair."),
 DIV,
 D("Moving the closing line back",
   "{t}After a repair, a posterior leaflet that is too tall pushes the closing line forward, towards the outflow tract. {s}In systole, the anterior leaflet is then drawn into the outflow: systolic anterior motion. The way out is blocked, and the valve leaks. {r}A smaller ring makes it worse. {l}The sliding repair removes part of the posterior leaflet and slides the rest down along the annulus. Its height falls, the closing line moves back, {o}and the outflow is clear.",
   svg,
   [to("#mvp", "t", attr={"d": TALL}, **E, note="A tall posterior leaflet displaces coaptation anteriorly."), to("#mva", attr={"d": ANT2}, **E), show("#l-t", at=0.3),
    to("#mva", "s", attr={"d": SAM}, dur=0.6, ease="power2.in", note="Systolic anterior motion: outflow obstruction and mitral regurgitation."), show("#blk", at=0.5, pop=True), flow("#jet", at=0.6, until="l", count=5, dur=1.1, color="#C0392B", r=8), hide("#l-t", dur=0.2), show("#l-s", at=0.3),
    show("#l-r", "r", note="A small annuloplasty ring increases the risk."), pulse("#ringd", at=0.2, times=2, scale=1.4),
    to("#mvp", "l", attr={"d": SHORT}, **E, note="Sliding repair: the posterior leaflet is lowered."), to("#mva", at=0.6, attr={"d": MVA}, **E), hide("#blk, #l-s, #l-r", dur=0.3), show("#l-l", at=0.4),
    flow("#fo", "o", count=7, dur=1.0, color="#C0392B", r=8, note="Coaptation moves back, out of the outflow tract."), show("#l-o", at=0.2)],
   hidden=["#pm", "#blk", "#l-t", "#l-s", "#l-r", "#l-l", "#l-o"]),
 P("What it is not for",
   "{a}It was not devised to avoid stenosis, to widen coaptation, or to make the repair last longer. {b}And it does not replace the annuloplasty band.",
   [I("a", "Not for stenosis, coaptation area or durability", icon="cross"), I("b", "An annuloplasty band is **still** used", icon="cross")]),
 R("Take home. {a}A tall posterior leaflet invites systolic anterior motion. {answer}The sliding repair was developed to reduce that risk.",
   [("a", "Lower the posterior leaflet: **no SAM**")],
   "B · **To reduce postrepair SAM**"),
])
