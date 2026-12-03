from sb import *
from atlas import *

CX = 450
L0, R0 = cusp_d(CX, 640, 78, "closed"); Lp, Rp = cusp_d(CX, 640, 78, "prolapse")
graft = (wall3(root_d(CX, 640, 78, 128, 84, 120), "graft", RED, "rg") + f'<rect x="{CX - 124}" y="98" width="248" height="24" fill="#F3F0EA"/>'
         + f'<path d="M{CX - 64} 643 L{CX + 64} 643" stroke="{RED}" stroke-width="34"/>' + leaf("rgL", L0) + leaf("rgR", R0)
         + "".join(f'<path d="M{CX - 96} {y} L{CX - 74} {y} M{CX + 74} {y} L{CX + 96} {y}" stroke="#B9B4A8" stroke-width="3"/>' for y in range(150, 400, 26)))
a = SVG("-30 80 1030 880", f"""
  {DEFS}{root(cx=CX, ident="rn")}
  <g id="gr">{graft}</g>
  <path id="cl" d="M300 470 C340 380 560 380 600 470" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="4 10" stroke-linecap="round"/>
  <g id="l-r"><path class="lead" d="M310 520 L150 420"/><circle class="dot" cx="150" cy="420" r="5"/><text class="s" x="-16" y="340">diseased</text><text class="s" x="-16" y="372">sinuses are</text><text class="s" x="-16" y="404">cut away</text></g>
  <g id="l-g"><path class="lead" d="M560 300 L700 240"/><circle class="dot" cx="700" cy="240" r="5"/><text class="s" x="716" y="220">a graft replaces</text><text class="s" x="716" y="252">the wall</text></g>
  <g id="l-c"><path class="lead" d="M470 580 L700 520"/><circle class="dot" cx="700" cy="520" r="5"/><text class="good" x="716" y="500">the patient's own</text><text class="good" x="716" y="534">cusps must meet</text></g>
""")
b = SVG("-30 80 1030 880", f"""
  {DEFS}{root(cx=CX, ident="rp")}
  <path id="jet" fill="none" stroke="none" d="M446 632 C440 700 410 780 380 880"/>
  <g id="l-p"><path class="lead" d="M410 640 L150 520"/><circle class="dot" cx="150" cy="520" r="5"/><text class="bad" x="-16" y="440">one cusp</text><text class="bad" x="-16" y="474">hangs below</text><text class="bad" x="-16" y="508">the other</text></g>
  <g id="l-j"><text class="bad big" x="660" y="420">Eccentric leak</text><text class="s" x="660" y="460">a durable repair</text><text class="s" x="660" y="492">is unlikely</text></g>
  <g id="l-v"><text class="big" x="660" y="740">Replace the valve</text></g>
""")

save(386, "Connective tissue disorders", "82.4", [
 Q("The question. Which of the following would not be a suitable patient for valve sparing root replacement?",
   "Who is **not suitable** for **valve-sparing root replacement**?"),
 A("The answer is {reveal}B. {state}A patient with asymmetric valve prolapse.",
   ["Acute aortic dissection", "Asymmetric valve prolapse", "Annulus size 20 mm", "Bicuspid aortic valve", "Simultaneous mitral valve repair"], 1,
   "**Asymmetric valve prolapse** is not suitable."),
 DIV,
 D("Keep the valve, replace the wall",
   "{r}In valve sparing root replacement, the diseased sinuses are cut away, {g}and the patient's own valve is sewn inside a graft. {c}It lasts only if the cusps meet well, once the root is rebuilt.",
   a,
   [show("#cl", "r", note="The aneurysmal sinuses are excised."), show("#l-r", at=0.3),
    show("#gr", "g", dur=1.2, note="The native valve is resuspended inside a graft."), hide("#cl", dur=0.4), show("#l-g", at=0.6),
    show("#l-c", "c", note="Durability depends on good coaptation of the native cusps."), pulse("#rgL, #rgR", at=0.3)],
   hidden=["#gr", "#cl", "#l-r", "#l-g", "#l-c"]),
 D("One cusp hangs low",
   "{p}With marked, uneven prolapse, one cusp sags below the other. {j}The valve leaks in an eccentric jet, and a durable repair is unlikely. {v}This valve is better replaced.",
   b,
   [to("#rpL path", "p", attr={"d": Lp}, dur=1.4, note="Asymmetric prolapse: one cusp below the level of the others."), show("#l-p", at=0.6),
    flow("#jet", "j", until="v", count=6, dur=1.3, color="#E8472A", r=9, note="Eccentric regurgitation: a durable repair is unlikely."), show("#l-j", at=0.4),
    show("#l-v", "v", note="Root and valve replacement is the better choice.")],
   hidden=["#l-p", "#l-j", "#l-v"]),
 P("These do not rule it out",
   "{a}Acute dissection, {b}a bicuspid valve with good cusps, {c}a small annulus, {d}and a mitral repair at the same sitting do not, by themselves, rule it out.",
   [I("a", "**Acute dissection**", tone="good"), I("b", "**Bicuspid valve** with good cusps", tone="good"), I("c", "A **small annulus**", tone="good"), I("d", "Concomitant **mitral repair**", tone="good")]),
 R("Take home. {a}Sparing the valve needs cusps that meet. {answer}Asymmetric valve prolapse makes a patient unsuitable.",
   [("a", "Good cusps: **spare**. Uneven prolapse: **replace**")],
   "B · **Asymmetric valve prolapse**"),
])
