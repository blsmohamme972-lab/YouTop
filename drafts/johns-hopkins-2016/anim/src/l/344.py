from sb import *
from atlas import *

svg = SVG("0 60 1000 880", DEFS + f"""
  <g id="rsa2">{tube("M580 506 C440 460 280 420 110 330", 26, "mix", cap="round")}</g>
  <g id="duct">{tube("M500 640 C580 600 650 540 694 470", 50, "mix")}</g>
  <g id="dao"><g id="rsa1">{tube("M704 544 C660 532 620 518 580 506", 26, "mix")}</g>{tube("M704 450 C770 390 830 350 910 330", 26, "mix", cap="round")}{tube("M700 430 L712 920", 60, "mix", cap="round")}</g>
  {tube("M392 410 L350 150 M410 410 L480 150", 26, "mix", cap="round")}{tube("M450 920 C450 780 440 640 420 520 C412 470 404 430 396 392", 64, "mix", cap="round")}
  <path id="gap" d="M440 384 C520 330 620 350 690 410" fill="none" stroke="#767D86" stroke-width="5" stroke-dasharray="10 10"/>
  <g id="lig"><path d="M612 500 L604 528 M632 506 L624 534" stroke="#25282D" stroke-width="7" stroke-linecap="round"/></g>
  {lab("l-as", 60, 700, ["ascending aorta:", "the two carotids"], (430, 600), "s", frm=(250, 680), lh=30)}
  {lab("l-de", 780, 700, ["descending", "aorta"], (716, 660), "s", frm=(776, 690), lh=30)}
  {lab("l-g", 470, 300, ["the arch is", "interrupted"], cls="bad", anchor="start")}
  {lab("l-d", 520, 720, ["ductus"], (590, 590), "s", frm=(560, 700))}
  {lab("l-r", 60, 230, ["aberrant right", "subclavian artery"], (240, 384), "hl", frm=(160, 280))}
  {lab("l-c", 40, 820, ["Tied and divided:", "the aorta is free"], cls="good")}
  {lab("l-j", 700, 720, ["joined without", "tension"], cls="good")}
""")

save(344, "Truncus arteriosus", "72.4", [
 Q("The question. Which is correct regarding surgical technique for repair of truncus arteriosus?",
   "Which is correct regarding **repair of truncus arteriosus**?"),
 A("The correct answer is {reveal}B. {state}An anomalous right subclavian artery from the descending aorta can be ligated and divided in the setting of interrupted aortic arch.",
   ["A composite bioprosthesis is the preferred conduit for discontinuous PAs", "With interrupted arch, an anomalous right subclavian artery can be ligated and divided",
    "Bronchial compression is avoided by limiting mobilization", "The fundamental goal is to narrow the common valve orifice", "Postrepair stenosis is best treated by balloon valvuloplasty"], 1,
   "With interrupted arch, an **aberrant right subclavian** can be **divided**."),
 DIV,
 D("Freeing the descending aorta",
   "{g}Truncus can come with an interrupted arch: the ascending aorta feeds the head, and the ductus feeds the descending aorta. {r}Sometimes the right subclavian artery arises from the descending aorta, and holds it down. {c}That artery can be tied and divided. {j}The descending aorta is then free. It is brought up and joined to the ascending aorta, without tension.",
   svg,
   [show("#l-g", "g", note="Interrupted aortic arch: the lower body depends on the ductus."), show("#l-as", at=0.6), show("#l-de", at=1.0), show("#l-d", at=1.4), pulse("#gap", at=0.2, times=2, scale=1.03),
    pulse("#rsa2", "r", times=2, scale=1.03, note="An anomalous right subclavian artery from the descending aorta tethers it."), show("#l-r", at=0.3), hide("#l-g, #l-d, #l-as, #l-de", dur=0.3),
    show("#lig", "c", pop=True, note="It can be ligated and divided."), hide("#rsa1", at=0.8, dur=0.4), hide("#lig", at=0.8, dur=0.4), hide("#l-r", dur=0.2), show("#l-c", at=0.5),
    hide("#duct, #gap", "j", dur=0.5, note="The freed descending aorta reaches the ascending aorta without tension."), to("#dao", at=0.5, rotation=-22, svgOrigin="712 920", dur=2.0, ease="power1.inOut"), show("#l-j", at=2.0)],
   hidden=["#lig", "#l-as", "#l-de", "#l-g", "#l-d", "#l-r", "#l-c", "#l-j"]),
 P("The rest of the repair",
   "{a}The right ventricle is joined to the pulmonary arteries with a valved conduit, usually a homograft. {b}The goal is to separate the two circulations. {c}Mobilizing the aorta well protects the left main bronchus from compression.",
   [I("a", "RV to PA: a **valved conduit** (homograft)"), I("b", "Goal: **separate** the circulations"), I("c", "Good mobilization protects the **bronchus**")]),
 R("Take home. {a}Dividing the aberrant artery frees the aorta. {answer}An anomalous right subclavian artery from the descending aorta can be ligated and divided.",
   [("a", "Divide it: a **tension-free** arch")],
   "B · **Ligate and divide the aberrant subclavian**"),
])
