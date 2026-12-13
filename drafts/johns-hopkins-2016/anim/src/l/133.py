from sb import *
from atlas import *

SV = "M140 200 C200 214 300 240 330 256 C420 290 480 320 520 340 C640 400 780 480 900 536"
HZ = "M140 300 C170 560 220 660 300 680 L520 690 C640 690 780 560 900 380"
HI = "M140 300 C170 560 220 660 300 680 L520 690 C640 692 780 650 900 580"
yr = "".join(f'<text class="s" x="{140 + v * 38}" y="800" text-anchor="middle">{v}</text>' for v in (0, 5, 10, 15, 20))
s1 = SVG("0 60 1000 860", f"""
  {DEFS}<path class="axis" d="M140 180 L140 760 L920 760"/>{yr}
  <text class="s" x="156" y="170">survival</text><text class="s" x="920" y="840" text-anchor="end">years after coronary bypass</text><text class="s" x="126" y="208" text-anchor="end">100%</text>
  <path id="sv" class="curve" style="stroke-width:9" d="{SV}"/>
  <g id="mk"><path class="guide" d="M520 760 L520 340 L140 340"/><circle cx="520" cy="340" r="17" fill="#E8472A" stroke="#8E2B1A" stroke-width="4"/></g>
  <g id="big"><text x="560" y="300" style="font-size:96px;font-weight:700;fill:#C4412A">75%</text><text class="s" x="566" y="336" > </text></g>
  {lab("l-t", 560, 150, ["alive at 10 years"], cls="")}
""")
s2 = SVG("0 60 1000 860", f"""
  {DEFS}<path class="axis" d="M140 180 L140 760 L920 760"/>
  <text class="s" x="156" y="170">hazard of death</text><text class="s" x="920" y="806" text-anchor="end">time after operation</text>
  <path id="hz" class="curve" style="stroke-width:9" d="{HZ}"/>
  {lab("l-1", 200, 300, ["1. early:", "high, falling"], cls="s", lh=30)}{lab("l-2", 330, 640, ["2. low, constant"], cls="s")}{lab("l-3", 640, 380, ["3. late:", "rising again"], cls="bad s", lh=30)}
  {lab("l-i", 560, 700, ["with an IMA graft"], (800, 632), "good", frm=(700, 690))}
""")

save(133, "Results of coronary bypass", "27.3", [
 Q("The question. Which of the following is true regarding the results of coronary artery bypass?",
   "Which is true regarding the **results** of coronary artery bypass?"),
 A("The correct answer is {reveal}A. {state}Average 10 year survival is about 75 percent.",
   ["Average 10-year survival is about 75 percent", "The third rising phase of hazard of death is not affected by IMA grafting", "Cardiopulmonary bypass time is not a procedural risk factor for death",
    "Risk of death is strongly increased by increasing number of stenosed vessels", "CABG should ideally be performed within one week of acute MI"], 0,
   "About **75%** are alive **10 years** after coronary bypass."),
 DIV,
 D("Survival after bypass",
   "{c}Follow a large group of patients after coronary bypass. Survival falls slowly at first, then faster. {m}Ten years after the operation, {n}about 75 percent are still alive.",
   s1,
   [drw("#sv", "c", dur=3.0, note="Survival after coronary artery bypass grafting."),
    show("#mk", "m", note="Ten years after the operation."),
    show("#big", "n", pop=True, note="Average 10-year survival is about 75 percent."), show("#l-t", at=0.3)],
   hidden=["#mk", "#big", "#l-t"]),
 D("Three phases of risk",
   "{e}The hazard of death has three phases. It is high early after the operation and falls quickly. {k}Then it stays low and constant. {l}Years later it rises again, as grafts and native vessels fail. {i}An internal mammary artery graft lowers that late rise.",
   s2,
   [drw("#hz", "e", dur=3.4, note="The hazard of death after bypass has three phases."), show("#l-1", at=0.4),
    show("#l-2", "k", note="A low, constant phase follows the early risk."),
    show("#l-3", "l", note="A third, late rising phase."),
    to("#hz", "i", attr={"d": HI}, dur=1.4, note="Internal mammary artery grafting reduces the late phase of hazard."), show("#l-i", at=0.8), hide("#l-3", dur=0.3)],
   hidden=["#l-1", "#l-2", "#l-3", "#l-i"]),
 WN("{c}A long bypass time is a procedural risk factor for death. {d}The number of stenosed vessels affects the risk only weakly. {e}And operating within days of an acute infarction raises the risk.",
    [W("c", 2, "Long bypass time **is** a risk factor"), W("d", 3, "Only a **weak** effect"), W("e", 4, "Early after MI: **higher** risk")]),
 R("Take home. {a}The hazard is early, then constant, then rising late, and the mammary artery lowers the late rise. {answer}Ten year survival is about 75 percent.",
   [("a", "**IMA graft** lowers the late hazard")],
   "A · 10-year survival about **75%**"),
])
