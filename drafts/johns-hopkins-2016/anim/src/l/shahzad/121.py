from sb import *
from atlas import *

hl, T = inset(heart("hlhs"), (100, 40, 820, 920), (300, 80), 0.42, frame=False)
svg = SVG("-190 40 1120 900", hl + f"""
  <path d="M-120 620 L880 620" stroke="#4E545B" stroke-width="8" stroke-linecap="round"/>
  <circle cx="-80" cy="620" r="26" fill="#2D6CB0"/><text class="s" x="-80" y="690" text-anchor="middle">birth</text>
  <circle id="s1" cx="140" cy="620" r="30" fill="#C0392B"/><text class="s" x="140" y="690" text-anchor="middle">Norwood</text>
  <circle id="s2" cx="560" cy="620" r="30" fill="#2F7D5B"/><text class="s" x="560" y="690" text-anchor="middle">Glenn</text>
  <circle cx="830" cy="620" r="26" fill="#2F7D5B"/><text class="s" x="830" y="690" text-anchor="middle">Fontan</text>
  <rect id="gap" x="172" y="580" width="356" height="80" rx="20" fill="#C0392B" opacity=".25"/>
  {lab("l-h", -170, 100, ["Hypoplastic left heart:", "the right ventricle", "must serve the body"], cls="")}
  {lab("l-n", -170, 100, ["Stage one, Norwood:", "one outflow to the body", "from the right ventricle"], cls="hl")}
  {lab("l-g", -170, 780, ["Most late deaths come in this gap, before the Glenn;", "after it the circulation is more stable"], cls="bad", lh=32)}
""")

save(121, "Norwood procedure outcomes", "121", [
 Q("The question. Parents of a 3-week-old with hypoplastic left heart syndrome are consented for a Norwood procedure. Which statement about its outcomes is correct?",
   "Outcomes after the **Norwood procedure**: which is correct?"),
 A("The correct answer is {reveal}B. {state}Most late deaths occur before the second stage.",
   ["Hospital mortality approaches 5%", "Most late deaths come before the second stage", "A small ascending aorta raises the risk", "One-year survival under 30%", "Gradients occur at the pulmonary valve"], 1,
   "Most late deaths come **before the Glenn**."),
 DIV,
 D("The dangerous interval",
   "{h}In hypoplastic left heart syndrome, the right ventricle must serve the body. {n}The Norwood operation, the first stage, rebuilds a single outflow to the body from the right ventricle. {g}Most late deaths happen in the interval before the second stage, the bidirectional cavopulmonary shunt. After it, the circulation is more stable.",
   svg,
   [show("#l-h", "h", note="HLHS: single systemic right ventricle."),
    pulse("#s1", "n", times=2, scale=1.3, note="Stage I: Norwood."), hide("#l-h", dur=0.2), show("#l-n", at=0.3),
    show("#gap", "g", opacity=0.25, dur=0.6, note="Interstage mortality: most late deaths before the BCPS."), pulse("#gap", at=0.6, times=3, scale=1.0), pulse("#s2", at=1.6, times=2, scale=1.3), show("#l-g", at=0.3)],
   hidden=["#gap", "#l-h", "#l-n", "#l-g"]),
 TB("The book's figures",
   "{a}Hospital mortality at experienced centres is about 20%, not 5%. {b}One-year survival is about 60%. {c}Residual gradients occur at the distal arch, not the pulmonary valve. Results have improved since.",
   ["", "Book's figure"],
   [ROW(["Hospital mortality", "≈ 20%"], "a"), ROW(["One-year survival", "≈ 60%"], "b"), ROW(["Residual gradient", "distal **arch**"], "c")]),
 R("Take home. {a}The weeks between Norwood and Glenn are the dangerous ones. {answer}Most late deaths occur before the second stage.",
   [("a", "HLHS: watch the **interstage** closely")],
   "B · **Before the second stage**"),
])
