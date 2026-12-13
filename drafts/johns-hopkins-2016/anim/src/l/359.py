from sb import *
from atlas import lab, DEFS
from parts import *

svg = SVG("-170 40 1100 800", DEFS + heart4() + f"""
  <text id="t-l" x="322" y="560" text-anchor="middle" style="font-size:44px;font-weight:700;fill:#25282D">LV</text><text class="s" x="322" y="618" text-anchor="middle">morphological</text>
  <text id="t-r" x="604" y="560" text-anchor="middle" style="font-size:44px;font-weight:700;fill:#25282D">RV</text><text class="s" x="604" y="618" text-anchor="middle">morphological</text>
  <path id="f1" d="M310 310 C380 380 520 430 600 640" fill="none" stroke="none"/><path id="f2" d="M610 310 C530 380 390 430 320 640" fill="none" stroke="none"/>
  <path id="f0" d="M610 310 C612 400 606 520 600 640" fill="none" stroke="none"/>
  {badge("b-a", -150, 330, "atrial switch", "#2F7D5B")}{badge("b-s", -150, 400, "arterial switch", "#2F7D5B")}{badge("b-r", -150, 470, "Rastelli", "#2F7D5B")}{badge("b-g", -150, 540, "Glenn", "#2F7D5B")}
  {badge("b-f", -150, 660, "Fontan", "#8A9099")}<path id="strike" d="M-160 684 L0 684" stroke="#25282D" stroke-width="4" stroke-linecap="round" fill="none"/>
  {lab("l-n", -140, 130, ["Corrected transposition:", "the right ventricle", "pumps to the body"], cls="bad")}
  {lab("l-a", -140, 130, ["Atrial switch:", "the venous returns", "are crossed"], cls="hl")}
  {lab("l-s", -140, 130, ["Arterial switch:", "the left ventricle", "takes the aorta"], cls="good")}
  {lab("l-f", -150, 740, ["one-ventricle", "route: not part"], cls="s", lh=30)}
""")

save(359, "Congenitally corrected transposition", "75.5", [
 Q("The question. Which of the following is not performed during an anatomic biventricular repair?",
   "Which is **not** performed in an **anatomic biventricular repair**?"),
 A("The correct answer is {reveal}E. {state}An extracardiac Fontan procedure.",
   ["An intraatrial switch", "An LV to aortic intracardiac baffle in the setting of VSD and PS", "A Rastelli procedure", "A Glenn anastomosis", "An extracardiac Fontan procedure"], 4,
   "A **Fontan** is a one-ventricle route: not an anatomic repair."),
 DIV,
 D("The double switch",
   "{n}In corrected transposition the ventricles are exchanged. Red blood from the left atrium enters a morphological right ventricle, which must pump to the body, and in time it fails. {a}The anatomic repair crosses the venous returns with an atrial switch, {s}and exchanges the great arteries with an arterial switch. Now the morphological left ventricle serves the body. {r}With a septal defect and pulmonary stenosis, a Rastelli tunnel and conduit take the place of the arterial switch, and a Glenn is often added. {f}A Fontan is the opposite idea: a circulation with one ventricle.",
   svg,
   [flow("#f0", "n", until="a", count=4, dur=1.6, color="#C0392B", r=9, note="ccTGA: the morphological right ventricle is the systemic ventricle."), show("#l-n", at=0.2), pulse("#t-r", at=0.6, times=2, scale=1.2),
    flow("#f1", "a", until="r", count=4, dur=1.6, color="#5B6EBA", r=9, note="Atrial switch (Senning or Mustard): the venous returns are redirected."), flow("#f2", at=0.3, until="r", count=4, dur=1.6, color="#C0392B", r=9), show("#b-a", at=0.3, pop=True), hide("#l-n", dur=0.2), show("#l-a", at=0.3),
    show("#b-s", "s", pop=True, note="Arterial switch: the morphological left ventricle becomes systemic."), to("#lv", fill="#DCE4F4", dur=0.8), to("#rv", fill="#F8E6E1", dur=0.8), pulse("#t-l", at=0.6, times=2, scale=1.2), to("#lvot, #av", opacity=0, dur=0.6), hide("#l-a", dur=0.2), show("#l-s", at=0.3),
    show("#b-r", "r", pop=True, note="With VSD and pulmonary stenosis: a Rastelli-type repair; a Glenn is often added."), show("#b-g", at=2.6, pop=True),
    show("#b-f", "f", pop=True, note="A Fontan is a single-ventricle pathway: not part of a biventricular repair."), drw("#strike", at=0.8, dur=0.5), show("#l-f", at=1.2)],
   hidden=["#b-a", "#b-s", "#b-r", "#b-g", "#b-f", "#l-n", "#l-a", "#l-s", "#l-f"]),
 P("Why bother",
   "{a}A right ventricle is not built for a lifetime of systemic pressure. {b}The anatomic repair gives that work back to the left ventricle.",
   [I("a", "A systemic **right** ventricle fails with time", icon="alert"), I("b", "Anatomic repair: the **left** ventricle serves the body", icon="check")]),
 R("Take home. {a}Atrial switch plus arterial switch, or Rastelli, with or without a Glenn. {answer}An extracardiac Fontan is not part of an anatomic biventricular repair.",
   [("a", "Double switch: **two** ventricles")],
   "E · **An extracardiac Fontan**"),
])
