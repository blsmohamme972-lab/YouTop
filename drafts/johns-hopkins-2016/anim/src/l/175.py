from sb import *
from atlas import *

OUT = "M630 720 C610 620 580 520 566 456 C500 410 430 350 432 296 C438 196 520 136 612 160"
INF = "M690 330 C676 390 652 430 644 470 C640 540 630 610 622 690"
PR = 'stroke="#2C2F34" stroke-width="13" stroke-linecap="round" fill="none"'
GY, GH = 300, 260
svg = SVG("-170 40 1100 920", heart() + f"""
  <path id="pa" d="M546 458 L590 450" {PR}/><path id="pmi" d="M598 448 L690 448" {PR}/>
  <path id="fo" d="{OUT}" fill="none" stroke="none"/><path id="fi" d="{INF}" fill="none" stroke="none"/>
  <g id="thr">{vol("M640 440 C636 410 664 396 684 410 C700 426 684 444 640 440 Z", "liver", lx=.4, ly=.3)}</g>
  {gauge("ga", -150, GY, 90, GH, "#8E5C80", "aortic", 0.2)}{gauge("gm", -40, GY, 90, GH, "#8E5C80", "mitral", 0.2)}
  <text class="s" x="-150" y="270">embolic risk</text>
  {lab("l-a", -150, 130, ["Aortic position:", "fast flow"], cls="good")}
  {lab("l-m", -150, 130, ["Mitral position:", "slow flow,", "a large atrium"], cls="bad")}
  {lab("l-t", -150, 700, ["clot forms,", "and travels"], (664, 420), "bad", frm=(40, 690))}
""")

save(175, "Mitral valve surgery", "35.5", [
 Q("The question. The risk of thromboembolic complications after mitral valve replacement is which of the following?",
   "The risk of **thromboembolism** after mitral valve replacement is:"),
 A("The correct answer is {reveal}A. {state}Higher with a mechanical mitral prosthesis on anticoagulation than with a mechanical aortic valve on anticoagulation.",
   ["Higher with a mechanical mitral valve than a mechanical aortic valve, both anticoagulated", "Less with an anticoagulated mechanical valve than a bioprosthesis without", "Not affected by an ejection fraction below 30 percent",
    "Negligible with a mechanical valve and warfarin"], 0,
   "Mechanical **mitral** > mechanical **aortic**, even on warfarin."),
 DIV,
 D("Fast water, still water",
   "{a}A mechanical valve in the aortic position is washed by fast blood with every beat. {m}In the mitral position, the flow is slow. The left atrium behind it is often large, and often fibrillating. {t}In that still blood, clot forms on the valve more easily, {e}and a piece can travel. So the risk is higher for a mitral prosthesis, even with warfarin.",
   svg,
   [flow("#fo", "a", until="m", count=7, dur=0.8, color="#C0392B", r=8, note="Aortic prosthesis: washed by fast flow."), show("#l-a", at=0.2), pulse("#pa", at=0.2, times=2, scale=1.2),
    flow("#fi", "m", until="e", count=3, dur=3.0, color="#C0392B", r=8, note="Mitral prosthesis: slow flow, a large atrium, often atrial fibrillation."), to("#la", at=0.4, scale=1.1, svgOrigin="670 370", dur=1.4), hide("#l-a", dur=0.2), show("#l-m", at=0.3), pulse("#pmi", at=0.2, times=2, scale=1.1),
    show("#thr", "t", pop=True, note="Thrombus forms more readily at the mitral prosthesis."), show("#l-t", at=0.3), to("#gmf", at=0.4, attr=gset(GY, GH, 0.6), dur=1.4),
    flow("#fo", "e", count=2, dur=2.2, color="#3A1A12", r=10, note="Thromboembolic risk: mitral higher than aortic, both anticoagulated.")],
   hidden=["#mv", "#thr", "#l-a", "#l-m", "#l-t"]),
 P("Three more facts",
   "{a}Even with warfarin, the risk is not negligible. {b}Poor ventricular function raises it further. {c}A mechanical valve on warfarin carries about the same risk as a bioprosthesis without it, not less.",
   [I("a", "On warfarin: still **not negligible**"), I("b", "Low ejection fraction: **higher** risk"), I("c", "Mechanical + warfarin ≈ bioprosthesis without")]),
 R("Take home. {a}Slow flow and a large atrium favour clot. {answer}The thromboembolic risk is higher with a mechanical mitral valve than with a mechanical aortic valve.",
   [("a", "Mitral position: **slow flow**")],
   "A · **Mechanical mitral > mechanical aortic**"),
])
