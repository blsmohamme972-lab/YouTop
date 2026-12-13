from sb import *
from atlas import *

RCC = "M420 392 C436 396 452 400 470 398"; RCC_P = "M420 392 C440 420 470 450 486 436"
svg = SVG("60 60 900 900", DEFS + tube("M380 380 L380 120", 150, "art", "ao") + tube("M630 380 L630 120", 150, "ven", "pa") + f"""
  <path id="lv" d="M230 380 L480 380 L480 860 C380 880 260 820 230 700 Z" fill="{RED}" stroke="#A9574A" stroke-width="4"/>
  <path id="rv" d="M520 380 L780 380 L780 700 C760 820 640 880 520 860 Z" fill="{BLUE}" stroke="#A9574A" stroke-width="4"/>
  <path id="sep" d="M476 470 L524 470 L524 870 L476 870 Z" fill="#E7A193" stroke="#A9574A" stroke-width="4"/>
  <path d="M310 392 C340 400 370 400 400 394" stroke="#C9B67E" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path id="rcc" d="{RCC}" stroke="#C0392B" stroke-width="9" fill="none" stroke-linecap="round"/>
  <path d="M556 392 C590 400 630 400 660 394 M670 394 C690 398 710 398 730 392" stroke="#C9B67E" stroke-width="8" fill="none" stroke-linecap="round"/>
  <path id="jet" d="M330 640 C380 560 440 470 500 430 C560 420 620 460 660 520" fill="none" stroke="none"/>
  <path id="inc" d="M600 220 L660 220" stroke="#25282D" stroke-width="6" stroke-dasharray="10 8"/>
  <path id="cond" d="M440 820 L560 820" stroke="#C3952E" stroke-width="10" stroke-dasharray="4 10" stroke-linecap="round"/>
  {lab("l-d", 80, 960, ["just under both valves: the rarest type, 5-7%"], cls="hl")}
  {lab("l-v", 80, 960, ["the jet pulls the right coronary cusp into the hole"], cls="bad")}
  {lab("l-p", 720, 200, ["approach:", "through the", "pulmonary artery"], cls="good", lh=34)}
  {lab("l-c", 600, 830, ["conduction tissue: below"], (540, 820), "", frm=(596, 822), lh=30)}
  <text class="s" x="310" y="640">LV</text><text class="s" x="690" y="640">RV</text>
""")

save(42, "Ventricular septal defect", "42", [
 Q("The question. Which statement about the supracristal, or doubly committed, ventricular septal defect is correct?",
   "Which is correct about the **supracristal (doubly committed) VSD**?"),
 A("The correct answer is {reveal}A. {state}It is the least common type of V S D in the Western Hemisphere.",
   ["It is the least common type of VSD in the Western Hemisphere", "The left coronary cusp usually prolapses", "It is best approached through a right atriotomy",
    "The tricuspid valve is involved in partial closure", "Conduction tissue lies superior to the defect"], 0,
   "Supracristal VSD: the **least common** type in the West."),
 DIV,
 D("Under both valves",
   "{d}A supracristal defect sits high in the outlet septum, just beneath both the aortic and the pulmonary valves. It is the rarest type in the West, about five to seven percent. {v}Blood rushing left to right through it pulls the neighbouring aortic cusp, usually the right coronary cusp, down into the hole: a Venturi effect, and aortic regurgitation follows. {p}It is closed through the pulmonary artery, not the tricuspid valve. {c}And the conduction tissue lies well below it.",
   svg,
   [show("#l-d", "d", note="Doubly committed, juxta-arterial: about 5-7% of VSDs in the West."), pulse("#sep", at=0.4, times=2, scale=1.01),
    flow("#jet", "v", count=6, dur=1.6, color="#8E5C80", r=9, note="Venturi effect: the right coronary cusp prolapses into the defect."), to("#rcc", at=1.0, attr={"d": RCC_P}, dur=1.6), hide("#l-d", dur=0.2), show("#l-v", at=0.4),
    show("#inc", "p", dur=0.5, note="Usually closed through the pulmonary artery."), show("#l-p", at=0.3),
    show("#cond", "c", dur=0.6, note="The conduction system lies inferior, away from the sutures."), show("#l-c", at=0.3)],
   hidden=["#inc", "#cond", "#l-d", "#l-v", "#l-p", "#l-c"]),
 WN("Why not the others? {b}The right coronary cusp prolapses, not the left. {c}It is hard to see through the tricuspid valve. {d}The tricuspid takes no part in closing it. {e}And conduction tissue lies below.",
    [W("b", "B · left coronary cusp", "the **right** one"), W("c", "C · right atriotomy", "through the **pulmonary artery**"), W("d", "D · tricuspid involved", "**not** near it"), W("e", "E · conduction superior", "**inferior**")]),
 R("Take home. {a}High, rare, and it steals an aortic cusp. {answer}The supracristal V S D is the least common type in the Western Hemisphere.",
   [("a", "Watch the **right coronary cusp**")],
   "A · **Least common type**"),
])
