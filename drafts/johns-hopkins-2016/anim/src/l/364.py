from sb import *
from atlas import *

BT = "M482 100 C404 120 368 220 370 312"; SN = "M612 650 C650 570 650 430 646 330"
def body(extra, front=""):
    return ext("pavsd", pa=44, front=front) + extra
a = SVG("-110 30 1030 900", body(f"""
  <path id="fs" fill="none" stroke="none" d="{BT} C330 326 220 328 156 332"/>
  <g id="l-s"><path class="lead" d="M388 190 L110 190"/><circle class="dot" cx="110" cy="190" r="5"/><text class="s" x="-96" y="118">Blalock-Taussig</text><text class="s" x="-96" y="150">shunt: from a branch</text><text class="s" x="-96" y="182">of the aorta</text></g>
  <g id="l-d"><text class="bad big" x="-96" y="836">Runs in diastole too</text><text class="s" x="-96" y="876">it steals from the coronaries</text></g>
""", front='<g id="bt">' + tube(BT, 22, "graft", cap="round") + '</g>'))
b = SVG("-110 30 1030 900", body(f"""
  <ellipse cx="612" cy="652" rx="20" ry="14" fill="#7C3A30" stroke="#5A2A22" stroke-width="3"/>
  <g id="sn">{tube(SN, 30, "graft", cap="round")}</g>
  <path id="fc" fill="none" stroke="none" d="{SN} C720 306 800 312 868 338"/>
  <g id="l-c"><path class="lead" d="M664 480 L860 600"/><circle class="dot" cx="860" cy="600" r="5"/><text class="s" x="800" y="640">conduit:</text><text class="s" x="800" y="672">ventricle</text><text class="s" x="800" y="704">to lungs</text></g>
  <g id="l-y"><text class="good big" x="-96" y="836">Flow only in systole</text><text class="s" x="-96" y="876">the coronaries are protected</text></g>
  <g id="l-t"><text class="good big" x="-96" y="130">Better at</text><text class="good big" x="-96" y="178">12 months</text><text class="s" x="-96" y="218">transplant-free</text><text class="s" x="-96" y="250">survival, in the</text><text class="s" x="-96" y="282">randomized trial</text></g>
"""))
COR = "#lad .body, #rca .body, #dg .body, #am .body"

save(364, "Hypoplastic left heart syndrome", "76.5", [
 Q("The question. Which is correct regarding outcomes after surgery for hypoplastic left heart syndrome?",
   "Which is correct regarding **outcomes after surgery for HLHS**?"),
 A("The correct answer is {reveal}D. {state}Use of a right ventricle to pulmonary artery conduit may improve outcomes after stage one reconstruction.",
   ["Ten-year survival is 25 percent", "Need for ECMO or VAD support prior to operation does not affect operative mortality", "Home monitoring programs do not significantly reduce interstage attrition",
    "Use of an RV-PA conduit may improve outcomes after stage I reconstruction", "The most common reintervention is revision of a lateral tunnel or extracardiac conduit"], 3,
   "An **RV-PA conduit** may improve outcomes after **stage I**."),
 DIV,
 D("The shunt that never rests",
   "{s}After stage one, the lungs need a source of blood. The classic choice is a Blalock Taussig shunt, from a branch of the aorta. {d}But it runs in diastole too: the diastolic pressure falls, and blood is stolen from the coronaries.",
   a,
   [show("#bt", "s", dur=0.8, note="Stage I with a modified Blalock-Taussig shunt."), show("#l-s", at=0.5), flow("#fs", at=1.0, until="d", count=5, dur=2.2, color="#E8472A", r=7),
    show("#l-d", "d", note="Continuous flow: diastolic runoff lowers coronary perfusion."), flow("#fs", count=7, dur=2.2, color="#E8472A", r=7), to(COR, at=0.6, stroke="#E9BDB4", dur=1.4)],
   hidden=["#bt", "#l-s", "#l-d"]),
 D("A conduit from the ventricle",
   "{c}The alternative is a conduit from the right ventricle to the pulmonary artery. {y}It flows only in systole, so the diastolic pressure and the coronaries are protected. {t}In the randomized trial, transplant free survival at twelve months was better with the conduit, though the advantage faded later.",
   b,
   [show("#sn", "c", dur=0.8, note="Right ventricle to pulmonary artery (Sano) conduit."), show("#l-c", at=0.5),
    flow("#fc", "y", count=4, dur=1.4, color="#2C3670", r=8, note="Systolic flow only: no diastolic runoff."), show("#l-y", at=0.4), pulse("#lad, #rca", at=1.0),
    show("#l-t", "t", note="SVR trial: better transplant-free survival at 12 months; the advantage faded later."), flow("#fc", count=4, dur=1.4, color="#2C3670", r=8)],
   hidden=["#sn", "#l-c", "#l-y", "#l-t"]),
 WN("{a}Ten year survival is well over fifty percent. {b}Needing ECMO or a device before surgery raises mortality. {c}And home monitoring does reduce deaths between the stages.",
    [W("a", 0, "Ten-year survival: **well over 50 percent**"), W("b", 1, "Preoperative ECMO or VAD: **higher** mortality"), W("c", 2, "Home monitoring **reduces** interstage deaths")]),
 R("Take home. {a}No diastolic runoff, better coronary perfusion. {answer}A right ventricle to pulmonary artery conduit may improve outcomes after stage one.",
   [("a", "Conduit: **no diastolic runoff**")],
   "D · **RV-PA conduit after stage I**"),
])
