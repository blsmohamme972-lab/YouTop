from sb import *
from atlas import *

svg = SVG("-110 40 1090 950", heart("hlhs") + """
  <path id="f1" fill="none" stroke="none" d="M700 370 C600 330 470 370 300 410 C290 470 330 520 350 600"/>
  <path id="f2" fill="none" stroke="none" d="M400 700 C440 560 470 400 566 270 C600 262 630 262 644 250 C648 230 650 214 652 196 C700 220 740 300 742 396"/>
  <path id="f3" fill="none" stroke="none" d="M560 158 C500 160 450 190 446 236 C426 290 424 350 440 410"/>
  <g id="l-m"><path class="lead" d="M700 446 L880 560"/><circle class="dot" cx="880" cy="560" r="5"/><text class="bad" x="800" y="600">mitral atresia</text></g>
  <g id="l-a"><path class="lead" d="M420 400 L110 330"/><circle class="dot" cx="110" cy="330" r="5"/><text class="bad" x="-96" y="290">aortic atresia</text></g>
  <g id="l-l"><path class="lead" d="M640 620 L880 700"/><circle class="dot" cx="880" cy="700" r="5"/><text class="s" x="800" y="740">left ventricle:</text><text class="s" x="800" y="772">only a slit</text></g>
  <g id="l-d"><path class="lead" d="M670 226 L860 130"/><circle class="dot" cx="860" cy="130" r="5"/><text class="s" x="800" y="90">the duct feeds</text><text class="s" x="800" y="122">the whole body</text></g>
  <g id="l-t"><path class="lead" d="M428 300 L110 200"/><circle class="dot" cx="110" cy="200" r="5"/><text class="s" x="-96" y="128">thread-like aorta</text><text class="s" x="-96" y="160">fills backwards:</text><text class="s" x="-96" y="192">the coronaries</text></g>
""")
L1 = ["#l-m", "#l-a", "#l-l", "#l-d", "#l-t"]

save(360, "Hypoplastic left heart syndrome", "76.1", [
 Q("The question. Which is the most common form of hypoplastic left heart syndrome?",
   "Which is the **most common form of HLHS**?"),
 A("The correct answer is {reveal}C. {state}Aortic atresia with mitral atresia.",
   ["Aortic stenosis with mitral stenosis", "Aortic atresia with mitral stenosis", "Aortic atresia with mitral atresia", "Aortic stenosis with mitral atresia", "Aortic atresia with interrupted aortic arch"], 2,
   "**Aortic atresia** with **mitral atresia**."),
 DIV,
 D("Two sealed doors",
   "{m}In the commonest form, the mitral valve is a sealed plate, {a}and so is the aortic valve. {l}With no way in and no way out, the left ventricle is only a slit in the wall.",
   svg,
   [show("#l-m", "m", note="Mitral atresia."), pulse("#mplate", at=0.2), show("#l-a", "a", note="Aortic atresia."), pulse("#aplate", at=0.2),
    show("#l-l", "l", note="The left ventricle is a slit-like cavity."), pulse("#lv", at=0.3)],
   hidden=L1),
 D("One ventricle for everything",
   "{v}Blood returning from the lungs must cross the atrial septum to the right side. {r}The right ventricle pumps it to the lungs, and through the duct to the whole body. {t}The thread-like ascending aorta fills backwards, only to feed the coronaries.",
   svg,
   [flow("#f1", "v", until="r", count=5, dur=2.2, color="#E8472A", r=8, note="Pulmonary venous return crosses the atrial septum."),
    flow("#f2", "r", until="t", count=7, dur=2.8, color="#8E5C80", r=8, note="The right ventricle supplies the lungs and, through the ductus, the systemic circulation."), show("#l-d", at=1.4), pulse("#pda", at=1.4),
    flow("#f3", "t", count=6, dur=2.4, color="#8E5C80", r=6, note="Retrograde flow in the tiny ascending aorta supplies the coronary arteries."), show("#l-t", at=0.4), pulse("#asc", at=0.4)],
   hidden=L1),
 P("The other forms",
   "{a}The other forms have stenosis of one or both valves. {b}They are less common, and leave a small but present left ventricle.",
   [I("a", "**Stenosis** of one or both valves: less common"), I("b", "They leave a **small but present** left ventricle")]),
 R("Take home. {a}Both left sided valves sealed, a slit for a ventricle, and a body that lives on the duct. {answer}Aortic atresia with mitral atresia.",
   [("a", "Systemic flow **depends on the ductus**")],
   "C · **Aortic atresia with mitral atresia**"),
])
