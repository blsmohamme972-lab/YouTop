from sb import *
from atlas import *
from parts import badge

svg = SVG("60 60 1200 900", DEFS + root() + f"""
  <g id="bul">{cel("M372 690 C440 700 470 760 448 850 L372 880 Z", "muscle", hatch=True)}</g>
  <path id="cutm" d="M372 700 C420 712 440 760 426 840 L372 860 Z" fill="{RED}"/>
  <g id="pace"><rect x="140" y="160" width="110" height="80" rx="18" fill="#CBD0D5" stroke="#767D86" stroke-width="4"/><path d="M250 200 C300 220 320 320 330 420" fill="none" stroke="#767D86" stroke-width="5"/></g>
  {lab("l-s", 760, 600, ["a thick septum narrows", "the outflow; the mitral", "leaflet is drawn into it"], (450, 780), "bad")}
  {badge("b-1", 740, 120, "1 · beta-blocker, verapamil", "#2F7D5B")}
  {badge("b-2", 740, 190, "2 · dual-chamber pacing", "#2F7D5B")}
  {badge("b-3", 740, 260, "3 · myectomy ± mitral plication", "#2F7D5B")}
""")

save(44, "Treating obstructive HCM", "44", [
 Q("The question. Management of hypertrophic obstructive cardiomyopathy may include which?", "**HOCM**: which treatments?"),
 A("The answers are {reveal}A, C and D. {state}Propranolol and verapamil, dual-chamber pacing, and myectomy with mitral plication.",
   ["Propranolol and verapamil", "Aortic valve replacement", "Dual-chamber sequential pacing", "Septal myectomy with mitral plication"], [0, 2, 3], "**A, C, D**."),
 DIV,
 D("Relieve the outflow",
   "{s}The thick septum narrows the left ventricular outflow, and the anterior mitral leaflet is drawn into it in systole. {d}Beta-blockers and verapamil reduce contraction and improve filling: the first treatment. {p}Dual-chamber pacing changes the order of septal contraction, and can lower the gradient. {m}Surgery cuts away the bulging septum, sometimes with mitral plication.",
   svg,
   [show("#bul", "s", dur=0.6, note="Septal hypertrophy with systolic anterior motion."), to("#rootm", at=0.5, x=-50, dur=0.6, repeat=3, yoyo=True), show("#l-s", at=0.4),
    show("#b-1", "d", pop=True, note="Negative inotropes: first line."),
    show("#b-2", "p", pop=True, note="DDD pacing in selected patients."), show("#pace", at=0.3, dur=0.6),
    show("#b-3", "m", pop=True, note="Septal myectomy, with mitral plication if needed."), show("#cutm", at=0.4, dur=0.8)],
   hidden=["#bul", "#cutm", "#pace", "#l-s", "#b-1", "#b-2", "#b-3"]),
 WN("{b}The aortic valve is normal; replacing it does nothing for the obstruction below it.",
    [W("b", "Aortic valve replacement", "The valve is **normal**.")]),
 R("Take home. {a}Drugs first, pacing for some, myectomy for the rest. {answer}A, C and D.",
   [("a", "Drugs, **pacing**, myectomy")],
   "A, C, D"),
])
