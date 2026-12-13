from sb import *
from atlas import *
from parts import vf, badge

svg = SVG("-190 30 1120 960", heart() + f"""
  <g id="as"><path d="M540 380 L566 402 M600 380 L574 402" stroke="#8C7A46" stroke-width="14" stroke-linecap="round"/></g>
  <path id="pale" d="M688 462 C716 540 706 650 654 740 C624 798 584 846 552 858 C522 800 508 700 510 610 C511 550 520 500 540 462 Z" fill="#B7BCC4" opacity=".0"/>
  {gauge("bp", -150, 520, 96, 280, "#C97868", "blood pressure", 0.8)}
  <g id="ecg"><rect x="-170" y="860" width="560" height="100" rx="14" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/><path d="{vf(-150, 910, 520, 14)}" fill="none" stroke="#C0392B" stroke-width="4"/></g>
  {badge("b-i", -170, 420, "anaesthetic induction", "#2D6CB0")}
  {lab("l-v", -170, 110, ["A tight aortic valve:", "the ventricle is thick,", "and needs pressure"], (570, 390), "", frm=(100, 200))}
  {lab("l-p", -170, 110, ["Induction drops the", "pressure: the thick", "muscle is not perfused"], cls="bad")}
  {lab("l-a", -170, 110, ["and the heart arrests", "on the table"], cls="bad")}
""")

save(89, "Aortic stenosis and anaesthesia", "89", [
 Q("The question. A patient arrests as anaesthesia is being induced. Which cardiac lesion most commonly presents this way?",
   "**Arrest at induction** of anaesthesia: the commonest lesion?"),
 A("The correct answer is {reveal}C. {state}Aortic stenosis.",
   ["Aortic regurgitation", "Mitral stenosis", "Aortic stenosis", "Mitral regurgitation", "Mixed aortic valve disease"], 2,
   "**Aortic stenosis**."),
 DIV,
 D("A thick ventricle, a falling pressure",
   "{v}Behind a tight aortic valve, the left ventricle is thick, and depends on a good perfusion pressure. {p}Induction of anaesthesia lowers the blood pressure, and the thick muscle is no longer perfused. {a}The patient can arrest on the table.",
   svg,
   [show("#as", "v", pop=True, note="Severe aortic stenosis: concentric LV hypertrophy."), to("#lv", at=0.3, scale=0.82, svgOrigin="600 660", dur=1.6), show("#l-v", at=0.3),
    show("#b-i", "p", pop=True, note="Induction: vasodilatation and hypotension."), to("#bpf", at=0.4, attr=gset(520, 280, 0.2), dur=2.0), to("#pale", at=1.0, opacity=0.55, dur=1.6), hide("#l-v", dur=0.2), show("#l-p", at=0.3),
    show("#ecg", "a", dur=0.4, note="Subendocardial ischaemia and cardiac arrest."), hide("#l-p", dur=0.2), show("#l-a", at=0.3)],
   hidden=["#as", "#ecg", "#b-i", "#l-v", "#l-p", "#l-a"]),
 P("Be there at induction",
   "{a}The other group at the same risk is patients with significant left main coronary disease. {b}For both, the surgeon should be in theatre while the patient is put to sleep.",
   [I("a", "Also: **left main** disease", tone="bad", icon="alert"), I("b", "Surgeon **in theatre** at induction", icon="check")]),
 R("Take home. {a}A thick ventricle cannot tolerate a fall in pressure. {answer}Aortic stenosis is the lesion that arrests at induction.",
   [("a", "AS and left main: **surgeon present**")],
   "C · **Aortic stenosis**"),
])
