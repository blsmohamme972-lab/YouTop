from sb import *
from atlas import *
from parts import MEMB

svg = SVG("-190 60 1100 900", heart() + MEMB("M258 512 C290 470 314 448 334 434 M354 420 C366 410 376 402 386 394", "rmem") + f"""
  <path id="asd" d="M384 408 C440 386 520 376 584 380" fill="none" stroke="#3F4D94" stroke-width="7" stroke-dasharray="4 13" stroke-linecap="round"/>
  <path id="fi" d="M222 690 L222 520 C240 470 300 420 384 406 C440 386 520 376 584 380 C620 376 650 400 646 450 C640 520 610 580 596 640" fill="none" stroke="none"/>
  {lab("l-m", -170, 150, ["Subdivided right", "atrium: a large valve", "of the inferior", "vena cava"], (300, 462), "hl", frm=(60, 270))}
  {lab("l-i", -170, 150, ["It steers that blood", "through an atrial", "septal defect"], cls="hl")}
  {lab("l-c", -170, 720, ["Blue blood reaches", "the body:", "cyanosis"], cls="bad")}
""")

save(382, "Cor triatriatum", "80.3", [
 Q("The question. Which is correct regarding pathophysiology of subdivided atrium?",
   "Which is correct regarding the **pathophysiology of subdivided atrium**?"),
 A("The correct answer is {reveal}C. {state}Cyanosis is frequent, due to preferential shunting from the I V C through an A S D.",
   ["Severe pulmonary hypertension: small fenestration and an open atrial septum", "A large ASD increases pulmonary hypertension due to left-to-right shunting",
    "Cyanosis is frequent due to preferential shunting from the IVC through an ASD", "Elevated central venous pressures can occur with a large ASD and RVOT obstruction",
    "Obstruction of pulmonary arterial outflow is the key hemodynamic feature"], 2,
   "Subdivided right atrium: IVC blood crosses an ASD. **Cyanosis**."),
 DIV,
 D("Steered across",
   "{m}In a subdivided right atrium, a large persisting valve of the inferior vena cava forms a membrane. {i}It steers blood from the inferior vena cava across the atrium, straight through an atrial septal defect, into the left heart. {c}Blue blood reaches the body, so cyanosis is frequent.",
   svg,
   [show("#rmem", "m", pop=True, note="Cor triatriatum dexter: a large persistent valve of the IVC."), show("#l-m", at=0.3),
    flow("#fi", "i", count=6, dur=3.0, color="#3F4D94", r=9, note="Preferential streaming of IVC blood through the ASD."), show("#asd", at=0.4), hide("#l-m", dur=0.2), show("#l-i", at=0.3),
    to("#lac, #lv", "c", fill=MIX, dur=1.0, note="A right-to-left shunt at atrial level: cyanosis."), show("#l-c", at=0.3)],
   hidden=["#rmem", "#asd", "#l-m", "#l-i", "#l-c"]),
 CMP("Right or left",
   "{a}On the right, the membrane diverts caval blood: cyanosis. {b}On the left, it obstructs the pulmonary veins. A small opening with an intact septum gives the worst pulmonary hypertension, and a large atrial defect decompresses it.",
   SIDE("a", "Right atrium", "sky", ["IVC blood through an ASD", "**Cyanosis**"]),
   SIDE("b", "Left atrium", "hl", ["Pulmonary **venous** obstruction", "Small opening, intact septum: worst", "A large ASD **decompresses**"])),
 R("Take home. {a}The valve of the inferior vena cava points at the septum. {answer}Cyanosis is frequent, due to preferential shunting from the I V C through an A S D.",
   [("a", "Right-sided membrane: a **right-to-left** stream")],
   "C · **Cyanosis**: IVC blood through an ASD"),
])
