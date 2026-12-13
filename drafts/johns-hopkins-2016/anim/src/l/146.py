from sb import *
from atlas import *
from parts import plaque, brain_small

GY, GH = 560, 300
svg = SVG("-130 -210 1090 1140", brain_small() + ext() + plaque("cp", 590, 96, 14) + plaque("q1", 446, 310, 13) + plaque("q2", 474, 214, 13) + plaque("q3", 566, 152, 13) + f"""
  <path id="fe" d="M450 290 C470 170 500 150 490 110 L480 66 C478 20 540 -40 560 -100" fill="none" stroke="none"/>
  {gauge("gr", -112, GY, 96, GH, "#8E5C80", "stroke risk", 0.12)}
  {lab("l-c", 760, 60, ["carotid", "disease"], (604, 96), "bad", frm=(756, 70))}
  {lab("l-a", -112, 60, ["the same disease", "in the arch"], (440, 306), "bad", frm=(60, 110))}
  {lab("l-e", 760, -130, ["emboli from", "the aorta"], (640, -120), "bad", frm=(756, -124))}
  {lab("l-d", -112, 470, ["tighter carotid,", "higher risk"], cls="hl", lh=34)}
""")

save(146, "Carotid disease and CABG", "30.1", [
 Q("The question. Which of the following is correct regarding perioperative stroke?",
   "Which is correct regarding **perioperative stroke**?"),
 A("The correct answer is {reveal}D. {state}Carotid disease is a risk factor for aortic arch atherosclerosis.",
   ["More than half of CABG stroke patients have significant carotid disease", "Carotid occlusion: a stroke incidence of 3 percent after CABG", "The degree of carotid disease is not associated with stroke risk",
    "Carotid disease is a risk factor for aortic arch atherosclerosis", "Finding carotid disease does not increase the risk of stroke"], 3,
   "Carotid disease marks **atherosclerosis of the aortic arch**."),
 DIV,
 D("One disease, two places",
   "{c}Plaque in a carotid artery is a warning. {a}The same disease usually lies in the aortic arch as well. {e}During the operation, the handled aorta sheds emboli, and they reach the brain. That is why most patients with a stroke after bypass surgery do not have significant carotid disease. {d}Still, the tighter the carotid, the higher the risk, and it is highest when the artery is occluded.",
   svg,
   [show("#cp", "c", pop=True, note="Carotid disease."), show("#l-c", at=0.2),
    show("#q1, #q2, #q3", "a", pop=True, stagger=0.25, note="It is a risk factor for, and a marker of, aortic arch atherosclerosis."), show("#l-a", at=0.3),
    flow("#fe", "e", until="d", count=5, dur=2.0, color="#25282D", r=7, note="Aortic emboli: a major cause of stroke after coronary bypass."), show("#emb .em", at=1.0, stagger=0.3), show("#l-e", at=1.2), hide("#l-c", dur=0.2),
    to("#cp", "d", attr={"rx": 22, "ry": 26}, dur=2.0, note="The risk of stroke rises with the degree of carotid disease; highest with occlusion."), to("#grf", attr=gset(GY, GH, 0.85), dur=2.4), show("#l-d", at=0.3), hide("#l-a", dur=0.2)],
   hidden=["#cp", "#q1", "#q2", "#q3", "#emb .em", "#l-c", "#l-a", "#l-e", "#l-d"]),
 WN("Why not the others? {a}Most stroke patients do not have significant carotid disease. {b}An occluded carotid carries the highest risk, not a low one. {c}The degree of disease does matter, and finding it does raise the risk.",
    [W("a", "A · more than half", "most have **no** significant carotid disease"), W("b", "B · occlusion, 3 percent", "occlusion carries the **highest** risk"), W("c", "C, E · no association", "risk rises with the degree of disease")]),
 R("Take home. {a}A diseased carotid points to a diseased aorta. {answer}Carotid disease is a risk factor for aortic arch atherosclerosis.",
   [("a", "Diseased carotid: suspect the **aorta**")],
   "D · **A risk factor for arch atherosclerosis**"),
])
