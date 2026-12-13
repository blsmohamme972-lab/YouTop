from sb import *
from atlas import *
from parts import lv_long, lv_morph, LVN, LVD

svg = SVG("100 40 1200 960", lv_long(LVN) + f"""
  <g id="g1">{gauge("gs", 900, 240, 100, 420, "#C0392B", "wall stress", 0.35)}</g>
  <text id="lp" x="760" y="760" style="font-size:40px;font-weight:700;fill:#25282D">stress = P × r / 2h</text>
  {lab("l-l", 760, 820, ["a bigger radius raises", "the wall stress (Laplace)"], cls="bad")}
""")

save(129, "How the heart adapts to a bad valve", "129", [
 Q("The question. Which statements about adaptation to valve dysfunction are true?", "Adapting to **valve dysfunction**: which are true?"),
 A("The answers are {reveal}A and B. {state}Acute lesions cause severe failure more often, and the heart bears both volume and pressure loads.",
   ["Acute worse than chronic", "Both volume and pressure loads", "Early dilatation depresses output", "Laplace: stress falls as radius grows"], [0, 1], "**A** and **B**."),
 DIV,
 D("A bigger chamber, more stress",
   "{d}A leaking valve fills the ventricle with extra volume, and it dilates. Early on, the stretch moves it up the Frank-Starling curve and supports the output. {s}But by the law of Laplace, wall stress equals the pressure times the radius, over twice the wall thickness. As the radius grows, the stress rises.",
   svg,
   [show("#g1", "d", dur=0.3)] + lv_morph(to, LVD, 1.6, at=0.3, note="Volume load: dilatation.") +
   [show("#lp", "s", pop=True), to("#gsf", at=0.4, attr=gset(240, 420, 0.8), dur=1.4, note="Laplace: wall stress rises with radius."), show("#l-l", at=0.8)],
   hidden=["#g1", "#lp", "#l-l"]),
 CMP("Acute or chronic",
   "{a}An acute lesion, such as a ruptured chord, gives the heart no time to adapt: severe failure. {c}A chronic lesion lets the ventricle dilate and thicken over years, and the patient copes for long.",
   SIDE("a", "Acute", "bad", ["No time to adapt", "Severe failure"]),
   SIDE("c", "Chronic", "good", ["Dilates and thickens", "Tolerated for years"])),
 R("Take home. {a}Sudden is worse; volume and pressure both load the heart. {answer}A and B.",
   [("a", "**Acute** lesions fail fast")],
   "A, B"),
])
