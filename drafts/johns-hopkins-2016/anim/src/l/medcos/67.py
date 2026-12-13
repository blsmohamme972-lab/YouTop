from sb import *
from atlas import *
from parts import axes

FIS = "M352 712 C380 760 440 760 470 720 C500 690 520 720 520 760"
CONT = "M120 760 " + " ".join(f"L{150 + i * 60} {700 if i % 2 == 0 else 730} L{180 + i * 60} {740 if i % 2 == 0 else 720}" for i in range(11))
svg = SVG("-60 30 1420 900", ext() + f"""
  <g id="fi">{tube(FIS, 20, "art", cap="round")}</g>
  <path id="ff" d="M456 482 C402 484 352 524 330 602 C324 642 332 682 352 712 C380 760 440 760 470 720 C500 690 520 720 520 760" fill="none" stroke="none"/>
  <g id="ph"><rect x="900" y="640" width="420" height="190" rx="16" fill="#FBF9F4" stroke="#8F8A80" stroke-width="3"/>
   <path id="cm" d="M930 760 L960 700 L990 790 L1020 710 L1050 780 L1080 720 L1110 770 L1140 730 L1170 760 L1200 740 L1230 755 L1260 745 L1290 750" fill="none" stroke="#C0392B" stroke-width="5"/>
   <text class="mono" x="1300" y="820" text-anchor="end">SYSTOLE AND DIASTOLE</text></g>
  {lab("l-f", 910, 200, ["a coronary fistula: an", "artery opens straight", "into a right chamber"], (500, 740), "bad")}
  {lab("l-m", 910, 470, ["flow in systole and", "diastole: a continuous", "murmur, like a PDA"], cls="bad")}
""")

save(67, "A murmur like a ductus", "67", [
 Q("The question. Which congenital coronary lesion gives a murmur similar to that of a patent ductus arteriosus?", "Which coronary lesion sounds like a **PDA**?"),
 A("The answer is {reveal}C. {state}A coronary artery fistula.",
   ["Left coronary from the pulmonary artery", "Right coronary from the pulmonary artery", "Coronary artery fistula", "Membrane over the left main ostium"], 2, "**Coronary artery fistula**."),
 DIV,
 D("A short circuit",
   "{f}In a coronary fistula, a coronary artery opens straight into a chamber, most often on the right side of the heart. {m}The aorta is at higher pressure than that chamber all through the cycle, so blood runs through the fistula in systole and in diastole. The murmur is continuous, like that of a ductus, but usually heard lower on the chest.",
   svg,
   [show("#fi", "f", dur=0.8, note="A coronary artery fistula into the right ventricle."), show("#l-f", at=0.6),
    flow("#ff", "m", count=8, dur=2.0, color="#C0392B", r=8, note="Flow in both systole and diastole."), show("#ph", at=0.4), drw("#cm", at=0.6, dur=2.0), show("#l-m", at=1.0)],
   hidden=["#fi", "#ph", "#l-f", "#l-m"]),
 WN("{a}A left coronary from the pulmonary artery causes ischaemia and failure, not a ductus-like murmur. {b}A right coronary from it is often silent. {d}An ostial membrane narrows; it does not shunt.",
    [W("a", "Left coronary from the PA", "**Ischaemia** and failure."), W("b", "Right coronary from the PA", "Often **silent**."), W("d", "Ostial membrane", "**Narrows**, does not shunt.")]),
 R("Take home. {a}Flow in both phases means a continuous murmur. {answer}A coronary artery fistula.",
   [("a", "**Fistula**: continuous murmur")],
   "C · **Coronary fistula**"),
])
