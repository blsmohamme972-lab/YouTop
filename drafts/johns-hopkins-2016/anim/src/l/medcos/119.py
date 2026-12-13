from sb import *
from atlas import *
from h4 import h4

PH = "M-180 820 L-150 820 L-140 760 L-130 880 L-120 820 L-40 820 L-34 780 L-28 860 L-22 820 L-4 820 L2 790 L8 850 L14 820 L140 820"
svg = SVG("-200 30 1480 900", h4() + f"""
  <g id="cv"><path d="M300 470 C380 520 460 540 500 540 C540 540 620 520 700 470" fill="none" stroke="#C9B6DA" stroke-width="18" stroke-linecap="round"/></g>
  <g id="ph"><path d="{PH}" fill="none" stroke="#25282D" stroke-width="4"/><text class="s" x="-40" y="740">A2 P2</text></g>
  {lab("l-d", 870, 150, ["a hole in the atrial and", "ventricular septum, with", "one common valve"], (500, 500), "")}
  {lab("l-p", 130, 620, ["fixed splitting of S2"], cls="hl", anchor="end")}
  {lab("l-r", 870, 640, ["pulmonary resistance rises", "early: catheterize, and", "repair in infancy"], cls="bad")}
""")

save(119, "Atrioventricular septal defect", "119", [
 Q("The question. A one-year-old in heart failure has an atrioventricular septal defect. Which statements are true?", "**AVSD**, one-year-old: which are true?"),
 A("The answers are {reveal}A, B and D. {state}Fixed splitting, catheterization for resistance, and classification by the anterior leaflet.",
   ["Fixed splitting of S2", "Catheterize for pulmonary resistance", "Band to let the child grow", "Classified by the anterior leaflet", "Repair after age 2"], [0, 1, 3], "**A, B, D**."),
 DIV,
 D("A hole at the crux",
   "{d}In an atrioventricular septal defect, there is a hole in both the atrial and the ventricular septum, with one common valve. {p}The atrial part gives fixed splitting of the second sound. {r}Pulmonary resistance rises early, so even with a clear echo, catheterization measures it, and the repair is done in infancy.",
   svg,
   [show("#h-pri", "d", pop=True), show("#h-vsd", at=0.3, pop=True), show("#cv", at=0.6, dur=0.6, note="Common AV valve over both defects."), show("#l-d", at=0.8),
    drw("#ph path", "p", dur=1.2), show("#ph", "p", dur=0.2, note="Fixed splitting."), show("#l-p", at=0.6),
    show("#l-r", "r", at=0.2, note="Early rise in PVR: catheterize; repair in infancy.")],
   hidden=["#h-sv", "#h-sec", "#h-pri", "#h-vsd", "#cv", "#ph", "#l-d", "#l-p", "#l-r"]),
 TB("Rastelli types",
   "{a}The complete form is classified by the anterior, or superior bridging, leaflet of the common valve: Rastelli types A, B and C. {c}Banding is now rarely used, and repair waits not for two years, but is done in infancy.",
   ["Type", "Superior bridging leaflet"],
   [ROW(["A", "Divided, attached to the septum"], "a"), ROW(["B", "Attached to an RV papillary muscle"]), ROW(["C", "Free-floating, bridging far"]), ROW(["Timing", "Repair in infancy"], "c", hi=True)]),
 R("Take home. {a}Fixed split, measure the resistance, name it by the anterior leaflet. {answer}A, B and D.",
   [("a", "AVSD: **Rastelli** by the anterior leaflet")],
   "A, B, D"),
])
