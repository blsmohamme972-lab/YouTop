from sb import *
from atlas import *

emb = SVG("-60 100 960 840", f"""
  {embryo()}
  <path id="e1" fill="none" stroke="none" d="M690 430 C560 350 420 372 372 444"/><path id="e2" fill="none" stroke="none" d="M690 470 C640 478 620 500 584 508"/><path id="e3" fill="none" stroke="none" d="M690 580 C560 660 420 640 380 580"/>
  <g id="cross"><path class="ln-accent" stroke-width="8" fill="none" stroke-linecap="round" d="M318 300 L366 348 M366 300 L318 348"/></g>
  <text class="s" x="460" y="136" text-anchor="middle">foregut</text><text class="s" x="690" y="136" text-anchor="middle">aorta</text>
  <g id="l-b"><path class="lead" d="M330 500 L110 500"/><circle class="dot" cx="110" cy="500" r="5"/><text class="s" x="98" y="508" text-anchor="end">lung buds</text></g>
  <g id="l-s"><path class="lead" d="M392 618 L200 712"/><circle class="dot" cx="200" cy="712" r="5"/><text class="s" x="188" y="720" text-anchor="end">splanchnic plexus</text></g>
  <g id="l-6"><text class="s" x="-40" y="220">sixth arch:</text><text class="s" x="-40" y="252">the pulmonary artery</text></g>
  <g id="l-m"><text class="bad big" x="-40" y="912">The plexus persists: MAPCAs</text></g>
""")
big = SVG("-130 120 1000 800", f"""
  {mapcas()}
  <g id="l-pa"><path class="lead" d="M384 388 L150 300"/><circle class="dot" cx="150" cy="300" r="5"/><text class="s" x="138" y="276" text-anchor="end">true pulmonary</text><text class="s" x="138" y="308" text-anchor="end">arteries: small</text></g>
  <g id="l-pr"><path d="M534 404 L534 580 M534 404 L522 404 M534 580 L522 580" fill="none" stroke="#3E8F6E" stroke-width="5" stroke-linecap="round"/></g>
  <g id="l-pt"><text class="good big" x="-116" y="850">Proximal descending aorta</text><text class="s" x="-116" y="888">where most collaterals arise</text></g>
""")

save(326, "Pulmonary atresia with VSD and MAPCAs", "69.1", [
 Q("The question. Which is correct regarding the anatomy of pulmonary atresia with ventricular septal defect and major aortopulmonary collaterals?",
   "Which is correct regarding the anatomy of **PA-VSD with MAPCAs**?"),
 A("The correct answer is {reveal}B. {state}The collaterals probably originate from the splanchnic vessels.",
   ["A large central confluence of the main PAs is usually present", "The MAPCAs probably originate from the splanchnic vessels", "Most MAPCAs originate from the distal descending thoracic aorta",
    "The VSD is typically posteriorly malaligned", "The defect is not associated with the VATER syndrome"], 1,
   "MAPCAs probably originate from the **splanchnic vessels**."),
 DIV,
 D("Old vessels that never left",
   "{b}In the early embryo, the lung buds grow from the foregut, and their first blood comes from the gut's own vessels: the splanchnic plexus. {s}Normally the sixth arch takes over, and the plexus fades. {x}In pulmonary atresia it never arrives. The old vessels persist, and grow.",
   emb,
   [show("#l-b", "b", note="The lung buds are first fed by a splanchnic plexus."), flow("#e1", at=1.4, until="s", count=3, dur=1.6, color="#FBF9F4", r=7), flow("#e2", at=1.4, until="s", count=2, dur=1.0, color="#FBF9F4", r=7), flow("#e3", at=1.4, until="s", count=3, dur=1.6, color="#FBF9F4", r=7), show("#l-s", at=2.2),
    show("#six", "s", dur=0.9, note="Normally the sixth arch becomes the pulmonary artery."), show("#l-6", at=0.3), to(".spl, .splo", at=1.2, opacity=0.2, dur=1.0), hide("#l-s", at=1.2, dur=0.4),
    show("#cross", "x", pop=True, note="Pulmonary atresia: the plexus persists as collaterals."), to("#six", at=0.2, opacity=0.25, dur=0.6), to(".spl, .splo", at=0.6, opacity=1, dur=0.8),
    to(".spl", at=1.2, attr={"stroke-width": 13}, dur=1.4), to(".splo", at=1.2, attr={"stroke-width": 19}, dur=1.4), show("#l-m", at=1.8)],
   hidden=["#l-b", "#l-s", "#six", "#l-6", "#cross", "#l-m"]),
 D("What it leaves behind",
   "{m}Most collaterals leave the proximal descending thoracic aorta, and wind their way to the lungs. {p}The true central pulmonary arteries are small, or absent.",
   big,
   [show("#m1, #m3, #m2, #m4", "m", stagger=0.3, note="Collaterals arise mostly from the proximal descending aorta."), show("#l-pr", at=0.8), show("#l-pt", at=1.0),
    flow("#f1", at=1.4, until="p", count=3, dur=1.6, color="#FBF9F4", r=6), flow("#f3", at=1.6, until="p", count=3, dur=1.6, color="#FBF9F4", r=6), flow("#f2", at=1.8, until="p", count=3, dur=1.6, color="#FBF9F4", r=6), flow("#f4", at=2.0, until="p", count=3, dur=1.6, color="#FBF9F4", r=6),
    pulse("#tpa", "p", note="The true pulmonary arteries are small or absent."), show("#l-pa")],
   hidden=["#m1", "#m2", "#m3", "#m4", "#z1", "#z2", "#z3", "#z4", "#l-pa", "#l-pr", "#l-pt"]),
 WN("{a}A large central confluence is the exception, not the rule. {c}The collaterals leave the proximal aorta, not the distal. {d}The defect is an anterior malalignment, as in tetralogy. {e}And the lesion can come with VATER.",
    [W("a", 0, "Central PAs are **small or absent**"), W("c", 2, "From the **proximal** descending aorta"), W("d", 3, "**Anterior** malalignment, as in tetralogy"), W("e", 4, "It **is** associated with VATER")]),
 R("Take home. {a}No pulmonary artery arrived, so the gut's old vessels stayed. {answer}The collaterals probably originate from the splanchnic vessels.",
   [("a", "The sixth arch fails; the **splanchnic plexus persists**")],
   "B · **MAPCAs come from the splanchnic vessels**"),
])
