from sb import *
import random
random.seed(3)

def sinus(x0, y, n=3, gap=112):
    d = f"M{x0} {y}"
    for k in range(n):
        d += " l14 0 q9 -16 18 0 l10 0 l5 8 l8 -62 l8 74 l6 -20 l12 0 q12 -22 24 0"
        d += f" l{gap - 105} 0"
    return d
def afib(x0, y, x1, beats):
    d, x = f"M{x0} {y}", x0
    while x < x1:
        if beats and x >= beats[0]:
            beats.pop(0); d += " l4 8 l8 -62 l8 74 l6 -20"; x += 26
        else:
            dy = random.choice([-7, 6, -5, 8, -8, 5]); d += f" q5 {dy} 10 0"; x += 10
    return d

svg = SVG("40 70 820 680", f"""
  <!-- the appendage, then the atrium over its neck -->
  <path d="M468 286 C520 220 600 190 660 150 C700 124 760 110 790 150 C814 184 790 230 750 250 C690 280 600 300 536 356 Z" fill="#3A1820" stroke="#B8707A" stroke-width="7" stroke-linejoin="round"/>
  <g fill="none" stroke="#6E3A44" stroke-width="5" stroke-linecap="round"><path d="M610 200 L630 262"/><path d="M660 172 L684 244"/><path d="M712 150 L736 226"/></g>
  <path d="M80 430 C80 290 220 230 360 248 C480 264 540 344 540 464 C540 604 420 700 280 700 C160 700 80 604 80 430 Z" fill="#3A1820" stroke="#B8707A" stroke-width="7"/>
  <path d="M474 300 L530 350" stroke="#3A1820" stroke-width="16" stroke-linecap="round"/>
  <text class="mono" x="290" y="500" text-anchor="middle">LEFT ATRIUM</text>
  <path id="fin" d="M360 430 C460 330 600 250 742 176" fill="none"/><path id="fout" d="M744 204 C640 268 520 340 400 450" fill="none"/>
  <path id="clot" d="M700 152 C730 122 780 132 786 166 C790 202 750 238 716 230 C690 222 680 178 700 152 Z" fill="#7F1D1D" stroke="#DC2626" stroke-width="4"/>
  <g id="l-app"><text x="540" y="150" text-anchor="end">Appendage</text><path class="lead" d="M548 144 L640 168"/></g>
  <g id="l-brisk"><text class="good" x="600" y="372">Brisk flow</text></g>
  <g id="l-stasis"><text class="bad" x="600" y="372">Stasis</text></g>
  <g id="l-clot"><text class="bad" x="764" y="334" text-anchor="middle">Thrombus</text></g>
  <!-- the rhythm -->
  <rect class="panel" x="524" y="592" width="330" height="140" rx="18"/>
  <text id="t-sr" class="mono" x="689" y="580" text-anchor="middle" style="fill:#4ADE80">SINUS RHYTHM</text>
  <text id="t-af" class="mono" x="689" y="580" text-anchor="middle" style="fill:#F87171">ATRIAL FIBRILLATION</text>
  <path id="e-sr" d="{sinus(540, 678, 3, 100)}" fill="none" stroke="#4ADE80" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
  <path id="e-af" d="{afib(540, 678, 836, [566, 622, 728, 772])}" fill="none" stroke="#F87171" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/>
""")

save(214, "Surgery for atrial fibrillation", "43.4", [
 Q("The question. Which of these is not an indication for surgical ablation?",
   "Which of the following is **not** an indication for **surgical ablation**?"),
 A("The correct answer is {reveal}D: a patient with atrial fibrillation and a left atrial appendage thrombus. {state}A clot is not a reason to ablate.",
   ["A symptomatic patient with AF undergoing another cardiac surgical procedure",
    "An asymptomatic patient with AF undergoing another cardiac surgical procedure",
    "Stand-alone surgery after two failed catheter ablations",
    "A patient with atrial fibrillation and a left atrial appendage thrombus",
    "A contraindication to long-term anticoagulation and a CHADS score of 3"], 3,
   "AF with a **left atrial appendage thrombus** is not, by itself, an indication for surgical ablation."),
 DIV,
 D("Why a clot forms",
   "{sr}In sinus rhythm the left atrial appendage contracts and empties briskly. {af}In atrial fibrillation it stops contracting, and blood stagnates. {clot}A thrombus forms. {no}It is a consequence of fibrillation, treated with anticoagulation: not a reason to ablate.",
   svg,
   [drw("#e-sr", "sr", dur=1.4, note="Sinus rhythm: the appendage contracts and empties briskly."), show("#t-sr"), show("#l-app"),
    flow("#fin", until="af", count=4, dur=1.0), flow("#fout", until="af", count=4, dur=1.0, at=0.5), show("#l-brisk", at=0.4),
    hide("#e-sr, #t-sr, #l-brisk", "af", dur=0.3),
    drw("#e-af", dur=1.6, note="Atrial fibrillation: the appendage no longer contracts. Blood stagnates."), show("#t-af", at=0.2),
    flow("#fin", count=2, dur=3.6, r=8), show("#l-stasis", at=0.5),
    show("#clot", "clot", pop=True, dur=1.0, note="A thrombus forms in the appendage."), show("#l-clot", at=0.5), hide("#l-stasis", dur=0.3),
    pulse("#clot", "no", times=2, scale=1.08, note="It is treated with anticoagulation: not, in itself, a reason to ablate.")]),
 F("The Cox-Maze lesions",
   "Surgical ablation, the Cox-Maze, {pv}isolates the pulmonary veins, {line}adds lines that block re-entry {ra}in both atria, {laa}and removes the appendage.",
   "lib:images/sabiston-chest/fig-90.4.jpg", "Sabiston & Spencer Surgery of the Chest, Fig. 90.4",
   [M("ring", "pv", x=0.468, y=0.565, r=0.062, label="Pulmonary veins isolated", tone="good", side="bottom"),
    M("pointer", "line", x=0.455, y=0.69, label="Line to the mitral annulus", side="bottom"),
    M("pointer", "ra", x=0.63, y=0.5, label="Right atrial lines", side="bottom"),
    M("ring", "laa", x=0.386, y=0.37, r=0.035, label="Left appendage removed", tone="hl", side="top")],
   crop={"x": 0.28, "y": 0.19, "w": 0.52, "h": 0.81}),
 P("When it is indicated",
   "It is indicated {a}when a patient with fibrillation has another cardiac operation, {b}alone, after failed catheter ablation, {c}or when anticoagulation is impossible and the stroke risk is high.",
   [I("a", "With another cardiac operation", "Symptomatic AF, and selected patients without symptoms", "good", "check"),
    I("b", "Stand-alone", "After failed catheter ablation", "good", "check"),
    I("c", "No anticoagulation possible", "With a high stroke risk, such as a CHADS score of 3", "good", "check")]),
 R("Take home. {a}Ablate during another heart operation, or after catheter ablation has failed. {answer}An appendage thrombus is not an indication.",
   [("a", "Ablate **during another operation**, or after failed catheter ablation")],
   "D · An **appendage thrombus** is not an indication"),
])
