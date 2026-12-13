from sb import *
from atlas import *

ART = "M742 592 C700 720 590 748 500 716 C410 684 320 640 252 604"
VEN = "M232 584 C300 420 560 396 690 500 C726 530 756 560 776 590"
hrt = lambda x, y, s: f'<path transform="translate({x} {y}) scale({s})" d="M0 -8 C-18 -36 -56 -8 0 38 C56 -8 18 -36 0 -8 Z" fill="#D63C20" stroke="#8C2B21" stroke-width="3.5" stroke-linejoin="round"/>'
svg = SVG("0 60 1000 860", f"""
  {DEFS}{ground(240, 806, 120, 16)}{ground(760, 806, 180, 18)}
  {person(760, 800, "adult", "ven", 520)}{person(240, 800, "child", "gold", 320)}
  <g id="hc">{hrt(240, 592, 0.9)}</g><g id="ha">{hrt(760, 440, 1.5)}</g>
  <g id="ta">{tube(ART, 16, "art", cap="round")}</g><g id="tv">{tube(VEN, 16, "ven", cap="round")}</g>
  <g id="pump"><circle cx="500" cy="716" r="40" fill="#CBD0D5" stroke="#767D86" stroke-width="4"/><path d="M500 684 L500 748 M468 716 L532 716" stroke="#4E545B" stroke-width="6" stroke-linecap="round"/></g>
  <path id="fa" d="{ART}" fill="none" stroke="none"/><path id="fv" d="{VEN}" fill="none" stroke="none"/>
  {lab("l-c", 60, 380, ["The child:", "heart opened"], cls="")}
  {lab("l-p", 560, 180, ["A parent: the living", "heart-lung machine"], cls="hl")}
  {lab("l-a", 380, 800, ["oxygenated blood", "to the child"], cls="bad s", lh=30)}
  {lab("l-v", 330, 330, ["venous blood", "back to the parent"], cls="sky s", lh=30)}
""")

save(116, "History of bypass", "24.1", [
 Q("The question. Which surgeon pioneered cross-circulation?",
   "Who pioneered **cross-circulation**?"),
 A("The correct answer is {reveal}C. {state}Walton Lillehei pioneered controlled cross-circulation.",
   ["Gibbon", "Bigelow", "Lillehei", "Kirklin", "Mayo"], 2,
   "**Lillehei** pioneered controlled cross-circulation."),
 DIV,
 D("Two circulations, joined",
   "{c}In 1954 there was no reliable heart-lung machine for a child whose heart had to be opened. {p}Lillehei's answer was a second person, usually a parent. {a}A pump carried the parent's oxygenated blood to the child, {v}and returned the child's venous blood to the parent. The parent's heart and lungs worked for both.",
   svg,
   [pulse("#child", "c", note="1954: a child with a defect inside the heart."), show("#l-c", at=0.2),
    pulse("#adult", "p", note="The donor: usually a parent with a compatible blood group."), show("#l-p", at=0.2),
    drw("#ta path", "a", dur=1.2, note="Arterial blood from the parent perfuses the child."), show("#pump", at=0.5, pop=True), flow("#fa", at=1.0, count=6, dur=2.6, color="#E8472A", r=8), show("#l-a", at=0.8),
    drw("#tv path", "v", dur=1.2, note="The child's venous blood returns to the parent to be oxygenated."), flow("#fv", at=1.0, count=6, dur=2.6, color="#5B6EBA", r=8), show("#l-v", at=0.8), pulse("#ha", at=1.6, times=3)],
   hidden=["#pump", "#l-c", "#l-p", "#l-a", "#l-v"]),
 F("Controlled cross-circulation",
   "This is the original method. {pt}The patient, with the heart open. {dn}The donor, cannulated in the groin. {pm}And between them a pump, that kept the exchange of blood exactly equal.",
   "lib:images/cohn-adult-cardiac-5e/fig-1.4.jpg", "Cardiac Surgery in the Adult, Fig. 1.4",
   [M("pointer", "pt", x=0.17, y=0.33, label="The patient"), M("pointer", "dn", x=0.74, y=0.33, label="The donor"), M("ring", "pm", x=0.36, y=0.15, r=0.09, label="Pump: equal exchange", tone="hl")]),
 TB("The pioneers",
    "{b}Bigelow pioneered hypothermia. {g}Gibbon did the first successful operation with a heart-lung machine, in 1953. {l}Lillehei: cross-circulation, 1954. {k}Kirklin developed the pump oxygenator at the Mayo Clinic.",
    ["Surgeon", "Known for"],
    [ROW(["Bigelow", "Hypothermia"], "b"), ROW(["Gibbon", "Heart-lung machine, 1953"], "g"), ROW(["**Lillehei**", "Cross-circulation, 1954"], "l", hi=True), ROW(["Kirklin", "Pump oxygenator, Mayo Clinic"], "k")]),
 R("Take home. {a}Before the oxygenator was reliable, a parent's circulation supported the child. {answer}Lillehei pioneered cross-circulation.",
   [("a", "A **parent** as the heart-lung machine, 1954")],
   "C · **Lillehei**"),
])
