from sb import *
from atlas import *
from parts import plaque, badge

svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="cat"><path d="M940 80 C820 120 720 300 660 470 L648 540" fill="none" stroke="#8F8A80" stroke-width="7"/><ellipse cx="646" cy="560" rx="12" ry="30" fill="#F2CB5C" stroke="#9A7420" stroke-width="3"/></g>
  <path id="dis" d="M640 580 C632 620 636 660 628 700" fill="none" stroke="#25282D" stroke-width="5" stroke-dasharray="6 6"/>
  {plaque("p2", 440, 520, 14)}{plaque("p3", 735, 470, 14)}
  <g id="old">{tube("M452 300 C380 360 340 480 360 600", 14, "neu", cap="round")}</g>
  {badge("b-1", 900, 560, "A · multivessel disease", "#C0392B")}
  {badge("b-2", 900, 630, "C · cardiogenic shock", "#C0392B")}
  {badge("b-3", 900, 700, "D · previous bypass", "#C0392B")}
  {lab("l-f", 910, 200, ["angioplasty fails:", "the artery closes", "or tears"], (640, 620), "bad")}
""")

save(55, "Emergency bypass after failed angioplasty", "55", [
 Q("The question. Which features raise mortality after emergency bypass for failed angioplasty?", "Emergency CABG after **failed PTCA**: what raises mortality?"),
 A("The answers are {reveal}A, C and D. {state}Multivessel disease, cardiogenic shock, and previous bypass surgery.",
   ["Multivessel disease", "Rescue atherectomy", "Cardiogenic shock before CABG", "Previous bypass", "All of the above"], [0, 2, 3],
   "**A, C, D**."),
 DIV,
 D("Rushed to theatre",
   "{f}The balloon fails: the artery closes, or tears, and the patient is rushed to the operating room. {a}With disease in several vessels, more muscle is at risk. {c}Shock before the operation is the strongest predictor of death. {d}A previous bypass makes the operation slower, and protecting the heart harder.",
   svg,
   [show("#cat", "f", dur=0.8), show("#dis", at=0.8, dur=0.6, note="Failed PTCA: occlusion or dissection."), show("#l-f", at=1.0),
    show("#p2", "a", pop=True), show("#p3", at=0.3, pop=True), show("#b-1", at=0.6, pop=True, note="Multivessel disease: more myocardium at risk."),
    show("#b-2", "c", pop=True, note="Cardiogenic shock: the strongest predictor."),
    show("#old", "d", dur=0.6), show("#b-3", at=0.4, pop=True, note="Redo surgery: slower, harder protection.")],
   hidden=["#cat", "#dis", "#p2", "#p3", "#old", "#b-1", "#b-2", "#b-3", "#l-f"]),
 WN("{b}Rescue atherectomy is not one of the risk factors, so all of the above is wrong.",
    [W("b", "Rescue atherectomy", "**Not** a risk factor."), W("b", "All of the above", "Wrong, because of B.")]),
 R("Take home. {a}Many vessels, shock, or a redo. {answer}A, C and D.",
   [("a", "Multivessel, **shock**, redo")],
   "A, C, D"),
])
