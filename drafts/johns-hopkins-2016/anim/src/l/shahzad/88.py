from sb import *
from atlas import *
from parts import vt

svg = SVG("-190 30 1120 960", ext() + f"""
  <path id="sep" d="M640 520 C610 560 570 590 520 640 C490 670 470 700 456 730" fill="none" stroke="#C0392B" stroke-width="9" stroke-dasharray="14 8" stroke-linecap="round"/>
  <path id="cutl" d="M560 470 C590 490 630 500 668 494" fill="none" stroke="#25282D" stroke-width="6" stroke-dasharray="12 8"/>
  <path id="isch" d="M560 600 C520 660 480 720 470 780 C520 800 580 760 620 700 C640 660 630 620 600 590 Z" fill="#7C8592" opacity=".45"/>
  <g id="ecg"><rect x="-170" y="830" width="560" height="120" rx="14" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><path d="{vt(-150, 900, 520, 7)}" fill="none" stroke="#C0392B" stroke-width="5"/></g>
  {lab("l-p", -170, 110, ["The pulmonary root", "is taken out, to", "replace the aortic valve"], (620, 400), "", frm=(100, 200))}
  {lab("l-s", -170, 110, ["The first septal artery", "runs just behind it,", "in the muscle"], (560, 610), "hl", frm=(100, 200))}
  {lab("l-c", -170, 110, ["A cut too deep injures", "it: the septum is", "ischaemic"], cls="bad")}
""")

save(88, "The Ross procedure", "88", [
 Q("The question. After a Ross procedure, a patient has many ventricular arrhythmias. What is the most likely cause?",
   "After a **Ross procedure**: frequent **ventricular arrhythmias**. Most likely cause?"),
 A("The correct answer is {reveal}C. {state}Damage to a coronary vessel.",
   ["Poor myocardial protection", "Paravalvular leak", "Damage to a coronary vessel", "Trauma to the right ventricle", "Persistent pulmonary regurgitation"], 2,
   "The **first septal artery** was injured."),
 DIV,
 D("The artery behind the pulmonary root",
   "{p}In the Ross procedure, the patient's own pulmonary valve is excised, and moved to the aortic position. {s}The first septal branch of the left anterior descending artery runs in the muscle just behind the pulmonary root. {c}An incision too close to the leaflets can cut it. The septum becomes ischaemic, and ventricular arrhythmias follow. It can also show as heart failure.",
   svg,
   [pulse("#pa", "p", times=2, scale=1.03, note="Ross: pulmonary autograft harvested for the aortic position."), show("#l-p", at=0.3),
    show("#sep", "s", dur=0.8, note="First septal perforator of the LAD lies just posterior to the pulmonary root."), hide("#l-p", dur=0.2), show("#l-s", at=0.3),
    show("#cutl", "c", dur=0.5, note="Injury during autograft harvest: septal ischaemia, ventricular arrhythmias."), to("#sep", at=0.6, attr={"stroke": "#7C8592"}, dur=0.8), show("#isch", at=1.0, opacity=0.45, dur=1.0), hide("#l-s", dur=0.2), show("#l-c", at=0.3), show("#ecg", at=1.4)],
   hidden=["#sep", "#cutl", "#isch", "#ecg", "#l-p", "#l-s", "#l-c"]),
 WN("Why not the others? {a}Poor myocardial protection is tempting, but it is not particular to this operation. {d}The right ventricle and {e}the new pulmonary valve do not explain arrhythmias from the septum.",
    [W("a", "A · protection", "not **specific** to the Ross"), W("d", "D · right ventricle", "not the **septum**"), W("e", "E · pulmonary regurgitation", "does not cause **arrhythmias** early")]),
 R("Take home. {a}Harvesting the pulmonary root puts the first septal artery at risk. {answer}Coronary damage causes the arrhythmias.",
   [("a", "Ross hazard: the **first septal perforator**")],
   "C · **Damage to a coronary vessel**"),
])
