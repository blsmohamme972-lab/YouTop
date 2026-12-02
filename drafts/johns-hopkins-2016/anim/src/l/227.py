from sb import *

cells = ""
for r in range(4):
    for c in range(6):
        x = 96 + c * 116 + (58 if r % 2 else 0); y = 196 + r * 84
        cells += (f'<g class="cell"><rect x="{x}" y="{y}" width="104" height="34" rx="17" fill="#9B3D3A" stroke="#D98272" stroke-width="3"/>'
                  f'<ellipse cx="{x + 52}" cy="{y + 17}" rx="13" ry="7" fill="#5A1F22"/></g>')
fib = "".join(f'<path class="fib" d="{d}" fill="none" stroke="#E8DCC0" stroke-width="5" stroke-linecap="round" opacity=".85"/>' for d in [
    "M90 250 C200 230 260 300 380 270 C470 250 520 320 640 290", "M150 420 C260 390 330 450 450 420 C560 395 640 450 800 420",
    "M260 180 C300 260 250 340 300 420 C330 470 310 500 330 540", "M620 180 C590 260 650 330 610 410 C590 460 620 500 600 540",
    "M430 330 C500 350 560 340 700 360"])
spark = "M100 500 L220 380 L300 440 L420 300 L500 400 L610 250 L690 330 L810 210"

svg = SVG("40 110 820 500", f"""
  {cells}
  {fib}
  <path id="spark" d="{spark}" fill="none" stroke="#FFD166" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>
  <g id="t-n"><text class="good" x="450" y="580" text-anchor="middle">Normal: fibres side by side</text></g>
  <g id="t-d"><text class="bad" x="450" y="580" text-anchor="middle">HCM: thick fibres in disarray</text></g>
  <g id="t-a"><text class="hl" x="450" y="580" text-anchor="middle">Ground for ventricular arrhythmia</text></g>
""")

save(227, "Hypertrophic cardiomyopathy", "46.2", [
 Q("The question. Which histopathologic or genetic finding is true in hypertrophic cardiomyopathy?",
   "Which of the following histopathologic and genetic findings is **true** in patients with **HCM**?"),
 A("The correct answer is {reveal}D: it is a genetically diverse disease. {state}Many genes, and many mutations, lead to the same disease.",
   ["The myocardial fibers are hypertrophied and arranged in parallel sheets", "There is organized whirling of the fibers",
    "Most cases are not familial", "It is a genetically diverse disease", "All family members should undergo genetic testing"], 3,
   "HCM is a **genetically diverse** disease: many genes, over a thousand mutations."),
 DIV,
 D("Under the microscope",
   "{norm}Normal heart muscle is orderly: its fibres run side by side. {dis}In hypertrophic cardiomyopathy the fibres are thick and in disarray, crossing each other in whorls, {fib}with fibrosis between them. {arr}This chaos is the ground for the arrhythmias that cause sudden death.",
   svg,
   [pulse(".cell", "norm", times=1, scale=1.05, note="Normal myocardium: fibres in parallel."), show("#t-n"),
    hide("#t-n", "dis", dur=0.3),
    to(".cell", rotation="random(-80, 80)", scaleY=1.45, x="random(-16, 16)", y="random(-12, 12)", transformOrigin="50% 50%", dur=1.8, stagger=0.03, ease="power2.inOut",
       note="HCM: hypertrophied fibres in disarray, in disorganised whorls."), show("#t-d", at=0.8),
    drw(".fib", "fib", dur=1.2, stagger=0.15, note="Fibrosis runs between them."),
    hide("#t-d", "arr", dur=0.3), drw("#spark", dur=1.4, note="The disorder is the substrate of ventricular arrhythmia and sudden death."), show("#t-a", at=0.5)]),
 F("The real thing", "{a}Here are the thick myocytes, {b}here the disarray, {c}and here the fibrosis.",
   "lib:images/kirklin-5e/fig-19.11.jpg", "Kirklin/Barratt-Boyes Cardiac Surgery, 5th ed., Fig. 19.11",
   [M("box", "a", x=0.01, y=0.01, w=0.47, h=0.48, label="Hypertrophied myocytes", side="bottom"),
    M("box", "b", x=0.505, y=0.01, w=0.485, h=0.48, label="Myocyte disarray", tone="bad", side="bottom"),
    M("box", "c", x=0.01, y=0.505, w=0.47, h=0.485, label="Interstitial fibrosis", tone="hl", side="top")]),
 TB("The genetics",
    "{g}More than ten genes, mostly of the sarcomere, {m}and over a thousand mutations. {i}Inheritance is autosomal dominant, so most cases are familial. {t}Test the patient first; then relatives, for that mutation.",
    ["", "In HCM"],
    [ROW(["Genes", "More than 10, mostly sarcomere proteins"], "g", True), ROW(["Mutations", "Over 1,000"], "m"),
     ROW(["Inheritance", "Autosomal dominant: most cases familial"], "i"), ROW(["Testing", "The patient first, then relatives for that mutation"], "t")]),
 R("Take home. {a}Disarray under the microscope, diversity in the genes. {answer}Hypertrophic cardiomyopathy is a genetically diverse disease.",
   [("a", "**Disarray** under the microscope, **diversity** in the genes")],
   "D · HCM is a **genetically diverse** disease"),
])
