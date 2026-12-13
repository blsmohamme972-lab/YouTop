from sb import *
from atlas import *

svg = SVG("-190 40 1120 920", heart() + f"""
  <path id="thr" d="M560 800 C580 770 610 770 620 800 C612 828 572 830 560 800 Z" fill="#7C3A30" stroke="#45221B" stroke-width="3"/>
  <ellipse id="veg" cx="646" cy="548" rx="22" ry="16" fill="#D8BA52" stroke="#7A6520" stroke-width="3"/>
  <path id="mvx" d="M694 448 C704 486 702 510 690 530" stroke="#C0392B" stroke-width="7" fill="none"/>
  <path id="emb" d="M590 790 C590 680 570 560 552 456 C476 410 430 350 432 296 C438 196 520 136 612 160 C722 190 750 300 742 396" fill="none" stroke="none"/>
  <path id="emb2" d="M646 548 C620 500 580 470 552 456 C476 410 430 350 432 296 C438 196 500 150 520 150 L512 84" fill="none" stroke="none"/>
  {lab("l-d", -170, 130, ["Dilated", "cardiomyopathy:", "a clot in the", "big ventricle"], (590, 800), "", frm=(60, 230))}
  {lab("l-p", -170, 130, ["Mitral prolapse:", "a damaged leaflet"], (694, 480), "")}
  {lab("l-e", -170, 130, ["Endocarditis:", "a vegetation"], (646, 548), "")}
  {lab("l-s", -170, 760, ["All three can", "send emboli into", "the body"], cls="bad")}
""")

save(53, "Systemic embolism", "53", [
 Q("The question. Three patients: dilated cardiomyopathy, mitral valve prolapse, and mitral endocarditis. Which feature do they all most likely share?",
   "Dilated cardiomyopathy, mitral prolapse, mitral endocarditis. What do **all three** share?", facts=["52 y: dilated cardiomyopathy", "18 y: mitral valve prolapse", "30 y: mitral endocarditis"]),
 A("The correct answer is {reveal}E. {state}A risk of systemic thromboembolism.",
   ["Decreased compliance", "Depressed myocardial contractility", "Infectious aetiology", "Mitral valve stenosis", "Risk of systemic thromboembolism"], 4,
   "All three can cause **systemic emboli**."),
 DIV,
 D("Three sources, one way out",
   "{d}In dilated cardiomyopathy, the big, weak ventricle lets a clot form. {p}In mitral prolapse, the myxomatous leaflet's damaged surface invites clot and infection. {e}In endocarditis, a vegetation grows on the valve. {s}Each can break off and leave through the aorta, to the brain, the spleen, the kidneys or the gut.",
   svg,
   [show("#thr", "d", pop=True, note="Dilated cardiomyopathy: mural thrombus, thromboembolism."), show("#l-d", at=0.3),
    show("#mvx", "p", dur=0.6, note="Mitral prolapse: myxomatous leaflets, endothelial disruption."), hide("#l-d", dur=0.2), show("#l-p", at=0.3),
    show("#veg", "e", pop=True, note="Infective endocarditis: systemic embolism is frequent."), hide("#l-p", dur=0.2), show("#l-e", at=0.3),
    flow("#emb", "s", count=3, dur=2.4, color="#45221B", r=10, note="Systemic emboli: brain, spleen, kidney, liver, iliac and mesenteric arteries."), flow("#emb2", at=0.6, count=3, dur=2.2, color="#7A6520", r=9), hide("#l-e", dur=0.2), show("#l-s", at=0.4)],
   hidden=["#thr", "#veg", "#mvx", "#l-d", "#l-p", "#l-e", "#l-s"]),
 WN("Why not the others? {b}Poor contractility belongs to the cardiomyopathy alone. {c}Infection, to the endocarditis alone. {d}And none of them narrows the mitral valve: two make it leak.",
    [W("b", "A, B · compliance, contractility", "the **cardiomyopathy** only"), W("c", "C · infection", "the **endocarditis** only"), W("d", "D · mitral stenosis", "**none** of them")]),
 R("Take home. {a}Different hearts, the same danger. {answer}All three share a risk of systemic thromboembolism.",
   [("a", "Clot, leaflet, vegetation: **emboli**")],
   "E · **Systemic thromboembolism**"),
])
