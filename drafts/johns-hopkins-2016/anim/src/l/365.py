from sb import *
from atlas import *
from parts import ta_heart

svg = SVG("-190 60 1100 900", ta_heart() + f"""
  <path id="fa" d="M282 150 L282 330 C290 380 340 410 388 408" fill="none" stroke="none"/>
  <path id="fb" d="M584 380 C620 376 650 400 646 450 C640 520 610 580 596 640" fill="none" stroke="none"/>
  <path id="fv" d="M590 640 C570 600 540 580 486 580 C440 584 436 600 444 560 C450 500 462 440 472 404 C490 350 520 300 560 268 L796 244" fill="none" stroke="none"/>
  {lab("l-n", -170, 150, ["Tricuspid atresia:", "a muscular floor,", "no valve"], (330, 508), "bad", frm=(-40, 240))}
  {lab("l-a", -170, 150, ["All venous blood", "crosses the", "atrial septum"], cls="hl")}
  {lab("l-v", -170, 660, ["The right ventricle", "fills only through", "a VSD"], (486, 580), "good", frm=(60, 700))}
  {lab("l-s", -170, 840, ["small right ventricle,", "no inlet portion"], cls="s", lh=30)}
  {lab("l-b", -170, 330, ["large right", "atrium"], cls="s", lh=30)}
""")

save(365, "Tricuspid atresia", "77.1", [
 Q("The question. Which is correct regarding morphology of tricuspid atresia?",
   "Which is correct regarding the **morphology of tricuspid atresia**?"),
 A("The correct answer is {reveal}D. {state}A V S D is usually present.",
   ["The least common type of single ventricle is tricuspid atresia", "The right atrium is small", "The right ventricle is hypoplastic and lacks an outflow portion",
    "A VSD is usually present", "The ventriculoarterial connection is usually discordant"], 3,
   "In tricuspid atresia, a **VSD** is usually present."),
 DIV,
 D("One way in",
   "{n}In tricuspid atresia there is no opening between the right atrium and the right ventricle: only a muscular floor. {a}So all the venous blood must cross the atrial septum to the left heart, where it mixes. {v}The only way into the right ventricle, and on to the lungs, is a ventricular septal defect. That is why one is usually present. {s}The right ventricle is small and has no inlet portion, and the right atrium is large.",
   svg,
   [pulse("#floor", "n", times=3, scale=1.05, note="No connection from the right atrium to the right ventricle."), show("#l-n", at=0.2),
    flow("#fa", "a", until="s", count=4, dur=1.8, color="#5B6EBA", r=9, note="An obligatory right-to-left shunt across the atrial septum."), show("#asd", at=0.3), flow("#fb", at=1.2, until="s", count=4, dur=1.8, color="#8E5C80", r=9),
    to("#lac, #lv", at=1.4, fill=MIX, dur=1.0), hide("#l-n", dur=0.2), show("#l-a", at=0.3),
    flow("#fv", "v", until="s", count=5, dur=2.4, color="#8E5C80", r=9, note="The right ventricle and the lungs are fed through the VSD."), show("#vsd", at=0.1, pop=True), to("#rv", at=0.6, fill=MIX, dur=0.8), show("#l-v", at=0.3),
    show("#l-s", "s", note="A hypoplastic right ventricle without its inlet; a large right atrium."), show("#l-b", at=1.6), pulse("#ra", at=1.6, times=2, scale=1.03)],
   hidden=["#asd", "#vsd", "#l-n", "#l-a", "#l-v", "#l-s", "#l-b"]),
 WN("Why not the others? {a}Tricuspid atresia is one of the common single-ventricle lesions. {b}The right atrium is large. {c}The right ventricle lacks its inlet, not its outflow. {e}And the great arteries are usually normally connected.",
    [W("a", "A · least common", "one of the **common** types"), W("b", "B · small right atrium", "it is **large**"), W("c", "C · lacks an outflow", "it lacks the **inlet**"), W("e", "E · usually discordant", "usually **concordant**")]),
 R("Take home. {a}No tricuspid valve: blood goes round through two holes. {answer}A V S D is usually present.",
   [("a", "ASD in, **VSD** to the lungs")],
   "D · **A VSD is usually present**"),
])
