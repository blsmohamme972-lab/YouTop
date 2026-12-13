from sb import *
from atlas import *

svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="lm">{tube("M612 446 C630 462 642 478 648 494", 16, "ven", cap="round")}</g>
  <path id="steal" d="M628 872 C676 722 672 582 648 494 C640 474 626 458 612 446 C620 400 636 360 652 318" fill="none" stroke="none"/>
  <g id="lig"><path d="M612 470 L650 440" stroke="#25282D" stroke-width="10" stroke-linecap="round"/><path d="M600 460 L640 430" stroke="#25282D" stroke-width="6" stroke-linecap="round"/></g>
  <path id="col" d="M456 482 C402 484 352 524 330 602 C380 700 520 760 628 760 C660 700 670 600 650 500" fill="none" stroke="none"/>
  {lab("l-s", 910, 160, ["the ischaemia: low", "pressure, and steal back", "into the pulmonary artery"], (640, 600), "bad")}
  {lab("l-l", 910, 420, ["if the infant worsens:", "tie the coronary at", "its origin"], (630, 455), "good")}
  {lab("l-c", 910, 660, ["the left system is then", "fed by collaterals from", "the right; reimplantation", "is preferred when possible"], cls="")}
""")

save(117, "ALCAPA in a failing infant", "117", [
 Q("The question. A two-month-old with ischaemia has the left coronary arising from the pulmonary artery. Which statement is true?", "**ALCAPA**, ischaemic infant: which is true?"),
 A("The answer is {reveal}D. {state}If the infant deteriorates, ligating the coronary at its origin is a viable option.",
   ["Ischaemia from poorly oxygenated blood", "Selective angiography forbidden", "Wait for the artery to grow", "Deteriorating: ligate at the origin", "Always found in the first year"], 3, "**D**."),
 DIV,
 D("Stop the steal",
   "{s}The ischaemia comes from low perfusion pressure, and from blood running backwards out of the left coronary into the pulmonary artery. {l}Tying the coronary at its origin stops that steal. {c}The left system is then fed by collaterals from the right coronary. Today, reimplanting it into the aorta is preferred whenever possible.",
   svg,
   [show("#lm", "s", dur=0.4), flow("#steal", at=0.4, count=6, dur=1.8, color="#2D6CB0", r=8, note="Coronary steal into the pulmonary artery."), show("#l-s", at=0.6),
    show("#lig", "l", pop=True, note="Ligation at the origin stops the steal."), show("#l-l", at=0.4),
    flow("#col", "c", count=6, dur=1.8, color="#C0392B", r=8, note="Collaterals from the right coronary."), show("#l-c", at=0.6)],
   hidden=["#lm", "#lig", "#l-s", "#l-l", "#l-c"]),
 WN("{a}The problem is pressure and steal, not desaturation. {b}Angiography is not forbidden. {c}Waiting for growth is wrong. {e}Some patients are found only in later life.",
    [W("a", "Poorly oxygenated blood", "**Pressure** and **steal**."), W("b", "No angiography", "**Not** forbidden."), W("c", "Wait for growth", "**Wrong**."), W("e", "Always found in year one", "Some **later**.")]),
 R("Take home. {a}Tie it to stop the steal; reimplant if you can. {answer}D.",
   [("a", "ALCAPA: **ligation** is an option")],
   "D · **Ligation**"),
])
