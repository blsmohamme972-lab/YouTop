from sb import *
from atlas import *

RD = "M470 322 C330 280 180 360 180 500 C180 640 330 750 500 750"
RS = "M470 322 C330 280 180 360 180 500 C180 560 200 610 236 650"
CS_ = "M690 470 C780 480 820 540 810 620"
CD = "M690 470 C830 480 860 700 500 750"
svg = SVG("0 60 1000 880", f"""
  {DEFS}{ground(500, 880, 320)}<ellipse cx="500" cy="520" rx="330" ry="300" fill="#F4C6BA" stroke="#A9574A" stroke-width="4" opacity=".55"/>
  <path d="M500 230 L500 820" stroke="#A9574A" stroke-width="3" stroke-dasharray="4 12" opacity=".6"/>
  {tube("M500 750 L500 868", 18, "art", "pda", cap="round")}
  {tube(RD, 22, "art", "rca", cap="round")}{tube("M613 471 L690 470", 26, "art", "lm", cap="round")}{tube("M690 470 C750 400 740 260 660 150", 22, "art", "lad", cap="round")}{tube(CS_, 22, "art", "cx", cap="round")}
  {root_top(500, 430, 120, cor=False)}
  <text class="mono" x="500" y="110" text-anchor="middle">FRONT</text><text class="mono" x="500" y="930" text-anchor="middle">BACK</text>
  {lab("l-pda", 560, 850, ["posterior descending artery"], cls="s")}
  {lab("l-r", 40, 180, ["Right dominant:", "the usual pattern"], (184, 470), "", frm=(120, 230))}
  {lab("l-l", 560, 620, ["Left dominant:", "from the circumflex"], cls="hl s", lh=30)}
  {lab("l-v", 40, 180, ["Congenital aortic", "stenosis"], (470, 420), "bad", frm=(150, 230))}
  <text class="s" x="120" y="700" text-anchor="middle">RCA</text><text class="s" x="770" y="250" text-anchor="middle">LAD</text><text class="s" x="880" y="560" text-anchor="middle">circumflex</text>
""")

save(131, "Coronary anatomy", "27.1", [
 Q("The question. Which of the following is true regarding coronary artery anatomy?",
   "Which is true regarding **coronary artery anatomy**?"),
 A("The correct answer is {reveal}E. {state}Congenital aortic stenosis has a higher incidence of left coronary dominance.",
   ["Ninety percent of people have a right dominant coronary system", "The coronary ostia are rarely located outside their respective sinuses", "The most frequent anomaly is origin from the noncoronary sinus",
    "An aberrant circumflex is typically large and supplies most of the inferior wall", "Congenital aortic stenosis has a higher incidence of left coronary dominance"], 4,
   "**Congenital aortic stenosis**: more often **left dominant**."),
 DIV,
 D("Who gives the posterior descending artery",
   "Look at the heart from above. {r}Dominance is decided at the back: the dominant artery is the one that gives the posterior descending artery. In most people, that is the right coronary artery. {l}In left dominance, the right coronary is short, and the circumflex runs round to supply it instead. {v}That left dominant pattern is found more often with congenital aortic stenosis, as with a bicuspid valve.",
   svg,
   [pulse("#pda", "r", times=2, note="Right dominance: the right coronary artery gives the posterior descending artery."), show("#l-r"), show("#l-pda"), to("#rca .body, #pda .body", at=0.3, stroke="#E6B94F", dur=0.6),
    to("#rca path", "l", attr={"d": RS}, dur=1.4, note="Left dominance: the circumflex reaches the back and gives the posterior descending artery."), to("#rca .body", stroke="#D9584A", dur=0.5), to("#cx path", at=0.5, attr={"d": CD}, dur=1.4), to("#cx .body", at=0.5, stroke="#E6B94F", dur=0.6), hide("#l-r", dur=0.2), show("#l-l", at=0.8),
    show("#l-v", "v", note="Congenital aortic stenosis and bicuspid valves: left dominance is more frequent."), to("#rtc path", stroke="#E8472A", dur=0.6), pulse("#rtc", at=0.3, times=2)],
   hidden=["#l-r", "#l-l", "#l-v", "#l-pda"]),
 WN("{a}Right dominance is about 70 to 80 percent, not 90. {b}Ostia outside their sinuses are not rare. {c}The commonest anomaly is a circumflex from the right sinus or the right coronary artery. {d}And that aberrant circumflex is usually small.",
    [W("a", 0, "About **70 to 80%**"), W("b", 1, "Not rare: **high take-off**"), W("c", 2, "Circumflex from the **right** side"), W("d", 3, "Usually **small**")]),
 R("Take home. {a}Dominance means supplying the posterior descending artery. {answer}Congenital aortic stenosis has a higher incidence of left coronary dominance.",
   [("a", "Dominant: gives the **posterior descending artery**")],
   "E · Congenital AS: more **left dominance**"),
])
